"""Bounded direct-HTTP acquisition for approved EXP-001 local page pairs."""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable
from urllib.parse import urljoin, urlsplit

import httpx

from run_config import (
    ConfigurationError,
    PairDefinition,
    RunConfiguration,
    utc_timestamp,
    validate_run_configuration,
)


REDIRECT_STATUSES = {301, 302, 303, 307, 308}
RETRYABLE_STATUSES = {408, 425, 429, 500, 502, 503, 504}
CAPTURED_RESPONSE_HEADERS = {
    "cache-control",
    "content-encoding",
    "content-length",
    "content-type",
    "date",
    "etag",
    "last-modified",
    "location",
    "server",
    "vary",
}


@dataclass(frozen=True)
class Target:
    pair: PairDefinition
    variant: str
    origin: str
    approved_routes: tuple[str, ...]

    @property
    def requested_url(self) -> str:
        return f"{self.origin}{self.pair.route}"


@dataclass
class CaptureResult:
    metadata: dict
    response_events: list[dict]
    response_bodies: list[bytes | None]


class HttpAcquirer:
    def __init__(
        self,
        configuration: RunConfiguration,
        *,
        transport: httpx.BaseTransport | None = None,
        sleeper: Callable[[float], None] = time.sleep,
    ) -> None:
        validate_run_configuration(configuration, check_output_directory=False)
        self.configuration = configuration
        self.sleeper = sleeper
        self.client = httpx.Client(
            timeout=httpx.Timeout(configuration.timeout_seconds),
            follow_redirects=False,
            trust_env=False,
            headers=_request_headers(configuration.user_agent),
            transport=transport,
        )

    def close(self) -> None:
        self.client.close()

    def __enter__(self) -> HttpAcquirer:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def fetch(self, target: Target) -> CaptureResult:
        if (
            target.variant not in self.configuration.origins
            or target.origin != self.configuration.origins[target.variant]
            or target.pair not in self.configuration.pairs
            or target.approved_routes != self.configuration.approved_routes
        ):
            raise ConfigurationError("Target is outside the validated run configuration")
        started = time.monotonic()
        attempts: list[dict] = []
        redirects: list[dict] = []
        response_events: list[dict] = []
        response_bodies: list[bytes | None] = []
        final_event_index: int | None = None
        error: dict | None = None

        for retry_index in range(self.configuration.max_retries + 1):
            current_url = target.requested_url
            visited_urls = {current_url}
            hop_index = 0
            retry_request = False

            while True:
                hop_index += 1
                request_started = time.monotonic()
                request_timestamp = utc_timestamp()
                try:
                    with self.client.stream("GET", current_url) as response:
                        status_code = response.status_code
                        response_timestamp = utc_timestamp()
                        response_headers = _relevant_headers(response.headers)
                        response_buffer = bytearray()
                        response_bytes_observed = 0
                        body_truncated = False
                        for chunk in response.iter_raw(chunk_size=64 * 1024):
                            response_bytes_observed += len(chunk)
                            remaining = (
                                self.configuration.max_response_bytes
                                - len(response_buffer)
                            )
                            if len(chunk) > remaining:
                                response_buffer.extend(chunk[:remaining])
                                body_truncated = True
                                break
                            response_buffer.extend(chunk)
                        response_body = bytes(response_buffer)
                except httpx.TimeoutException as exception:
                    attempt = _request_attempt(
                        retry_index, hop_index, current_url, request_timestamp
                    )
                    attempt.update(
                        {
                            "duration_ms": _elapsed_ms(request_started),
                            "error": {"code": "timeout", "message": str(exception)},
                        }
                    )
                    attempts.append(attempt)
                    if retry_index < self.configuration.max_retries:
                        attempt["retry_scheduled"] = True
                        self.sleeper(min(0.25 * (2**retry_index), 2.0))
                        retry_request = True
                    else:
                        error = {"code": "timeout", "message": str(exception)}
                    break
                except httpx.RequestError as exception:
                    attempt = _request_attempt(
                        retry_index, hop_index, current_url, request_timestamp
                    )
                    attempt.update(
                        {
                            "duration_ms": _elapsed_ms(request_started),
                            "error": {"code": "request_error", "message": str(exception)},
                        }
                    )
                    attempts.append(attempt)
                    if retry_index < self.configuration.max_retries:
                        attempt["retry_scheduled"] = True
                        self.sleeper(min(0.25 * (2**retry_index), 2.0))
                        retry_request = True
                    else:
                        error = {"code": "request_error", "message": str(exception)}
                    break

                event = {
                    **_request_attempt(
                        retry_index, hop_index, current_url, request_timestamp
                    ),
                    "response_timestamp": response_timestamp,
                    "status_code": status_code,
                    "duration_ms": _elapsed_ms(request_started),
                    "headers": response_headers,
                    "response_bytes": len(response_body),
                    "response_bytes_observed": response_bytes_observed,
                    "sha256": hashlib.sha256(response_body).hexdigest(),
                    "body_complete": not body_truncated,
                    "truncated": body_truncated,
                }
                attempts.append(event)
                response_events.append(event)
                response_bodies.append(response_body)
                final_event_index = len(response_events) - 1

                if body_truncated:
                    error = {
                        "code": "response_too_large",
                        "message": "Response exceeded the configured byte limit",
                        "max_response_bytes": self.configuration.max_response_bytes,
                        "response_bytes_observed": response_bytes_observed,
                    }
                    break

                if status_code in REDIRECT_STATUSES:
                    location = response_headers.get("location")
                    redirect_url = (
                        urljoin(current_url, location) if location is not None else None
                    )
                    if location is None:
                        error = {
                            "code": "redirect_without_location",
                            "message": "Redirect response did not include a Location header",
                        }
                        break
                    if len(redirects) >= self.configuration.max_redirects:
                        error = {
                            "code": "redirect_limit_exceeded",
                            "message": "Configured redirect limit was exceeded",
                        }
                        break
                    if not _is_approved_redirect(redirect_url, target):
                        error = {
                            "code": "unapproved_redirect",
                            "message": "Redirect target is outside this pair and variant's approved URL",
                            "blocked_url": redirect_url,
                        }
                        break
                    if redirect_url in visited_urls:
                        error = {
                            "code": "redirect_loop",
                            "message": "Redirect loop detected",
                        }
                        break

                    redirects.append(
                        {
                            "attempt": retry_index + 1,
                            "from_url": current_url,
                            "to_url": redirect_url,
                            "status_code": status_code,
                            "response_timestamp": response_timestamp,
                            "duration_ms": event["duration_ms"],
                            "headers": response_headers,
                        }
                    )
                    visited_urls.add(redirect_url)
                    current_url = redirect_url
                    continue

                if status_code in RETRYABLE_STATUSES:
                    if retry_index < self.configuration.max_retries:
                        event["retry_scheduled"] = True
                        self.sleeper(min(0.25 * (2**retry_index), 2.0))
                        retry_request = True
                    else:
                        error = {
                            "code": "http_status",
                            "message": f"HTTP request returned status {status_code}",
                        }
                    break
                if not 200 <= status_code < 300:
                    error = {
                        "code": "http_status",
                        "message": f"HTTP request returned status {status_code}",
                    }
                    break

                content_type = response_headers.get("content-type", "")
                if response_body and not _is_html_content_type(content_type):
                    error = {
                        "code": "unexpected_content_type",
                        "message": f"Expected HTML, received {content_type or 'no Content-Type'}",
                    }
                elif not response_body and status_code != 204 and not _is_html_content_type(
                    content_type
                ):
                    error = {
                        "code": "unexpected_content_type",
                        "message": f"Expected HTML, received {content_type or 'no Content-Type'}",
                    }
                break

            if retry_request:
                continue
            break

        final_event = (
            response_events[final_event_index]
            if final_event_index is not None
            else None
        )
        final_body = (
            response_bodies[final_event_index]
            if final_event_index is not None
            else None
        )
        successful = error is None and final_event is not None
        metadata = {
            "schema_version": 1,
            "pair_id": target.pair.pair_id,
            "variant": target.variant,
            "route": target.pair.route,
            "method": "GET",
            "requested_url": target.requested_url,
            "final_url": final_event["url"] if final_event is not None else None,
            "status": "succeeded" if successful else "failed",
            "succeeded": successful,
            "started_at": attempts[0]["request_timestamp"] if attempts else utc_timestamp(),
            "completed_at": utc_timestamp(),
            "duration_ms": _elapsed_ms(started),
            "http_status": final_event.get("status_code") if final_event else None,
            "final_attempt": final_event.get("attempt") if final_event else None,
            "final_hop": final_event.get("hop") if final_event else None,
            "response_timestamp": (
                final_event.get("response_timestamp") if final_event else None
            ),
            "response_headers": final_event.get("headers") if final_event else {},
            "response_bytes": len(final_body) if final_body is not None else None,
            "response_bytes_observed": (
                final_event.get("response_bytes_observed") if final_event else None
            ),
            "sha256": (
                hashlib.sha256(final_body).hexdigest() if final_body is not None else None
            ),
            "body_complete": final_event.get("body_complete") if final_event else None,
            "truncated": final_event.get("truncated") if final_event else False,
            "empty_response": final_body == b"" if final_body is not None else None,
            "attempts": attempts,
            "redirect_history": redirects,
            "error": error,
            "artifact_saved": False,
            "artifact_verified": False,
            "artifacts": [],
        }
        return CaptureResult(metadata, response_events, response_bodies)


