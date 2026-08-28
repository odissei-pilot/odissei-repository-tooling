# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Immutable models for the ODISSEI repository inventory."""

from enum import StrEnum
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, model_validator


class DuplicateRepositoryNameError(ValueError):
    """A repository manifest contains a duplicate repository name."""

    def __init__(self) -> None:
        """Initialize the stable validation error message."""
        super().__init__("duplicate repository name")


class RepositoryKind(StrEnum):
    """Supported repository template categories."""

    PYTHON_LIBRARY = "python-library"
    PYTHON_SERVICE = "python-service"
    TYPESCRIPT_WEB = "typescript-web"
    DEPLOYMENT = "deployment"


class RepositoryDefinition(BaseModel):
    """A single independently versioned ODISSEI repository."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    name: str = Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    kind: RepositoryKind
    description: str = Field(min_length=1, max_length=200)


class RepositoryManifest(BaseModel):
    """The authoritative collection of planned ODISSEI repositories."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    repositories: tuple[RepositoryDefinition, ...]

    @model_validator(mode="after")
    def names_are_unique(self) -> Self:
        """Reject ambiguous repository identities."""
        names = [repository.name for repository in self.repositories]
        if len(names) != len(set(names)):
            raise DuplicateRepositoryNameError
        return self
