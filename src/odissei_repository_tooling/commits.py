# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Validation for the ODISSEI Conventional Commit policy."""

import re
from typing import Final

ALLOWED_TYPES: Final = (
    "feat",
    "fix",
    "docs",
    "refactor",
    "perf",
    "test",
    "build",
    "ci",
    "chore",
    "revert",
)
HEADER: Final = re.compile(
    rf"^(?:{'|'.join(ALLOWED_TYPES)})(?:\([a-z0-9-]+\))?!?: [a-z0-9][^\n]{{0,71}}$"
)


class CommitMessageError(ValueError):
    """A commit message violates the ODISSEI policy."""

    def __init__(self) -> None:
        """Initialize the stable policy diagnostic."""
        allowed_types = ", ".join(ALLOWED_TYPES)
        super().__init__(
            "expected '<type>(optional-scope): lowercase description'; "
            f"allowed types: {allowed_types}"
        )


def validate_commit_message(message: str) -> None:
    """Raise a policy error when a commit header is invalid."""
    header = message.splitlines()[0] if message else ""
    if not HEADER.fullmatch(header):
        raise CommitMessageError
