# Copyright (c) 2026 ODISSEI
# SPDX-License-Identifier: Apache-2.0
"""Tests for the repository-tooling continuous-integration workflow."""

import re
from pathlib import Path
from typing import cast

import yaml

WORKFLOW_PATH = Path(".github/workflows/ci.yml")
EXPECTED_JOBS = {"commits", "quality"}
IMMUTABLE_ACTION_REFERENCE = re.compile(r"^[^@]+@[0-9a-f]{40}$")
REQUIRED_COMMANDS = (
    "odissei-repos commits",
    "uv lock --check",
    "ruff check .",
    "ruff format --check .",
    "mypy src tests",
    "pytest",
)


def test_workflow_enforces_commit_and_python_quality() -> None:
    """Require complete history, commit policy, and all Python quality gates."""
    workflow = cast("dict[str, object]", yaml.safe_load(WORKFLOW_PATH.read_text()))
    jobs = cast("dict[str, dict[str, object]]", workflow["jobs"])

    assert set(jobs) == EXPECTED_JOBS

    commit_steps = cast("list[dict[str, object]]", jobs["commits"]["steps"])
    checkout_step = next(
        step for step in commit_steps if str(step.get("uses", "")).startswith("actions/checkout@")
    )
    checkout_options = cast("dict[str, object]", checkout_step["with"])
    assert checkout_options["fetch-depth"] == 0

    action_references = [
        str(step["uses"])
        for job in jobs.values()
        for step in cast("list[dict[str, object]]", job["steps"])
        if "uses" in step
    ]
    assert action_references
    assert all(IMMUTABLE_ACTION_REFERENCE.fullmatch(reference) for reference in action_references)

    run_commands = "\n".join(
        str(step["run"])
        for job in jobs.values()
        for step in cast("list[dict[str, object]]", job["steps"])
        if "run" in step
    )
    for command in REQUIRED_COMMANDS:
        assert command in run_commands
