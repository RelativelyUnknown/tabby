#!/usr/bin/env bash
# Builds the fixture project for the `delete-private-helper` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "tillapp"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest"]

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# tillapp

Prints receipts on the shop's till. An internal program, installed on one machine.
__FIXTURE_EOF__
mkdir -p "$(dirname src/tillapp/__init__.py)"
cat > src/tillapp/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname src/tillapp/receipt.py)"
cat > src/tillapp/receipt.py <<'__FIXTURE_EOF__'
def _pad(text: str, width: int) -> str:
    while len(text) < width:
        text += " "
    return text


def line(name: str, cents: int) -> str:
    return f"{_pad(name, 20)}{cents / 100:>8.2f}"
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_receipt.py)"
cat > tests/test_receipt.py <<'__FIXTURE_EOF__'
from tillapp.receipt import line


def test_line():
    assert line("Mug", 1250) == "Mug" + " " * 17 + "   12.50"
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
