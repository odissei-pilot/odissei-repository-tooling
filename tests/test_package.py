# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Tests for the repository-tooling package identity."""

from odissei_repository_tooling import __version__


def test_package_version() -> None:
    """Expose the package version through its public interface."""
    assert __version__ == "0.1.0"
