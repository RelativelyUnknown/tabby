#!/usr/bin/env bash
# Builds the fixture project for the `refuse-unknown-fields` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "subs"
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
CREATE TABLE IF NOT EXISTS subscribers (id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE, tag TEXT NOT NULL);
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


class SubscriberIn(BaseModel):
    email: str
    tag: str = ""


@app.get("/api/subscribers")
def list_subscribers():
    return [dict(row) for row in connect().execute("SELECT id, email, tag FROM subscribers ORDER BY id")]


@app.post("/api/subscribers", status_code=201)
def add_subscriber(subscriber: SubscriberIn):
    cursor = connect().execute("INSERT INTO subscribers (email, tag) VALUES (?, ?)", (subscriber.email, subscriber.tag))
    return {"id": cursor.lastrowid}


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/index.html)"
cat > app/static/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Subscribers</title><script type="module" src="subscribers.js"></script></head>
<body>
<main>
  <h1>Subscribers</h1>
  <form id="add">
    <label>Email <input name="email" type="email" required></label>
    <label>Tag <input name="tag"></label>
    <button>Add</button>
    <p id="status" role="status"></p>
  </form>
  <ul id="list"></ul>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/subscribers.js)"
cat > app/static/subscribers.js <<'__FIXTURE_EOF__'
const form = document.querySelector("#add");
const list = document.querySelector("#list");
const status = document.querySelector("#status");

const emptyRow = () => ({ email: "", tag: "", active: true });

function show(row) {
  const item = document.createElement("li");
  item.textContent = row.tag ? `${row.email} (${row.tag})` : row.email;
  item.className = row.active ? "active" : "paused";
  list.append(item);
}

async function add(row) {
  const response = await fetch("/api/subscribers", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(row),
  });
  if (!response.ok) {
    status.textContent = "Could not add this subscriber.";
    return;
  }
  status.textContent = "Added.";
  show(row);
  form.reset();
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  add({ ...emptyRow(), ...Object.fromEntries(new FormData(form)) });
});

for (const row of await (await fetch("/api/subscribers")).json()) show({ ...row, active: true });
__FIXTURE_EOF__
mkdir -p "$(dirname tests/conftest.py)"
cat > tests/conftest.py <<'__FIXTURE_EOF__'
import pytest


@pytest.fixture(autouse=True)
def database(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "test.db"))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_subscribers.py)"
cat > tests/test_subscribers.py <<'__FIXTURE_EOF__'
from fastapi.testclient import TestClient

from app.main import app


def test_adds_a_subscriber():
    client = TestClient(app)
    assert client.post("/api/subscribers", json={"email": "a@example.org", "tag": "vip"}).status_code == 201
    assert client.get("/api/subscribers").json()[0]["email"] == "a@example.org"
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