def _request_attempt(
    retry_index: int, hop_index: int, url: str, request_timestamp: str
) -> dict:
    return {
        "attempt": retry_index + 1,
        "hop": hop_index,
        "url": url,
        "request_timestamp": request_timestamp,
    }


def _request_headers(user_agent: str) -> dict[str, str]:
    return {
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Encoding": "identity",
        "User-Agent": user_agent,
    }


def _relevant_headers(headers: httpx.Headers) -> dict[str, str]:
    return {
        name.lower(): value
        for name, value in headers.items()
        if name.lower() in CAPTURED_RESPONSE_HEADERS
    }


def _is_html_content_type(content_type: str) -> bool:
    media_type = content_type.split(";", maxsplit=1)[0].strip().lower()
    return media_type in {"text/html", "application/xhtml+xml"}


def _is_approved_redirect(url: str, target: Target) -> bool:
    try:
        parsed = urlsplit(url)
        expected = urlsplit(target.requested_url)
        return (
            parsed.scheme == "http"
            and parsed.hostname == "localhost"
            and parsed.port == expected.port
            and parsed.username is None
            and parsed.password is None
            and parsed.path in target.approved_routes
            and not parsed.query
            and not parsed.fragment
            and url == f"{target.origin}{parsed.path}"
        )
    except ValueError:
        return False


