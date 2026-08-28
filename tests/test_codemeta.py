# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Tests for CodeMeta JSON-LD project metadata."""

import json
import tomllib
from pathlib import Path
from typing import cast


def load_json_object(path: Path) -> dict[str, object]:
    """Load a JSON document whose root must be an object."""
    return cast("dict[str, object]", json.loads(path.read_text(encoding="utf-8")))


def test_codemeta_identifies_the_software_and_organizations() -> None:
    """Describe the repository and only its approved organizational authors."""
    codemeta = load_json_object(Path("codemeta.json"))

    assert codemeta["@context"] == ["https://w3id.org/codemeta/3.0", "https://schema.org"]
    assert codemeta["@type"] == "SoftwareSourceCode"
    assert codemeta["@id"] == "https://github.com/odissei-pilot/odissei-repository-tooling"
    assert codemeta["name"] == "ODISSEI Repository Tooling"
    assert codemeta["dateCreated"] == "2026-08-27"
    assert codemeta["author"] == [
        {
            "@type": "Organization",
            "name": "ODISSEI",
            "url": "https://odissei-data.nl/",
        },
        {
            "@id": "https://ror.org/008pnp284",
            "@type": "Organization",
            "name": "DANS-KNAW",
            "url": "https://dans.knaw.nl/",
        },
        {
            "@id": "https://orcid.org/0009-0006-9142-8222",
            "@type": "Person",
            "affiliation": {
                "@id": "https://ror.org/008pnp284",
                "@type": "Organization",
                "name": "DANS-KNAW",
            },
            "email": "laurens.tobias@dans.knaw.nl",
            "familyName": "Tobias",
            "givenName": "Laurens",
        },
    ]


def test_codemeta_identifies_the_maintainer_by_orcid_and_affiliation() -> None:
    """Publish the responsible maintainer with durable identifiers."""
    codemeta = load_json_object(Path("codemeta.json"))

    assert codemeta["maintainer"] == [
        {
            "@type": "Organization",
            "name": "ODISSEI maintainers",
            "url": "https://github.com/odissei-pilot",
        },
        {
            "@id": "https://orcid.org/0009-0006-9142-8222",
            "@type": "Person",
            "affiliation": {
                "@id": "https://ror.org/008pnp284",
                "@type": "Organization",
                "name": "DANS-KNAW",
            },
            "email": "laurens.tobias@dans.knaw.nl",
            "familyName": "Tobias",
            "givenName": "Laurens",
        },
    ]


def test_codemeta_matches_pep621_identity_and_links() -> None:
    """Keep CodeMeta identity, version, license, and links aligned with PEP 621."""
    codemeta = load_json_object(Path("codemeta.json"))
    with Path("pyproject.toml").open("rb") as pyproject_file:
        project = tomllib.load(pyproject_file)["project"]

    assert codemeta["version"] == project["version"]
    assert codemeta["description"] == project["description"]
    assert codemeta["license"] == "https://spdx.org/licenses/Apache-2.0.html"
    assert codemeta["codeRepository"] == project["urls"]["Repository"]
    assert codemeta["issueTracker"] == project["urls"]["Issues"]
    assert codemeta["readme"] == project["urls"]["Documentation"]
