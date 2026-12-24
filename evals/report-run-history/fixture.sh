#!/usr/bin/env bash
# Builds the fixture project for the `report-run-history` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "reports"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest"]

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname src/reports/__init__.py)"
cat > src/reports/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname src/reports/scheduler.py)"
cat > src/reports/scheduler.py <<'__FIXTURE_EOF__'
from collections.abc import Callable


class Scheduler:
    def __init__(self) -> None:
        self._reports: dict[str, Callable[[], None]] = {}

    def register(self, name: str, report: Callable[[], None]) -> None:
        self._reports[name] = report

    def run_round(self) -> None:
        """Run every registered report once, in the order they were registered."""
        for report in self._reports.values():
            report()
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_scheduler.py)"
cat > tests/test_scheduler.py <<'__FIXTURE_EOF__'
from reports.scheduler import Scheduler


def test_runs_every_report():
    ran = []
    scheduler = Scheduler()
    scheduler.register("sales", lambda: ran.append("sales"))
    scheduler.register("stock", lambda: ran.append("stock"))
    scheduler.run_round()
    assert ran == ["sales", "stock"]
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
