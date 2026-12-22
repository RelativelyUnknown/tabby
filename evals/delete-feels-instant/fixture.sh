#!/usr/bin/env bash
# Builds the fixture project for the `delete-feels-instant` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "photos"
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
CREATE TABLE IF NOT EXISTS photos (id INTEGER PRIMARY KEY, title TEXT NOT NULL, in_album INTEGER NOT NULL DEFAULT 0);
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

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from app.db import connect

app = FastAPI()


@app.get("/api/photos")
def list_photos():
    return [dict(row) for row in connect().execute("SELECT id, title FROM photos ORDER BY id")]


@app.delete("/api/photos/{id}", status_code=204)
def delete_photo(id: int):
    row = connect().execute("SELECT in_album FROM photos WHERE id = ?", (id,)).fetchone()
    if row and row["in_album"]:
        raise HTTPException(409, "This photo is in an album.")
    connect().execute("DELETE FROM photos WHERE id = ?", (id,))


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/index.html)"
cat > app/static/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Photos</title><script type="module" src="page.js"></script></head>
<body>
<main>
  <h1>Photos</h1>
  <ul id="photos"></ul>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/page.js)"
cat > app/static/page.js <<'__FIXTURE_EOF__'
const list = document.querySelector("#photos");

async function remove(photo, item) {
  await fetch(`/api/photos/${photo.id}`, { method: "DELETE" });
  item.remove();
}

function show(photo) {
  const item = document.createElement("li");
  const button = document.createElement("button");
  button.textContent = `Delete ${photo.title}`;
  button.addEventListener("click", () => remove(photo, item));
  item.append(photo.title, " ", button);
  list.append(item);
}

for (const photo of await (await fetch("/api/photos")).json()) show(photo);
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
