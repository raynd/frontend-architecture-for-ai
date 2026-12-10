import contextlib
import gzip
import io
import hashlib
import json
import tempfile
import unittest
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

import httpx

from acquisition import HttpAcquirer, Target, execute_acquisition
from acquire import main as acquire_main
from run_config import (
    ARTIFACT_ROOT,
    PAIRS_FILE,
    ConfigurationError,
    PairDefinition,
    build_run_configuration,
    load_pair_definitions,
    generate_run_id,
)


ORIGINS = {"legacy": "http://localhost:3000", "modern": "http://localhost:3100"}
HTML_HEADERS = {"content-type": "text/html; charset=utf-8"}


def mock_transport(handler):
    def streaming_handler(request):
        response = handler(request)
        if response.is_stream_consumed:
            response = httpx.Response(
                response.status_code,
                headers=response.headers,
                stream=httpx.ByteStream(response.content),
            )
        return response

    return httpx.MockTransport(streaming_handler)


class RunConfigurationTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.artifact_root = Path(self.temporary_directory.name) / "research_resources" / "exp-001"

    def build(self, **overrides):
        return build_run_configuration(
            origins=overrides.pop("origins", ORIGINS),
            artifact_root=self.artifact_root,
            **overrides,
        )

    def test_loads_six_pairs_from_the_approved_source(self):
        pairs = load_pair_definitions(PAIRS_FILE)
        self.assertEqual(len(pairs), 6)
        self.assertEqual(pairs[0], PairDefinition("pair-01", "/de/private.html"))

    def test_default_configuration_selects_all_pairs_and_records_versions(self):
        configuration = self.build()
        self.assertEqual(len(configuration.pairs), 6)
        self.assertEqual(len(configuration.approved_pairs), 6)
        self.assertIn("python", configuration.tool_versions)
        self.assertIn("httpx", configuration.tool_versions)
        self.assertIn("beautifulsoup4", configuration.tool_versions)
        self.assertIn("anyio", configuration.tool_versions)
        self.assertIn("certifi", configuration.tool_versions)
        self.assertEqual(len(configuration.pairs_file_sha256), 64)
        self.assertEqual(len(configuration.requirements_file_sha256), 64)

    def test_rejects_duplicate_and_unknown_selected_pair_ids(self):
        with self.assertRaisesRegex(ConfigurationError, "duplicates"):
            self.build(selected_pair_ids=("pair-01", "pair-01"))
        with self.assertRaisesRegex(ConfigurationError, "Unknown pair IDs"):
            self.build(selected_pair_ids=("pair-99",))

    def test_generated_run_ids_are_unique_and_safe(self):
        first = generate_run_id()
        second = generate_run_id()
        self.assertNotEqual(first, second)
        self.assertRegex(first, r"^run-[A-Za-z0-9._-]+$")

    def test_rejects_unapproved_origins(self):
        invalid_origins = (
            {"legacy": ORIGINS["legacy"]},
            {**ORIGINS, "other": "http://localhost:3001"},
            {"legacy": "https://localhost:3000", "modern": ORIGINS["modern"]},
            {"legacy": "http://example.test:3000", "modern": ORIGINS["modern"]},
            {"legacy": "http://localhost:3001", "modern": ORIGINS["modern"]},
            {"legacy": "http://localhost:3000/path", "modern": ORIGINS["modern"]},
            {"legacy": "http://user@localhost:3000", "modern": ORIGINS["modern"]},
        )
        for origins in invalid_origins:
            with self.subTest(origins=origins), self.assertRaises(ConfigurationError):
                self.build(origins=origins)

    def test_rejects_same_origin_for_both_variants(self):
        with self.assertRaises(ConfigurationError):
            self.build(origins={"legacy": ORIGINS["legacy"], "modern": ORIGINS["legacy"]})

    def test_rejects_invalid_limits_user_agent_and_run_id(self):
        for overrides in (
            {"timeout_seconds": 0},
            {"timeout_seconds": 61},
            {"timeout_seconds": True},
            {"max_response_bytes": 0},
            {"max_response_bytes": True},
            {"max_retries": -1},
            {"max_retries": True},
            {"max_redirects": 6},
            {"user_agent": "agent\nInjected: true"},
            {"user_agent": "agent é"},
            {"run_id": "../outside"},
        ):
            with self.subTest(overrides=overrides), self.assertRaises(ConfigurationError):
                self.build(**overrides)

    def test_rejects_output_directory_outside_experiment_artifact_root(self):
        outside = Path(self.temporary_directory.name) / "outside"
        with self.assertRaisesRegex(ConfigurationError, "inside research_resources"):
            self.build(output_root=outside)

    def test_rejects_existing_run_directory(self):
        output_root = self.artifact_root / "runs"
        (output_root / "fixed-run").mkdir(parents=True)
        with self.assertRaisesRegex(ConfigurationError, "already exists"):
            self.build(output_root=output_root, run_id="fixed-run")

    def test_rejects_duplicate_ids_routes_and_unsafe_routes_in_pair_file(self):
        valid = json.loads(PAIRS_FILE.read_text(encoding="utf-8"))["pairs"]
        invalid_documents = []
        duplicate_id = [dict(pair) for pair in valid]
        duplicate_id[1]["id"] = duplicate_id[0]["id"]
        invalid_documents.append(duplicate_id)
        duplicate_route = [dict(pair) for pair in valid]
        duplicate_route[1]["route"] = duplicate_route[0]["route"]
        invalid_documents.append(duplicate_route)
        external_route = [dict(pair) for pair in valid]
        external_route[0]["route"] = "https://example.test/page"
        invalid_documents.append(external_route)
        encoded_path_escape = [dict(pair) for pair in valid]
        encoded_path_escape[0]["route"] = "/de/%2e%2e/private.html"
        invalid_documents.append(encoded_path_escape)

        for pairs in invalid_documents:
            path = Path(self.temporary_directory.name) / "pairs.json"
            path.write_text(json.dumps({"pairs": pairs}), encoding="utf-8")
            with self.subTest(pairs=pairs), self.assertRaises(ConfigurationError):
                load_pair_definitions(path)


class AcquisitionTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.artifact_root = Path(self.temporary_directory.name) / "research_resources" / "exp-001"
        self.configuration = build_run_configuration(
            origins=ORIGINS,
            selected_pair_ids=("pair-01",),
            run_id="test-run",
            max_retries=1,
            artifact_root=self.artifact_root,
        )
        self.pair = self.configuration.pairs[0]
        self.target = Target(
            self.pair,
            "legacy",
            ORIGINS["legacy"],
        )

    def fetch(self, handler):
        transport = mock_transport(handler)
        with HttpAcquirer(
            self.configuration, transport=transport, sleeper=lambda _delay: None
        ) as acquirer:
            return acquirer.fetch(self.target)

    def test_captures_raw_body_hash_headers_and_timezone_aware_timestamps(self):
        raw_body = b"<html><body>fixture</body></html>"
        result = self.fetch(
            lambda request: httpx.Response(
                200,
                headers={**HTML_HEADERS, "set-cookie": "private=value"},
                content=raw_body,
            )
        )

        self.assertTrue(result.metadata["succeeded"])
        self.assertEqual(result.metadata["response_bytes"], len(raw_body))
        self.assertEqual(result.metadata["sha256"], hashlib.sha256(raw_body).hexdigest())
        self.assertNotIn("set-cookie", result.metadata["response_headers"])
        self.assertNotIn("authorization", result.metadata["response_headers"])
        self.assertTrue(result.response_events[0]["url"].startswith(ORIGINS["legacy"]))
        for timestamp in (
            result.metadata["started_at"],
            result.metadata["completed_at"],
            result.metadata["response_timestamp"],
        ):
            self.assertIsNotNone(datetime.fromisoformat(timestamp.replace("Z", "+00:00")).tzinfo)

    def test_preserves_content_encoded_response_bytes_without_decoding(self):
        compressed_body = gzip.compress(b"<html>encoded</html>")
        result = self.fetch(
            lambda _request: httpx.Response(
                200,
                headers={**HTML_HEADERS, "content-encoding": "gzip"},
                stream=httpx.ByteStream(compressed_body),
            )
        )
        self.assertEqual(result.response_bodies, [compressed_body])
        self.assertEqual(
            result.metadata["sha256"], hashlib.sha256(compressed_body).hexdigest()
        )

    def test_accepts_empty_html_and_no_content_204_as_explicit_empty_responses(self):
        empty_html = self.fetch(
            lambda _request: httpx.Response(200, headers=HTML_HEADERS, content=b"")
        )
        no_content = self.fetch(lambda _request: httpx.Response(204, content=b""))
        self.assertTrue(empty_html.metadata["succeeded"])
        self.assertTrue(empty_html.metadata["empty_response"])
        self.assertTrue(no_content.metadata["succeeded"])
        self.assertTrue(no_content.metadata["empty_response"])

    def test_rejects_unexpected_content_type_without_discarding_response_body(self):
        result = self.fetch(
            lambda _request: httpx.Response(
                200, headers={"content-type": "application/json"}, content=b'{"ok":true}'
            )
        )
        self.assertEqual(result.metadata["error"]["code"], "unexpected_content_type")
        self.assertEqual(result.response_bodies, [b'{"ok":true}'])

    def test_caps_oversized_response_and_records_partial_bytes_as_failure(self):
        configuration = build_run_configuration(
            origins=ORIGINS,
            selected_pair_ids=("pair-01",),
            run_id="small-limit",
            max_response_bytes=8,
            artifact_root=self.artifact_root,
        )
        transport = mock_transport(
            lambda _request: httpx.Response(
                200, headers=HTML_HEADERS, content=b"<html>too large</html>"
            )
        )
        with HttpAcquirer(
            configuration, transport=transport, sleeper=lambda _delay: None
        ) as acquirer:
            result = acquirer.fetch(
                Target(
                    self.pair,
                    "legacy",
                    ORIGINS["legacy"],
                )
            )
        self.assertFalse(result.metadata["succeeded"])
        self.assertEqual(result.metadata["error"]["code"], "response_too_large")
        self.assertEqual(result.response_bodies, [b"<html>to"])
        self.assertTrue(result.response_events[0]["truncated"])
        self.assertFalse(result.response_events[0]["body_complete"])

    def test_retries_transient_status_and_retains_each_response_body(self):
        calls = 0

        def handler(_request):
            nonlocal calls
            calls += 1
            if calls == 1:
                return httpx.Response(503, headers=HTML_HEADERS, content=b"temporary")
            return httpx.Response(200, headers=HTML_HEADERS, content=b"<html>ok</html>")

        result = self.fetch(handler)
        self.assertTrue(result.metadata["succeeded"])
        self.assertEqual(calls, 2)
        self.assertTrue(result.response_events[0]["retry_scheduled"])
        self.assertEqual(result.response_bodies, [b"temporary", b"<html>ok</html>"])

    def test_retries_connection_errors_and_reports_exhaustion(self):
        calls = 0

        def handler(request):
            nonlocal calls
            calls += 1
            raise httpx.ConnectError("local server unavailable", request=request)

        result = self.fetch(handler)
        self.assertFalse(result.metadata["succeeded"])
        self.assertEqual(result.metadata["error"]["code"], "request_error")
        self.assertEqual(calls, 2)
        self.assertEqual(len(result.metadata["attempts"]), 2)

    def test_retries_timeouts(self):
        calls = 0

        def handler(request):
            nonlocal calls
            calls += 1
            raise httpx.ReadTimeout("fixture timeout", request=request)

        result = self.fetch(handler)
        self.assertFalse(result.metadata["succeeded"])
        self.assertEqual(result.metadata["error"]["code"], "timeout")
        self.assertEqual(calls, 2)

    def test_rejects_cross_pair_redirect_without_corrupting_pair_artifacts(self):
        pair_b = self.configuration.approved_pairs[1]
        pair_b_url = f"{ORIGINS['legacy']}{pair_b.route}"
        pair_c = self.configuration.approved_pairs[2]
        pair_c_url = f"{ORIGINS['legacy']}{pair_c.route}"
        calls = []

        def handler(request):
            calls.append(str(request.url))
            if str(request.url) == self.target.requested_url:
                return httpx.Response(
                    302,
                    headers={"location": pair_b.route},
                    content=b"cross-pair redirect",
                )
            if str(request.url) == pair_b_url:
                return httpx.Response(302, headers={"location": pair_c.route})
            return httpx.Response(
                200, headers=HTML_HEADERS, content=b"<html>same pair</html>"
            )

        manifest, run_directory = execute_acquisition(
            self.configuration,
            transport=mock_transport(handler),
            sleeper=lambda _delay: None,
        )
        requested_url = self.target.requested_url
        capture_path = (
            run_directory / "metadata/captures/pair-01/legacy.json"
        )
        capture = json.loads(capture_path.read_text(encoding="utf-8"))
        raw_redirect = (
            run_directory / "raw/http/pair-01/legacy/attempt-01-hop-01.bin"
        )

        self.assertNotIn(pair_b_url, calls)
        self.assertNotIn(pair_c_url, calls)
        self.assertEqual(set(calls), {requested_url, f"{ORIGINS['modern']}{self.pair.route}"})
        self.assertEqual(capture["pair_id"], "pair-01")
        self.assertEqual(capture["route"], self.pair.route)
        self.assertEqual(capture["requested_url"], requested_url)
        self.assertEqual(capture["final_url"], requested_url)
        self.assertEqual(capture["status"], "failed")
        self.assertFalse(capture["succeeded"])
        self.assertEqual(capture["error"]["code"], "unapproved_redirect")
        self.assertEqual(capture["error"]["blocked_url"], pair_b_url)
        self.assertEqual(capture["redirect_history"], [])
        self.assertEqual(len(capture["attempts"]), 1)
        self.assertTrue(capture["artifact_saved"])
        self.assertTrue(capture["artifact_verified"])
        self.assertEqual(raw_redirect.read_bytes(), b"cross-pair redirect")
        self.assertFalse((run_directory / "raw/http/pair-02").exists())
        self.assertEqual(manifest["summary"]["failed"], 1)

    def test_same_pair_redirect_to_its_only_route_is_rejected_as_a_loop(self):
        calls = []

        def handler(request):
            calls.append(str(request.url))
            return httpx.Response(
                302,
                headers={"location": self.pair.route},
                content=b"self redirect",
            )

        result = self.fetch(handler)

        self.assertEqual(calls, [self.target.requested_url])
        self.assertEqual(result.metadata["error"]["code"], "redirect_loop")
        self.assertEqual(result.metadata["requested_url"], self.target.requested_url)
        self.assertEqual(result.metadata["final_url"], self.target.requested_url)

    def test_enforces_redirect_limit(self):
        configuration = build_run_configuration(
            origins=ORIGINS,
            selected_pair_ids=("pair-01",),
            run_id="redirect-limit",
            max_retries=0,
            max_redirects=0,
            artifact_root=self.artifact_root,
        )
        calls = []

        def handler(request):
            calls.append(str(request.url))
            return httpx.Response(302, headers={"location": self.pair.route})

        with HttpAcquirer(
            configuration,
            transport=mock_transport(handler),
            sleeper=lambda _delay: None,
        ) as acquirer:
            result = acquirer.fetch(
                Target(
                    self.pair,
                    "legacy",
                    ORIGINS["legacy"],
                )
            )
        self.assertEqual(result.metadata["error"]["code"], "redirect_limit_exceeded")
        self.assertEqual(len(result.metadata["redirect_history"]), 0)
        self.assertEqual(calls, [self.target.requested_url])

    def test_blocks_external_redirect_without_requesting_its_target(self):
        calls = []

        def handler(request):
            calls.append(str(request.url))
            return httpx.Response(
                302, headers={"location": "https://example.test/outside"}, content=b"redirect"
            )

        result = self.fetch(handler)
        self.assertFalse(result.metadata["succeeded"])
        self.assertEqual(result.metadata["error"]["code"], "unapproved_redirect")
        self.assertEqual(calls, [self.target.requested_url])
        self.assertEqual(result.metadata["http_status"], 302)

    def test_rejects_programmatic_targets_outside_the_validated_configuration(self):
        called = False

        def handler(_request):
            nonlocal called
            called = True
            return httpx.Response(200, headers=HTML_HEADERS)

        with HttpAcquirer(
            self.configuration,
            transport=mock_transport(handler),
            sleeper=lambda _delay: None,
        ) as acquirer:
            with self.assertRaises(ConfigurationError):
                acquirer.fetch(
                    Target(
                        self.pair,
                        "legacy",
                        "http://example.test:3000",
                    )
                )
        self.assertFalse(called)

    def test_revalidates_mutated_configuration_before_creating_a_run(self):
        invalid_configuration = replace(
            self.configuration,
            origins={"legacy": "http://example.test:3000", "modern": ORIGINS["modern"]},
        )
        with self.assertRaises(ConfigurationError):
            execute_acquisition(invalid_configuration)
        self.assertFalse(self.configuration.run_directory.exists())

    def test_rejects_redirects_with_query_or_unapproved_local_route(self):
        for location in (
            "/de/private.html?redirect=1",
            "/not-approved",
            "http://localhost:3100/de/private.html",
        ):
            result = self.fetch(
                lambda _request, location=location: httpx.Response(
                    302, headers={"location": location}, content=b"redirect"
                )
            )
            self.assertEqual(
                result.metadata["error"]["code"], "unapproved_redirect", location
            )

    def test_http_failure_is_explicit_and_response_is_retained(self):
        result = self.fetch(
            lambda _request: httpx.Response(
                404, headers=HTML_HEADERS, content=b"<html>missing</html>"
            )
        )
        self.assertFalse(result.metadata["succeeded"])
        self.assertEqual(result.metadata["error"]["code"], "http_status")
        self.assertEqual(result.metadata["http_status"], 404)
        self.assertEqual(result.response_bodies, [b"<html>missing</html>"])

    def test_persists_unique_run_artifacts_and_verifies_saved_hashes(self):
        transport = mock_transport(
            lambda _request: httpx.Response(
                200, headers=HTML_HEADERS, content=b"<html>captured</html>"
            )
        )
        manifest, run_directory = execute_acquisition(
            self.configuration, transport=transport, sleeper=lambda _delay: None
        )
        capture_path = (
            run_directory / "raw/http/pair-01/legacy/attempt-01-hop-01.bin"
        )
        metadata_path = (
            run_directory / "metadata/captures/pair-01/legacy.json"
        )
        stored_metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        stored_body = capture_path.read_bytes()

        self.assertEqual(manifest["status"], "completed")
        self.assertEqual(manifest["summary"], {"target_count": 2, "succeeded": 2, "failed": 0})
        self.assertTrue(stored_metadata["artifact_saved"])
        self.assertTrue(stored_metadata["artifact_verified"])
        self.assertEqual(
            stored_metadata["artifact_path"],
            "raw/http/pair-01/legacy/attempt-01-hop-01.bin",
        )
        self.assertEqual(
            hashlib.sha256(stored_body).hexdigest(), stored_metadata["sha256"]
        )
        self.assertEqual(
            manifest["stage_status"]["content_parity"], "not_implemented"
        )
        self.assertTrue((run_directory / "logs/acquisition.jsonl").is_file())

    def test_partial_run_records_failed_target_and_continues_remaining_targets(self):
        calls = []

        def handler(request):
            calls.append(str(request.url))
            if request.url == f"{ORIGINS['legacy']}{self.pair.route}":
                return httpx.Response(503, headers=HTML_HEADERS, content=b"unavailable")
            return httpx.Response(200, headers=HTML_HEADERS, content=b"<html>ok</html>")

        manifest, run_directory = execute_acquisition(
            build_run_configuration(
                origins=ORIGINS,
                run_id="partial-run",
                max_retries=0,
                artifact_root=self.artifact_root,
            ),
            transport=mock_transport(handler),
            sleeper=lambda _delay: None,
        )
        self.assertEqual(len(calls), 12)
        self.assertEqual(manifest["status"], "failed")
        self.assertEqual(manifest["stage_status"]["acquisition"], "failed")
        self.assertEqual(manifest["summary"], {"target_count": 12, "succeeded": 11, "failed": 1})
        self.assertEqual(manifest["targets"][0]["status"], "failed")
        self.assertEqual(len(manifest["inputs"]["approved_pairs"]), 6)
        self.assertEqual(len(manifest["inputs"]["selected_pairs"]), 6)
        self.assertEqual(
            len(manifest["inputs"]["requirements_file_sha256"]), 64
        )
        failed_metadata = json.loads(
            (run_directory / "metadata/captures/pair-01/legacy.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(failed_metadata["http_status"], 503)
        self.assertTrue(failed_metadata["artifact_saved"])
        self.assertFalse(failed_metadata["succeeded"])

    def test_existing_run_directory_is_not_overwritten(self):
        existing_run = self.artifact_root / "runs" / self.configuration.run_id
        existing_run.mkdir(parents=True)
        called = False

        def handler(_request):
            nonlocal called
            called = True
            return httpx.Response(200, headers=HTML_HEADERS)

        with self.assertRaisesRegex(ConfigurationError, "already exists"):
            execute_acquisition(
                self.configuration,
                transport=mock_transport(handler),
                sleeper=lambda _delay: None,
            )
        self.assertFalse(called)
        self.assertEqual(list(existing_run.iterdir()), [])

    def test_cli_requires_explicit_approval_before_any_acquisition(self):
        stderr = io.StringIO()
        with patch("acquire.execute_acquisition") as execute:
            with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit):
                acquire_main(
                    [
                        "--legacy-origin",
                        ORIGINS["legacy"],
                        "--modern-origin",
                        ORIGINS["modern"],
                    ]
                )
        execute.assert_not_called()
        self.assertIn("--confirm-acquisition", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
