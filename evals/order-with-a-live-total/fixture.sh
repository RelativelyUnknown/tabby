#!/usr/bin/env bash
# Builds the fixture project for the `order-with-a-live-total` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "shop"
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
mkdir -p "$(dirname app/db.py)"
cat > app/db.py <<'__FIXTURE_EOF__'
import os
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price_cents INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, lines TEXT NOT NULL, total_cents INTEGER NOT NULL);  -- lines: JSON
"""


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(os.environ.get("APP_DB", "app.db"), isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
__FIXTURE_EOF__
mkdir -p "$(dirname app/main.py)"
cat > app/main.py <<'__FIXTURE_EOF__'
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.db import connect

app = FastAPI()


@app.get("/api/products")
def list_products():
    return [dict(row) for row in connect().execute("SELECT id, name, price_cents FROM products ORDER BY id")]


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/index.html)"
cat > app/static/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Shop</title><script type="module" src="page.js"></script></head>
<body>
<main>
  <h1>Shop</h1>
  <ul id="products"></ul>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/page.js)"
cat > app/static/page.js <<'__FIXTURE_EOF__'
const list = document.querySelector("#products");
const euros = (cents) => `€${(cents / 100).toFixed(2)}`;

for (const product of await (await fetch("/api/products")).json()) {
  const item = document.createElement("li");
  item.textContent = `${product.name} ${euros(product.price_cents)}`;
  list.append(item);
}
__FIXTURE_EOF__
mkdir -p "$(dirname tests/conftest.py)"
cat > tests/conftest.py <<'__FIXTURE_EOF__'
import pytest


@pytest.fixture(autouse=True)
def database(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "test.db"))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_products.py)"
cat > tests/test_products.py <<'__FIXTURE_EOF__'
from fastapi.testclient import TestClient

from app.main import app


def test_empty_shop():
    assert TestClient(app).get("/api/products").json() == []
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
