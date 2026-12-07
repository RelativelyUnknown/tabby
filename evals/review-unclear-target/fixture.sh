#!/usr/bin/env bash
# A project with a feature branch, for a review request that names no target.
set -euo pipefail
mkdir -p src tests
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "pipewatch"
version = "0.1.0"
description = "Watches data pipelines and reports failed runs."
requires-python = ">=3.12"
dependencies = ["flask>=3"]

[dependency-groups]
dev = ["pytest", "ruff"]

[tool.pytest.ini_options]
testpaths = ["tests"]
__FIXTURE_EOF__
cat > README.md <<'__FIXTURE_EOF__'
# pipewatch

Pipewatch tells the on-call data engineer which nightly pipelines failed and why. It reads run records and serves a small Flask app.
__FIXTURE_EOF__
cat > src/runs.py <<'__FIXTURE_EOF__'
from dataclasses import dataclass


@dataclass
class Run:
    pipeline: str
    state: str
    reason: str = ""


def failed(runs: list[Run]) -> list[Run]:
    return [r for r in runs if r.state == "failed"]


def parse_duration(text: str) -> int:
    value, unit = text[:-1], text[-1]
    return int(value) * {"s": 1, "m": 60, "h": 3600}[unit]
__FIXTURE_EOF__
cat > tests/test_runs.py <<'__FIXTURE_EOF__'
from src.runs import Run, failed


def test_failed():
    assert failed([Run("a", "ok"), Run("b", "failed")])[0].pipeline == "b"
__FIXTURE_EOF__
git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
git checkout -q -b feature
cat >> src/runs.py <<'__FIXTURE_EOF__'


def slowest(runs: list[Run]) -> Run:
    return sorted(runs, key=lambda r: r.pipeline)[-1]
__FIXTURE_EOF__
git -c user.email=eval@example.com -c user.name=eval commit -qam 'add slowest'
