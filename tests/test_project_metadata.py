# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Tests for standardized Python project metadata."""

import tomllib
from pathlib import Path
from typing import cast


def project_metadata() -> dict[str, object]:
    """Load the PEP 621 project table from the repository configuration."""
    with Path("pyproject.toml").open("rb") as pyproject:
        configuration = tomllib.load(pyproject)
    return cast("dict[str, object]", configuration["project"])


def test_project_identifies_its_organization_and_audience() -> None:
    """Publish organization ownership and package discovery metadata."""
    project = project_metadata()

    assert project["authors"] == [
        {"name": "ODISSEI"},
        {"name": "DANS-KNAW"},
        {"name": "Laurens Tobias", "email": "laurens.tobias@dans.knaw.nl"},
    ]
    assert project["maintainers"] == [
        {"name": "ODISSEI maintainers"},
        {"name": "Laurens Tobias", "email": "laurens.tobias@dans.knaw.nl"},
    ]
    assert project["keywords"] == [
        "ODISSEI",
        "repository-automation",
        "software-quality",
    ]
    assert project["classifiers"] == [
        "Development Status :: 3 - Alpha",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.14",
        "Typing :: Typed",
    ]
    assert project["license"] == "Apache-2.0"
    assert project["license-files"] == ["LICENSE"]


def test_project_publishes_canonical_links() -> None:
    """Expose stable project, support, and contribution destinations."""
    project = project_metadata()

    assert project["urls"] == {
        "Changelog": "https://github.com/odissei-pilot/odissei-repository-tooling/releases",
        "Contributors": "https://github.com/odissei-pilot/odissei-repository-tooling/graphs/contributors",
        "Documentation": "https://github.com/odissei-pilot/odissei-repository-tooling#readme",
        "Homepage": "https://github.com/odissei-pilot/odissei-repository-tooling",
        "Issues": "https://github.com/odissei-pilot/odissei-repository-tooling/issues",
        "Repository": "https://github.com/odissei-pilot/odissei-repository-tooling",
    }
