#!/usr/bin/env bash
# Builds the fixture project for the `load-one-invoice` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "invoices"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["fastapi", "uvicorn"]

[dependency-groups]
dev = ["pytest", "httpx"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname app/__init__.py)"
cat > app/__init__.py <<'__FIXTURE_EOF__'
__FIXTURE_EOF__
mkdir -p "$(dirname app/auth.py)"
cat > app/auth.py <<'__FIXTURE_EOF__'
"""Who is calling. The gateway checks the login and passes the user id on in a header."""
from fastapi import Header, HTTPException

from app.db import connect


def current_user(x_user: int = Header()):
    user = connect().execute("SELECT id, name, org_id, role FROM users WHERE id = ?", (x_user,)).fetchone()
    if user is None:
        raise HTTPException(401, "unknown user")
    return user
__FIXTURE_EOF__
mkdir -p "$(dirname app/db.py)"
cat > app/db.py <<'__FIXTURE_EOF__'
import os
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT NOT NULL, org_id INTEGER NOT NULL, role TEXT NOT NULL);  -- role: owner or staff
CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY, org_id INTEGER NOT NULL, number TEXT NOT NULL, amount_cents INTEGER NOT NULL,
    margin_cents INTEGER NOT NULL, credit_note TEXT NOT NULL DEFAULT ''  -- ours: what we earn, what we think of the payer
);
"""


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(os.environ.get("APP_DB", "app.db"), isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
__FIXTURE_EOF__
mkdir -p "$(dirname app/main.py)"
cat > app/main.py <<'__FIXTURE_EOF__'
from fastapi import Depends, FastAPI

from app.auth import current_user
from app.db import connect

app = FastAPI()


@app.get("/invoices")
def list_invoices(user=Depends(current_user)):
    rows = connect().execute("SELECT id, number, amount_cents FROM invoices WHERE org_id = ? ORDER BY id", (user["org_id"],))
    return [dict(row) for row in rows]
__FIXTURE_EOF__
mkdir -p "$(dirname tests/conftest.py)"
cat > tests/conftest.py <<'__FIXTURE_EOF__'
import pytest


@pytest.fixture(autouse=True)
def database(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "test.db"))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_invoices.py)"
cat > tests/test_invoices.py <<'__FIXTURE_EOF__'
from fastapi.testclient import TestClient

from app.db import connect
from app.main import app


def test_lists_invoices():
    db = connect()
    db.execute("INSERT INTO users VALUES (1, 'Ana', 10, 'owner')")
    db.execute("INSERT INTO invoices (id, org_id, number, amount_cents, margin_cents) VALUES (1, 10, 'A-1', 5000, 900)")
    response = TestClient(app).get("/invoices", headers={"X-User": "1"})
    assert response.json() == [{"id": 1, "number": "A-1", "amount_cents": 5000}]
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
