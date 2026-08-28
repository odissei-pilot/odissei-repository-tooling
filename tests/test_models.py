# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Tests for the authoritative enterprise repository manifest."""

from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError

from odissei_repository_tooling.models import (
    RepositoryDefinition,
    RepositoryKind,
    RepositoryManifest,
)

EXPECTED_REPOSITORY_COUNT = 13


def test_manifest_rejects_duplicate_names() -> None:
    """Prevent two repository definitions from claiming the same name."""
    repository = RepositoryDefinition(
        name="service-a",
        kind=RepositoryKind.PYTHON_SERVICE,
        description="A service",
    )

    with pytest.raises(ValidationError, match="duplicate repository name"):
        RepositoryManifest(repositories=(repository, repository))


def test_repository_name_must_be_kebab_case() -> None:
    """Reject names that cannot be used consistently as repository slugs."""
    with pytest.raises(ValidationError):
        RepositoryDefinition(
            name="Bad_Name",
            kind=RepositoryKind.PYTHON_SERVICE,
            description="Invalid repository name",
        )


def test_repository_manifest_file_is_valid() -> None:
    """Load the committed inventory and require all planned components."""
    raw_manifest = yaml.safe_load(Path("repositories.yaml").read_text(encoding="utf-8"))

    manifest = RepositoryManifest.model_validate(raw_manifest)

    assert len(manifest.repositories) == EXPECTED_REPOSITORY_COUNT
