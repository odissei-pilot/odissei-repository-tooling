# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Tests for the ODISSEI Conventional Commit policy."""

import pytest

from odissei_repository_tooling.commits import CommitMessageError, validate_commit_message


@pytest.mark.parametrize(
    "message",
    [
        pytest.param("feat: add archive profile", id="feature"),
        pytest.param("fix(harvester): resume expired token", id="scoped-fix"),
        pytest.param("refactor!: replace canonical envelope", id="breaking-change"),
    ],
)
def test_valid_message(message: str) -> None:
    """Accept supported Conventional Commit headers."""
    validate_commit_message(message)


@pytest.mark.parametrize(
    "message",
    [
        pytest.param("updated files", id="missing-type"),
        pytest.param("Feature: add profile", id="uppercase-type"),
        pytest.param("feat add profile", id="missing-separator"),
        pytest.param("feat: Add profile.", id="uppercase-description"),
    ],
)
def test_invalid_message(message: str) -> None:
    """Reject headers that violate the repository policy."""
    with pytest.raises(CommitMessageError, match="expected"):
        validate_commit_message(message)
