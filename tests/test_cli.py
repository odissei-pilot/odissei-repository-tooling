# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Integration tests for the repository-tooling command-line interface."""

from __future__ import annotations

import shutil
import subprocess
from typing import TYPE_CHECKING

import pytest

from odissei_repository_tooling.cli import main

if TYPE_CHECKING:
    from pathlib import Path

POLICY_FAILURE_EXIT_CODE = 1


def run_git(repository: Path, *arguments: str) -> str:
    """Run Git in a temporary test repository and return standard output."""
    git_executable = shutil.which("git")
    if git_executable is None:
        pytest.fail("git executable is required for CLI integration tests")

    result = subprocess.run(  # noqa: S603 - The executable is resolved from PATH for the test.
        [git_executable, "-C", str(repository), *arguments],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def test_commits_command_reports_every_invalid_message(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Reject an invalid commit from the requested Git revision range."""
    run_git(tmp_path, "init", "--initial-branch=main")
    run_git(tmp_path, "config", "user.name", "ODISSEI Test")
    run_git(tmp_path, "config", "user.email", "test@example.invalid")
    run_git(tmp_path, "commit", "--allow-empty", "-m", "chore: initialize test")
    base_revision = run_git(tmp_path, "rev-parse", "HEAD")
    run_git(tmp_path, "commit", "--allow-empty", "-m", "bad message")
    head_revision = run_git(tmp_path, "rev-parse", "HEAD")

    exit_code = main(
        [
            "commits",
            base_revision,
            head_revision,
            "--repository",
            str(tmp_path),
        ]
    )

    captured = capsys.readouterr()
    assert exit_code == POLICY_FAILURE_EXIT_CODE
    assert "bad message" in captured.err
