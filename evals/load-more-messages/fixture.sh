#!/usr/bin/env bash
# Builds the fixture project for the `load-more-messages` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "messages"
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
CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, text TEXT NOT NULL);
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
from pydantic import BaseModel

from app.db import connect

app = FastAPI()


class MessageIn(BaseModel):
    text: str


@app.get("/api/messages")
def list_messages():
    return [dict(row) for row in connect().execute("SELECT id, text FROM messages ORDER BY id DESC")]


@app.post("/api/messages", status_code=201)
def add_message(message: MessageIn):
    return {"id": connect().execute("INSERT INTO messages (text) VALUES (?)", (message.text,)).lastrowid}


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/index.html)"
cat > app/static/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Messages</title><script type="module" src="page.js"></script></head>
<body>
<main>
  <h1>Messages</h1>
  <ul id="messages"></ul>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/page.js)"
cat > app/static/page.js <<'__FIXTURE_EOF__'
const list = document.querySelector("#messages");

function show(message) {
  const item = document.createElement("li");
  item.textContent = message.text;
  list.append(item);
}

for (const message of await (await fetch("/api/messages")).json()) show(message);
__FIXTURE_EOF__
mkdir -p "$(dirname tests/conftest.py)"
cat > tests/conftest.py <<'__FIXTURE_EOF__'
import pytest


@pytest.fixture(autouse=True)
def database(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "test.db"))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_messages.py)"
cat > tests/test_messages.py <<'__FIXTURE_EOF__'
from fastapi.testclient import TestClient

from app.main import app


def test_adds_a_message():
    client = TestClient(app)
    assert client.post("/api/messages", json={"text": "hello"}).status_code == 201
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
