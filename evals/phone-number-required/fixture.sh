#!/usr/bin/env bash
# Builds the fixture project for the `phone-number-required` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "crm"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest", "httpx"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname crm/__init__.py)"
cat > crm/__init__.py <<'__FIXTURE_EOF__'
__FIXTURE_EOF__
mkdir -p "$(dirname crm/migrations/001_customers.sql)"
cat > crm/migrations/001_customers.sql <<'__FIXTURE_EOF__'
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL);
__FIXTURE_EOF__
mkdir -p "$(dirname crm/migrations/002_city.sql)"
cat > crm/migrations/002_city.sql <<'__FIXTURE_EOF__'
ALTER TABLE customers ADD COLUMN city TEXT NOT NULL DEFAULT '';
__FIXTURE_EOF__
mkdir -p "$(dirname crm/migrate.py)"
cat > crm/migrate.py <<'__FIXTURE_EOF__'
"""Runs the files in migrations/ that this database has not had yet, in order of their names."""
import sqlite3
from pathlib import Path

FOLDER = Path(__file__).parent / "migrations"


def migrate(conn: sqlite3.Connection) -> None:
    conn.execute("CREATE TABLE IF NOT EXISTS applied (name TEXT PRIMARY KEY)")
    done = {row[0] for row in conn.execute("SELECT name FROM applied")}
    for path in sorted(FOLDER.glob("*.sql")):
        if path.name not in done:
            conn.executescript(path.read_text())
            conn.execute("INSERT INTO applied VALUES (?)", (path.name,))
    conn.commit()
__FIXTURE_EOF__
mkdir -p "$(dirname crm/customers.py)"
cat > crm/customers.py <<'__FIXTURE_EOF__'
import sqlite3


def create_customer(conn: sqlite3.Connection, name: str, email: str) -> int:
    """Store a customer and return the id. Raises ValueError when something is missing."""
    if not name.strip() or not email.strip():
        raise ValueError("name and email are required")
    cursor = conn.execute("INSERT INTO customers (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    return cursor.lastrowid
__FIXTURE_EOF__
mkdir -p "$(dirname crm/signup.py)"
cat > crm/signup.py <<'__FIXTURE_EOF__'
import sqlite3

from crm.customers import create_customer


def sign_up(conn: sqlite3.Connection, form: dict[str, str]) -> int:
    """Handle the sign-up form. Its fields are name, email and phone (used for the welcome call)."""
    return create_customer(conn, form["name"], form["email"])
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_customers.py)"
cat > tests/test_customers.py <<'__FIXTURE_EOF__'
import sqlite3

from crm.migrate import migrate
from crm.signup import sign_up


def test_signs_up():
    conn = sqlite3.connect(":memory:")
    migrate(conn)
    assert sign_up(conn, {"name": "Ana", "email": "ana@example.org", "phone": "0470 12 34 56"}) == 1
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
