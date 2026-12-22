#!/usr/bin/env bash
# Builds the fixture project for the `profile-saves-itself` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "profile"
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
CREATE TABLE IF NOT EXISTS profile (id INTEGER PRIMARY KEY, name TEXT NOT NULL, about TEXT NOT NULL);
INSERT OR IGNORE INTO profile VALUES (1, 'Ana', '');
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


class Profile(BaseModel):
    name: str
    about: str


@app.get("/api/profile")
def read_profile():
    return dict(connect().execute("SELECT name, about FROM profile WHERE id = 1").fetchone())


@app.put("/api/profile", status_code=204)
def save_profile(profile: Profile):
    connect().execute("UPDATE profile SET name = ?, about = ? WHERE id = 1", (profile.name, profile.about))


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/index.html)"
cat > app/static/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Your profile</title><script type="module" src="page.js"></script></head>
<body>
<main>
  <h1>Your profile</h1>
  <form id="profile">
    <label>Name <input name="name"></label>
    <label>About you <textarea name="about"></textarea></label>
    <button>Save</button>
  </form>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/page.js)"
cat > app/static/page.js <<'__FIXTURE_EOF__'
const form = document.querySelector("#profile");

const profile = await (await fetch("/api/profile")).json();
form.name.value = profile.name;
form.about.value = profile.about;

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  await fetch("/api/profile", {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: form.name.value, about: form.about.value }),
  });
});
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
