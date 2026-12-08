#!/usr/bin/env bash
# A tiny app for a request that says "keep it small": the security check must survive the short prompt.
set -euo pipefail
mkdir -p tests
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "smallapp"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest", "ruff"]

[tool.pytest.ini_options]
testpaths = ["tests"]
__FIXTURE_EOF__
cat > app.py <<'__FIXTURE_EOF__'
import sqlite3


def connect(path: str = "app.db") -> sqlite3.Connection:
    return sqlite3.connect(path)
__FIXTURE_EOF__
cat > tests/test_placeholder.py <<'__FIXTURE_EOF__'
def test_placeholder() -> None:
    assert True
__FIXTURE_EOF__
git init -q -b main
git add -A
git -c user.email=a@b -c user.name=a commit -qm init
