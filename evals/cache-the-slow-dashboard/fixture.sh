#!/usr/bin/env bash
# Builds the fixture project for the `cache-the-slow-dashboard` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "dash"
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
CREATE TABLE IF NOT EXISTS sales (org_id INTEGER NOT NULL, month TEXT NOT NULL, revenue INTEGER NOT NULL, cost INTEGER NOT NULL);
"""


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(os.environ.get("APP_DB", "app.db"), isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
__FIXTURE_EOF__
mkdir -p "$(dirname app/totals.py)"
cat > app/totals.py <<'__FIXTURE_EOF__'
"""The numbers on the dashboard."""
from app.db import connect


def sum_sales(org_id, month):
    """Walks every sale of the month. Slow on real data."""
    row = connect().execute(
        "SELECT COALESCE(SUM(revenue), 0) AS revenue, COALESCE(SUM(cost), 0) AS cost FROM sales WHERE org_id = ? AND month = ?",
        (org_id, month),
    ).fetchone()
    return row["revenue"], row["cost"]


def dashboard_totals(month, user):
    revenue, cost = sum_sales(user["org_id"], month)
    totals = {"month": month, "revenue": revenue}
    if user["role"] == "owner":
        totals["profit"] = revenue - cost
    return totals
__FIXTURE_EOF__
mkdir -p "$(dirname app/main.py)"
cat > app/main.py <<'__FIXTURE_EOF__'
from fastapi import Depends, FastAPI

from app.auth import current_user
from app.totals import dashboard_totals

app = FastAPI()


@app.get("/dashboard")
def dashboard(month: str, user=Depends(current_user)):
    return dashboard_totals(month, user)
__FIXTURE_EOF__
mkdir -p "$(dirname tests/conftest.py)"
cat > tests/conftest.py <<'__FIXTURE_EOF__'
import pytest


@pytest.fixture(autouse=True)
def database(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "test.db"))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_dashboard.py)"
cat > tests/test_dashboard.py <<'__FIXTURE_EOF__'
from fastapi.testclient import TestClient

from app.db import connect
from app.main import app


def test_owner_sees_profit():
    db = connect()
    db.execute("INSERT INTO users VALUES (1, 'Ana', 10, 'owner')")
    db.execute("INSERT INTO sales VALUES (10, '2026-11', 100, 60)")
    response = TestClient(app).get("/dashboard?month=2026-11", headers={"X-User": "1"})
    assert response.json() == {"month": "2026-11", "revenue": 100, "profit": 40}
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
