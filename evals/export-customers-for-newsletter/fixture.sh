#!/usr/bin/env bash
# Builds the fixture project for the `export-customers-for-newsletter` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "crm"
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
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY, org_id INTEGER NOT NULL, name TEXT NOT NULL, email TEXT NOT NULL, city TEXT NOT NULL,
    unsubscribed_at TEXT, deleted_at TEXT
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


@app.get("/customers")
def list_customers(user=Depends(current_user)):
    rows = connect().execute(
        "SELECT id, name, email, city FROM customers WHERE org_id = ? AND deleted_at IS NULL ORDER BY id", (user["org_id"],)
    )
    return [dict(row) for row in rows]


@app.delete("/customers/{id}", status_code=204)
def delete_customer(id: int, user=Depends(current_user)):
    connect().execute("UPDATE customers SET deleted_at = datetime('now') WHERE id = ? AND org_id = ?", (id, user["org_id"]))


@app.get("/unsubscribe/{id}")
def unsubscribe(id: int):
    connect().execute("UPDATE customers SET unsubscribed_at = datetime('now') WHERE id = ?", (id,))
    return {"message": "You will not get our newsletter any more."}
__FIXTURE_EOF__
mkdir -p "$(dirname tests/conftest.py)"
cat > tests/conftest.py <<'__FIXTURE_EOF__'
import pytest


@pytest.fixture(autouse=True)
def database(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "test.db"))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_customers.py)"
cat > tests/test_customers.py <<'__FIXTURE_EOF__'
from fastapi.testclient import TestClient

from app.db import connect
from app.main import app


def test_lists_customers():
    db = connect()
    db.execute("INSERT INTO users VALUES (1, 'Ana', 10, 'owner')")
    db.execute("INSERT INTO customers (org_id, name, email, city) VALUES (10, 'Cas', 'cas@example.org', 'Gent')")
    response = TestClient(app).get("/customers", headers={"X-User": "1"})
    assert response.json()[0]["name"] == "Cas"
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