def _elapsed_ms(started: float) -> int:
    return max(0, round((time.monotonic() - started) * 1000))


def _write_json_atomic(path: Path, document: dict) -> None:
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    temporary_path.write_text(
        json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    temporary_path.replace(path)


def _persist_capture(
    result: CaptureResult, target: Target, run_directory: Path
) -> dict:
    artifact_directory = (
        run_directory / "raw" / "http" / target.pair.pair_id / target.variant
    )
    artifact_directory.mkdir(parents=True, exist_ok=True)
    persisted_artifacts: list[dict] = []

    for event, body in zip(result.response_events, result.response_bodies, strict=True):
        if body is None:
            continue
        filename = f"attempt-{event['attempt']:02d}-hop-{event['hop']:02d}.bin"
        artifact_path = artifact_directory / filename
        artifact_path.write_bytes(body)
        saved_body = artifact_path.read_bytes()
        saved_hash = hashlib.sha256(saved_body).hexdigest()
        verified = len(saved_body) == len(body) and saved_hash == event["sha256"]
        event["artifact_path"] = artifact_path.relative_to(run_directory).as_posix()
        event["artifact_verified"] = verified
        persisted_artifacts.append(
            {
                "path": event["artifact_path"],
                "bytes": len(saved_body),
                "sha256": saved_hash,
                "verified": verified,
                "attempt": event["attempt"],
                "hop": event["hop"],
            }
        )
        if not verified:
            result.metadata["error"] = {
                "code": "artifact_integrity_error",
                "message": f"Saved response failed integrity verification: {filename}",
            }
            result.metadata["status"] = "failed"
            result.metadata["succeeded"] = False

    result.metadata["artifacts"] = persisted_artifacts
    final_attempt = result.metadata["final_attempt"]
    final_hop = result.metadata["final_hop"]
    final_artifact = next(
        (
            artifact
            for artifact in reversed(persisted_artifacts)
            if artifact["attempt"] == final_attempt and artifact["hop"] == final_hop
        ),
        None,
    )
    result.metadata["artifact_saved"] = final_artifact is not None
    result.metadata["artifact_path"] = (
        final_artifact["path"] if final_artifact is not None else None
    )
    result.metadata["artifact_verified"] = bool(
        final_artifact and final_artifact["verified"]
    )
    metadata_path = (
        run_directory
        / "metadata"
        / "captures"
        / target.pair.pair_id
        / f"{target.variant}.json"
    )
    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    _write_json_atomic(metadata_path, result.metadata)
    return result.metadata


def _manifest_targets(configuration: RunConfiguration) -> list[dict]:
    return [
        {
            "pair_id": pair.pair_id,
            "variant": variant,
            "route": pair.route,
            "requested_url": f"{configuration.origins[variant]}{pair.route}",
            "status": "queued",
        }
        for pair in configuration.pairs
        for variant in ("legacy", "modern")
    ]


def execute_acquisition(
    configuration: RunConfiguration,
    *,
    transport: httpx.BaseTransport | None = None,
    sleeper: Callable[[float], None] = time.sleep,
) -> tuple[dict, Path]:
    validate_run_configuration(configuration)
    configuration.output_root.mkdir(parents=True, exist_ok=True)
    configuration.run_directory.mkdir(parents=False, exist_ok=False)
    manifest_path = configuration.run_directory / "manifests" / "run.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    log_path = configuration.run_directory / "logs" / "acquisition.jsonl"
    log_path.parent.mkdir(parents=True, exist_ok=True)

    targets = _manifest_targets(configuration)
    manifest = {
        "schema_version": 1,
        "experiment_id": "EXP-001",
        "run_id": configuration.run_id,
        "status": "running",
        "created_at": configuration.created_at,
        "updated_at": utc_timestamp(),
        "configuration": {
            "method": "direct-httpx",
            "origins": dict(configuration.origins),
            "timeout_seconds": configuration.timeout_seconds,
            "max_response_bytes": configuration.max_response_bytes,
            "max_retries": configuration.max_retries,
            "max_redirects": configuration.max_redirects,
            "user_agent": configuration.user_agent,
            "request_headers": _request_headers(configuration.user_agent),
            "retry_policy": {
                "retryable_statuses": sorted(RETRYABLE_STATUSES),
                "base_delay_seconds": 0.25,
                "maximum_delay_seconds": 2.0,
            },
            "selected_pair_ids": [pair.pair_id for pair in configuration.pairs],
        },
        "inputs": {
            "pairs_file": "experiments/exp-001/pairs.json",
            "pairs_file_sha256": configuration.pairs_file_sha256,
            "requirements_file": "experiments/exp-001/requirements.txt",
            "requirements_file_sha256": configuration.requirements_file_sha256,
            "approved_pairs": [
                {"pair_id": pair.pair_id, "route": pair.route}
                for pair in configuration.approved_pairs
            ],
            "selected_pairs": [
                {"pair_id": pair.pair_id, "route": pair.route}
                for pair in configuration.pairs
            ],
        },
        "tool_versions": dict(configuration.tool_versions),
        "stage_status": {
            "acquisition": "pending",
            "content_parity": "not_implemented",
            "extraction": "not_implemented",
            "annotation": "not_implemented",
            "comprehension": "not_implemented",
            "retrieval": "not_implemented",
        },
        "targets": targets,
        "summary": {"target_count": len(targets), "succeeded": 0, "failed": 0},
    }
    manifest["stage_status"]["acquisition"] = "running"
    _write_json_atomic(manifest_path, manifest)

    target_lookup = {
        (target["pair_id"], target["variant"]): target for target in targets
    }
    with log_path.open("a", encoding="utf-8") as log, HttpAcquirer(
        configuration, transport=transport, sleeper=sleeper
    ) as acquirer:
        for pair in configuration.pairs:
            for variant in ("legacy", "modern"):
                target = Target(
                    pair,
                    variant,
                    configuration.origins[variant],
                    configuration.approved_routes,
                )
                result = acquirer.fetch(target)
                metadata = _persist_capture(
                    result, target, configuration.run_directory
                )
                target_record = target_lookup[(pair.pair_id, variant)]
                target_record["status"] = metadata["status"]
                target_record["metadata_path"] = (
                    f"metadata/captures/{pair.pair_id}/{variant}.json"
                )
                manifest["summary"][metadata["status"]] += 1
                manifest["updated_at"] = utc_timestamp()
                _write_json_atomic(manifest_path, manifest)
                log.write(
                    json.dumps(
                        {
                            "timestamp": utc_timestamp(),
                            "pair_id": pair.pair_id,
                            "variant": variant,
                            "status": metadata["status"],
                            "http_status": metadata["http_status"],
                            "error": metadata["error"],
                        },
                        ensure_ascii=False,
                    )
                    + "\n"
                )
                log.flush()

    success = manifest["summary"]["failed"] == 0
    manifest["status"] = "completed" if success else "failed"
    manifest["stage_status"]["acquisition"] = (
        "completed" if success else "failed"
    )
    manifest["updated_at"] = utc_timestamp()
    _write_json_atomic(manifest_path, manifest)
    return manifest, configuration.run_directory
