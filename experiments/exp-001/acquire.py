#!/usr/bin/env python3
"""Acquire only the approved local HTTP page pairs for EXP-001."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

from acquisition import execute_acquisition
from run_config import (
    ConfigurationError,
    EXPECTED_PORTS,
    HARNESS_VERSION,
    build_run_configuration,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--legacy-origin",
        required=True,
        help=f"Approved legacy origin (http://localhost:{EXPECTED_PORTS['legacy']})",
    )
    parser.add_argument(
        "--modern-origin",
        required=True,
        help=f"Approved modern origin (http://localhost:{EXPECTED_PORTS['modern']})",
    )
    parser.add_argument(
        "--pair-id",
        action="append",
        dest="pair_ids",
        help="Approved pair ID to acquire; repeat to select multiple (default: all six)",
    )
    parser.add_argument("--run-id", help="Unique run ID; generated when omitted")
    parser.add_argument("--timeout", type=float, default=15.0, dest="timeout_seconds")
    parser.add_argument(
        "--max-response-bytes",
        type=int,
        default=20 * 1024 * 1024,
        help="Maximum response body size in bytes (default: 20 MiB)",
    )
    parser.add_argument("--max-retries", type=int, default=2)
    parser.add_argument("--max-redirects", type=int, default=5)
    parser.add_argument(
        "--user-agent", default=f"EXP-001-acquisition/{HARNESS_VERSION}"
    )
    parser.add_argument(
        "--confirm-acquisition",
        action="store_true",
        help="Confirm explicit researcher approval before making local HTTP requests",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        help="Run output directory inside research_resources/exp-001 (default: runs/)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    arguments = parser.parse_args(argv)
    if not arguments.confirm_acquisition:
        parser.error(
            "acquisition requires explicit researcher approval; "
            "pass --confirm-acquisition only after approval"
        )
    try:
        configuration = build_run_configuration(
            origins={
                "legacy": arguments.legacy_origin,
                "modern": arguments.modern_origin,
            },
            selected_pair_ids=(
                tuple(arguments.pair_ids) if arguments.pair_ids is not None else None
            ),
            run_id=arguments.run_id,
            timeout_seconds=arguments.timeout_seconds,
            max_response_bytes=arguments.max_response_bytes,
            max_retries=arguments.max_retries,
            max_redirects=arguments.max_redirects,
            user_agent=arguments.user_agent,
            output_root=arguments.output_root,
        )
    except ConfigurationError as error:
        parser.error(str(error))

    try:
        manifest, run_directory = execute_acquisition(configuration)
    except OSError as error:
        print(f"Acquisition could not persist its run artifacts: {error}", file=sys.stderr)
        return 2

    print(
        f"Run {manifest['run_id']} {manifest['status']}: "
        f"{manifest['summary']['succeeded']} succeeded, "
        f"{manifest['summary']['failed']} failed."
    )
    print(f"Artifacts: {run_directory}")
    return 0 if manifest["status"] == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
