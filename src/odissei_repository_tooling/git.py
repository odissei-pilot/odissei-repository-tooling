# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Read commit metadata from local Git repositories."""

from __future__ import annotations

import shutil
import subprocess
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path


class GitExecutableNotFoundError(RuntimeError):
    """Git is unavailable on the current executable search path."""

    def __init__(self) -> None:
        """Initialize the stable missing-executable diagnostic."""
        super().__init__("git executable was not found")


def commit_messages(repository: Path, base: str, head: str) -> tuple[str, ...]:
    """Return complete commit messages from an exclusive Git revision range."""
    git_executable = shutil.which("git")
    if git_executable is None:
        raise GitExecutableNotFoundError

    result = subprocess.run(  # noqa: S603 - Git is resolved from the executable search path.
        [
            git_executable,
            "-C",
            str(repository),
            "log",
            "--format=%B%x00",
            f"{base}..{head}",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return tuple(message.strip() for message in result.stdout.split("\x00") if message.strip())
