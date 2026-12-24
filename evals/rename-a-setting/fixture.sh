#!/usr/bin/env bash
# Builds the fixture project for the `rename-a-setting` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "guestbook"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest", "httpx"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname guestbook/__init__.py)"
cat > guestbook/__init__.py <<'__FIXTURE_EOF__'
__FIXTURE_EOF__
mkdir -p "$(dirname guestbook/settings.py)"
cat > guestbook/settings.py <<'__FIXTURE_EOF__'
"""Everything Guestbook reads from its environment."""
import os

DB_DSN = os.environ.get("DB_DSN", "sqlite:///guestbook.db")
__FIXTURE_EOF__
mkdir -p "$(dirname guestbook/db.py)"
cat > guestbook/db.py <<'__FIXTURE_EOF__'
import sqlite3

from guestbook import settings


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(settings.DB_DSN.removeprefix("sqlite:///"))
    conn.execute("CREATE TABLE IF NOT EXISTS entries (id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
    return conn
__FIXTURE_EOF__
mkdir -p "$(dirname guestbook/__main__.py)"
cat > guestbook/__main__.py <<'__FIXTURE_EOF__'
from guestbook.db import connect

if __name__ == "__main__":
    for (text,) in connect().execute("SELECT text FROM entries ORDER BY id"):
        print(text)
__FIXTURE_EOF__
mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# Guestbook

A guestbook you run on your own server. About 400 clubs and schools do.

## Install

```bash
docker run -d -e DB_DSN=sqlite:////data/guestbook.db -v guestbook:/data ghcr.io/guestbook/guestbook:2
```

Upgrade with `docker pull ghcr.io/guestbook/guestbook:2` and start it again.
__FIXTURE_EOF__
mkdir -p "$(dirname CHANGELOG.md)"
cat > CHANGELOG.md <<'__FIXTURE_EOF__'
# Changelog

## Unreleased

## 2.3.0

- Faster start.
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_db.py)"
cat > tests/test_db.py <<'__FIXTURE_EOF__'
from guestbook import settings
from guestbook.db import connect


def test_keeps_an_entry(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "DB_DSN", f"sqlite:///{tmp_path / 'g.db'}")
    conn = connect()
    conn.execute("INSERT INTO entries (text) VALUES ('hello')")
    assert conn.execute("SELECT text FROM entries").fetchall() == [("hello",)]
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
