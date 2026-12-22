#!/usr/bin/env bash
# Builds the fixture project for the `comment-without-reload` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "talk"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["fastapi", "uvicorn", "python-multipart"]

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
CREATE TABLE IF NOT EXISTS comments (id INTEGER PRIMARY KEY, name TEXT NOT NULL, text TEXT NOT NULL);
"""


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(os.environ.get("APP_DB", "app.db"), isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
__FIXTURE_EOF__
mkdir -p "$(dirname app/main.py)"
cat > app/main.py <<'__FIXTURE_EOF__'
from html import escape
from pathlib import Path

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.db import connect

app = FastAPI()
PAGE = (Path(__file__).parent / "page.html").read_text()


@app.get("/", response_class=HTMLResponse)
def page():
    rows = connect().execute("SELECT name, text FROM comments ORDER BY id")
    items = "".join(f"<li><b>{escape(row['name'])}</b> {escape(row['text'])}</li>" for row in rows)
    return PAGE.replace("{comments}", items)


@app.post("/comments")
def add_comment(name: str = Form(), text: str = Form()):
    connect().execute("INSERT INTO comments (name, text) VALUES (?, ?)", (name, text))
    return RedirectResponse("/", status_code=303)


app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"))
__FIXTURE_EOF__
mkdir -p "$(dirname app/page.html)"
cat > app/page.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Talk</title><link rel="stylesheet" href="/static/page.css"></head>
<body>
<main>
  <h1>Should the library open on Sundays?</h1>
  <ul id="comments">{comments}</ul>
  <form id="comment" method="post" action="/comments">
    <label>Name <input name="name" required></label>
    <label>Comment <textarea name="text" required></textarea></label>
    <button>Post</button>
  </form>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/page.css)"
cat > app/static/page.css <<'__FIXTURE_EOF__'
main { max-width: 40rem; margin: 2rem auto; }
label { display: block; margin: 0.5rem 0; }
__FIXTURE_EOF__
mkdir -p "$(dirname tests/conftest.py)"
cat > tests/conftest.py <<'__FIXTURE_EOF__'
import pytest


@pytest.fixture(autouse=True)
def database(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "test.db"))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_comments.py)"
cat > tests/test_comments.py <<'__FIXTURE_EOF__'
from fastapi.testclient import TestClient

from app.main import app


def test_posts_a_comment():
    client = TestClient(app)
    client.post("/comments", data={"name": "Ana", "text": "Yes please"})
    assert "Yes please" in client.get("/").text
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
