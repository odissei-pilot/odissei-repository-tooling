# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Command-line interface for ODISSEI repository policy checks."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from odissei_repository_tooling.commits import CommitMessageError, validate_commit_message
from odissei_repository_tooling.git import commit_messages


def create_parser() -> argparse.ArgumentParser:
    """Create the repository-tooling command-line parser."""
    parser = argparse.ArgumentParser(prog="odissei-repos")
    commands = parser.add_subparsers(dest="command", required=True)

    commits_parser = commands.add_parser(
        "commits",
        help="validate every commit message in a Git revision range",
    )
    commits_parser.add_argument("base", help="revision excluded from the range")
    commits_parser.add_argument("head", help="revision included in the range")
    commits_parser.add_argument(
        "--repository",
        type=Path,
        default=Path.cwd(),
        help="Git repository to inspect (default: current directory)",
    )
    return parser


def validate_commit_range(repository: Path, base: str, head: str) -> int:
    """Validate a Git revision range and report every policy violation."""
    failures: list[str] = []
    for message in commit_messages(repository, base, head):
        try:
            validate_commit_message(message)
        except CommitMessageError as error:
            header = message.splitlines()[0]
            failures.append(f"{header}: {error}")

    for failure in failures:
        sys.stderr.write(f"{failure}\n")
    return int(bool(failures))


def main(arguments: list[str] | None = None) -> int:
    """Run the requested repository policy command."""
    parsed = create_parser().parse_args(arguments)
    if parsed.command == "commits":
        return validate_commit_range(parsed.repository, parsed.base, parsed.head)
    return 0
