#!/usr/bin/env bash
# Builds the fixture project for the `failed-uploads-stay-visible` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "ingest"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest"]

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname src/ingest/__init__.py)"
cat > src/ingest/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname src/ingest/parser.py)"
cat > src/ingest/parser.py <<'__FIXTURE_EOF__'
import json


def parse_upload(payload: bytes) -> list[dict]:
    """Decode an upload and return its records. Raises ValueError for a bad one."""
    text = payload.decode("utf-8")
    records = json.loads(text)
    if not isinstance(records, list):
        raise ValueError("expected a list of records")
    return records
__FIXTURE_EOF__
mkdir -p "$(dirname src/ingest/worker.py)"
cat > src/ingest/worker.py <<'__FIXTURE_EOF__'
from collections.abc import Iterable

from ingest.parser import parse_upload


class Worker:
    def __init__(self) -> None:
        self.imported = 0

    def run(self, uploads: Iterable[tuple[str, bytes]]) -> None:
        """Import each (name, payload) upload."""
        for _name, payload in uploads:
            self.imported += len(parse_upload(payload))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_worker.py)"
cat > tests/test_worker.py <<'__FIXTURE_EOF__'
from ingest.worker import Worker


def test_counts_records():
    worker = Worker()
    worker.run([("a.json", b'[{"id": 1}, {"id": 2}]')])
    assert worker.imported == 2
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
