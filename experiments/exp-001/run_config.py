"""Validated configuration for the bounded EXP-001 HTTP acquisition stage."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Mapping
from urllib.parse import urlsplit
from uuid import uuid4


EXPERIMENT_DIR = Path(__file__).resolve().parent
REPOSITORY_ROOT = EXPERIMENT_DIR.parents[1]
PAIRS_FILE = EXPERIMENT_DIR / "pairs.json"
REQUIREMENTS_FILE = EXPERIMENT_DIR / "requirements.txt"
ARTIFACT_ROOT = REPOSITORY_ROOT / "research_resources" / "exp-001"
PAIR_ID_PATTERN = re.compile(r"pair-[0-9]{2}\Z")
RUN_ID_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}\Z")
EXPECTED_PORTS = {"legacy": 3000, "modern": 3100}
HARNESS_VERSION = "0.1"


class ConfigurationError(ValueError):
    """Raised when run configuration is missing, unsafe, or inconsistent."""


@dataclass(frozen=True)
class PairDefinition:
    pair_id: str
    route: str


@dataclass(frozen=True)
class RunConfiguration:
    run_id: str
    created_at: str
    approved_pairs: tuple[PairDefinition, ...]
    pairs: tuple[PairDefinition, ...]
    approved_routes: tuple[str, ...]
    origins: Mapping[str, str]
    timeout_seconds: float
    max_response_bytes: int
    max_retries: int
    max_redirects: int
    user_agent: str
    artifact_root: Path
    output_root: Path
    run_directory: Path
    pairs_file_sha256: str
    requirements_file_sha256: str
    tool_versions: Mapping[str, str]


def utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace(
        "+00:00", "Z"
    )


def generate_run_id() -> str:
    timestamp = datetime.now(timezone.utc).strftime("run-%Y%m%dT%H%M%S.%fZ")
    return f"{timestamp}-{uuid4().hex[:12]}"


def _validate_route(route: object, *, source: str) -> str:
    if not isinstance(route, str):
        raise ConfigurationError(f"{source}: route must be a string")
    try:
        parsed = urlsplit(route)
    except ValueError as error:
        raise ConfigurationError(f"{source}: invalid route") from error
    if (
        not route.startswith("/")
        or route.startswith("//")
        or parsed.scheme
        or parsed.netloc
        or parsed.query
        or parsed.fragment
        or parsed.path != route
        or "\\" in route
        or "%" in route
        or any(part in {".", ".."} for part in route.split("/"))
    ):
        raise ConfigurationError(f"{source}: route must be a safe absolute path")
    return route


def _read_pair_definitions(path: Path) -> tuple[tuple[PairDefinition, ...], str]:
    try:
        raw_bytes = path.read_bytes()
        document = json.loads(raw_bytes)
    except (OSError, json.JSONDecodeError) as error:
        raise ConfigurationError(f"Cannot read pair configuration {path}: {error}") from error

    raw_pairs = document.get("pairs") if isinstance(document, dict) else None
    if not isinstance(raw_pairs, list) or len(raw_pairs) != 6:
        raise ConfigurationError("pairs.json must define exactly six approved pairs")

    pairs: list[PairDefinition] = []
    seen_ids: set[str] = set()
    seen_routes: set[str] = set()
    for index, value in enumerate(raw_pairs):
        source = f"pairs.json entry {index + 1}"
        if not isinstance(value, dict):
            raise ConfigurationError(f"{source} must be an object")
        pair_id = value.get("id")
        if not isinstance(pair_id, str) or not PAIR_ID_PATTERN.fullmatch(pair_id):
            raise ConfigurationError(f"{source}: invalid pair_id")
        if pair_id in seen_ids:
            raise ConfigurationError(f"{source}: duplicate pair_id {pair_id}")
        route = _validate_route(value.get("route"), source=source)
        if route in seen_routes:
            raise ConfigurationError(f"{source}: duplicate route {route}")
        pairs.append(PairDefinition(pair_id=pair_id, route=route))
        seen_ids.add(pair_id)
        seen_routes.add(route)

    return tuple(pairs), hashlib.sha256(raw_bytes).hexdigest()


def load_pair_definitions(path: Path = PAIRS_FILE) -> tuple[PairDefinition, ...]:
    pairs, _ = _read_pair_definitions(path)
    return pairs


def _requirements_sha256() -> str:
    try:
        return hashlib.sha256(REQUIREMENTS_FILE.read_bytes()).hexdigest()
    except OSError as error:
        raise ConfigurationError(
            f"Cannot read dependency specification {REQUIREMENTS_FILE}: {error}"
        ) from error


def _validate_origin(value: object, variant: str) -> str:
    if not isinstance(value, str):
        raise ConfigurationError(f"{variant} origin must be a string")
    try:
        parsed = urlsplit(value)
    except ValueError as error:
        raise ConfigurationError(f"Invalid {variant} origin: {value}") from error
    expected_port = EXPECTED_PORTS[variant]
    try:
        port = parsed.port
    except ValueError as error:
        raise ConfigurationError(f"Invalid {variant} origin: {value}") from error
    if (
        parsed.scheme != "http"
        or parsed.hostname != "localhost"
        or port != expected_port
        or parsed.username is not None
        or parsed.password is not None
        or parsed.path not in ("", "/")
        or parsed.query
        or parsed.fragment
    ):
        raise ConfigurationError(
            f"{variant} origin must be http://localhost:{expected_port}"
        )
    return f"http://localhost:{expected_port}"


def _validate_user_agent(value: object) -> str:
    if (
        not isinstance(value, str)
        or not value.strip()
        or any(ord(character) < 32 or ord(character) > 126 for character in value)
    ):
        raise ConfigurationError("user_agent must contain printable ASCII characters only")
    return value.strip()


def _tool_versions() -> dict[str, str]:
    if sys.version_info < (3, 12):
        raise ConfigurationError("EXP-001 acquisition requires Python 3.12 or newer")
    versions = {"harness": HARNESS_VERSION, "python": sys.version.split()[0]}
    try:
        requirement_lines = REQUIREMENTS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        raise ConfigurationError(
            f"Cannot read dependency specification {REQUIREMENTS_FILE}: {error}"
        ) from error

    requirements: dict[str, str] = {}
    for line in requirement_lines:
        requirement = line.strip()
        if not requirement or requirement.startswith("#"):
            continue
        distribution, separator, pinned_version = requirement.partition("==")
        if not separator or not distribution or not pinned_version or " " in requirement:
            raise ConfigurationError(
                f"Dependency must be pinned with package==version: {requirement}"
            )
        if distribution in requirements:
            raise ConfigurationError(f"Duplicate dependency pin: {distribution}")
        requirements[distribution] = pinned_version

    for distribution, pinned_version in requirements.items():
        try:
            installed_version = version(distribution)
        except PackageNotFoundError as error:
            raise ConfigurationError(
                f"Required distribution {distribution!r} is not installed"
            ) from error
        if installed_version != pinned_version:
            raise ConfigurationError(
                f"{distribution} {pinned_version} is required; "
                f"{installed_version} is installed"
            )
        versions[distribution] = installed_version
    return versions


def build_run_configuration(
    *,
    origins: Mapping[str, str],
    selected_pair_ids: tuple[str, ...] | None = None,
    run_id: str | None = None,
    timeout_seconds: float = 15.0,
    max_response_bytes: int = 20 * 1024 * 1024,
    max_retries: int = 2,
    max_redirects: int = 5,
    user_agent: str = f"EXP-001-acquisition/{HARNESS_VERSION}",
    output_root: Path | None = None,
    artifact_root: Path = ARTIFACT_ROOT,
) -> RunConfiguration:
    all_pairs, pairs_file_sha256 = _read_pair_definitions(PAIRS_FILE)
    if selected_pair_ids is None:
        pairs = all_pairs
    else:
        if len(set(selected_pair_ids)) != len(selected_pair_ids):
            raise ConfigurationError("Selected pair IDs must not contain duplicates")
        pair_map = {pair.pair_id: pair for pair in all_pairs}
        unknown = set(selected_pair_ids) - pair_map.keys()
        if unknown:
            raise ConfigurationError(f"Unknown pair IDs: {', '.join(sorted(unknown))}")
        if not selected_pair_ids:
            raise ConfigurationError("Select at least one pair")
        pairs = tuple(pair_map[pair_id] for pair_id in selected_pair_ids)

    if not isinstance(origins, Mapping) or set(origins) != set(EXPECTED_PORTS):
        raise ConfigurationError("Origins must define exactly legacy and modern")
    validated_origins = {
        variant: _validate_origin(origins[variant], variant) for variant in EXPECTED_PORTS
    }
    if len(set(validated_origins.values())) != len(validated_origins):
        raise ConfigurationError("Legacy and modern origins must be distinct")

    if (
        not isinstance(timeout_seconds, (int, float))
        or isinstance(timeout_seconds, bool)
        or not 0 < timeout_seconds <= 60
    ):
        raise ConfigurationError("timeout_seconds must be greater than 0 and at most 60")
    if (
        not isinstance(max_response_bytes, int)
        or isinstance(max_response_bytes, bool)
        or not 1 <= max_response_bytes <= 100 * 1024 * 1024
    ):
        raise ConfigurationError(
            "max_response_bytes must be an integer from 1 through 104857600"
        )
    if not isinstance(max_retries, int) or isinstance(max_retries, bool) or not 0 <= max_retries <= 5:
        raise ConfigurationError("max_retries must be an integer from 0 through 5")
    if not isinstance(max_redirects, int) or isinstance(max_redirects, bool) or not 0 <= max_redirects <= 5:
        raise ConfigurationError("max_redirects must be an integer from 0 through 5")
    user_agent = _validate_user_agent(user_agent)

    run_id = generate_run_id() if run_id is None else run_id
    if not isinstance(run_id, str) or not RUN_ID_PATTERN.fullmatch(run_id):
        raise ConfigurationError("run_id must be a safe path component")

    artifact_root = artifact_root.resolve()
    output_root = (output_root or artifact_root / "runs").resolve()
    if output_root == artifact_root or not output_root.is_relative_to(artifact_root):
        raise ConfigurationError("output_root must be inside research_resources/exp-001")
    run_directory = output_root / run_id
    if run_directory.exists():
        raise ConfigurationError(f"Run directory already exists: {run_directory}")

    return RunConfiguration(
        run_id=run_id,
        created_at=utc_timestamp(),
        approved_pairs=all_pairs,
        pairs=tuple(pairs),
        approved_routes=tuple(pair.route for pair in all_pairs),
        origins=validated_origins,
        timeout_seconds=float(timeout_seconds),
        max_response_bytes=max_response_bytes,
        max_retries=max_retries,
        max_redirects=max_redirects,
        user_agent=user_agent,
        artifact_root=artifact_root,
        output_root=output_root,
        run_directory=run_directory,
        pairs_file_sha256=pairs_file_sha256,
        requirements_file_sha256=_requirements_sha256(),
        tool_versions=_tool_versions(),
    )


def validate_run_configuration(
    configuration: RunConfiguration, *, check_output_directory: bool = True
) -> None:
    all_pairs, pairs_file_sha256 = _read_pair_definitions(PAIRS_FILE)
    if configuration.approved_pairs != all_pairs:
        raise ConfigurationError("Run configuration does not match the approved pairs")
    if configuration.approved_routes != tuple(pair.route for pair in all_pairs):
        raise ConfigurationError("Run configuration has an invalid approved route set")
    if configuration.pairs_file_sha256 != pairs_file_sha256:
        raise ConfigurationError("pairs.json changed after run configuration was loaded")
    if configuration.requirements_file_sha256 != _requirements_sha256():
        raise ConfigurationError(
            "requirements.txt changed after run configuration was loaded"
        )
    if not configuration.pairs or any(pair not in all_pairs for pair in configuration.pairs):
        raise ConfigurationError("Run configuration contains unapproved selected pairs")
    selected_ids = [pair.pair_id for pair in configuration.pairs]
    if len(set(selected_ids)) != len(selected_ids):
        raise ConfigurationError("Run configuration contains duplicate selected pairs")

    if not isinstance(configuration.origins, Mapping) or set(configuration.origins) != set(EXPECTED_PORTS):
        raise ConfigurationError("Origins must define exactly legacy and modern")
    validated_origins = {
        variant: _validate_origin(configuration.origins[variant], variant)
        for variant in EXPECTED_PORTS
    }
    if validated_origins != dict(configuration.origins):
        raise ConfigurationError("Origins must use their canonical local URLs")

    if (
        not isinstance(configuration.timeout_seconds, (int, float))
        or isinstance(configuration.timeout_seconds, bool)
        or not 0 < configuration.timeout_seconds <= 60
    ):
        raise ConfigurationError("Invalid request timeout")
    if (
        not isinstance(configuration.max_response_bytes, int)
        or isinstance(configuration.max_response_bytes, bool)
        or not 1 <= configuration.max_response_bytes <= 100 * 1024 * 1024
    ):
        raise ConfigurationError("Invalid maximum response size")
    if (
        not isinstance(configuration.max_retries, int)
        or isinstance(configuration.max_retries, bool)
        or not 0 <= configuration.max_retries <= 5
    ):
        raise ConfigurationError("Invalid retry limit")
    if (
        not isinstance(configuration.max_redirects, int)
        or isinstance(configuration.max_redirects, bool)
        or not 0 <= configuration.max_redirects <= 5
    ):
        raise ConfigurationError("Invalid redirect limit")
    _validate_user_agent(configuration.user_agent)
    if not isinstance(configuration.run_id, str) or not RUN_ID_PATTERN.fullmatch(
        configuration.run_id
    ):
        raise ConfigurationError("Invalid run ID")
    if not isinstance(configuration.created_at, str):
        raise ConfigurationError("created_at must be a timezone-aware ISO timestamp")
    try:
        created_at = datetime.fromisoformat(configuration.created_at.replace("Z", "+00:00"))
    except ValueError as error:
        raise ConfigurationError("created_at must be a timezone-aware ISO timestamp") from error
    if created_at.tzinfo is None or created_at.utcoffset() is None:
        raise ConfigurationError("created_at must be a timezone-aware ISO timestamp")
    if dict(configuration.tool_versions) != _tool_versions():
        raise ConfigurationError("Tool versions changed after run configuration was loaded")

    artifact_root = configuration.artifact_root.resolve()
    output_root = configuration.output_root.resolve()
    if output_root == artifact_root or not output_root.is_relative_to(artifact_root):
        raise ConfigurationError("output_root must be inside research_resources/exp-001")
    if configuration.run_directory.resolve() != output_root / configuration.run_id:
        raise ConfigurationError("Run directory must be a child of output_root named run_id")
    if check_output_directory and configuration.run_directory.exists():
        raise ConfigurationError(
            f"Run directory already exists: {configuration.run_directory}"
        )
