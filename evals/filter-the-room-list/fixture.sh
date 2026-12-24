#!/usr/bin/env bash
# Builds the fixture project for the `filter-the-room-list` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "rooms"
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
mkdir -p "$(dirname app/main.py)"
cat > app/main.py <<'__FIXTURE_EOF__'
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()
ROOMS = [("Oak", "North"), ("Elm", "North"), ("Ash", "South"), ("Fir", "South"), ("Yew", "Annex")]


@app.get("/api/buildings")
def buildings():
    return sorted({building for _, building in ROOMS})


@app.get("/api/rooms")
def rooms(building: str = ""):
    return [{"name": name, "building": at} for name, at in ROOMS if building in ("", at)]


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/index.html)"
cat > app/static/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Rooms</title><script type="module" src="page.js"></script></head>
<body>
<main>
  <h1>Rooms</h1>
  <ul id="rooms"></ul>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/page.js)"
cat > app/static/page.js <<'__FIXTURE_EOF__'
const list = document.querySelector("#rooms");

async function load() {
  const rooms = await (await fetch("/api/rooms")).json();
  list.replaceChildren(
    ...rooms.map((room) => {
      const item = document.createElement("li");
      item.textContent = room.name;
      return item;
    }),
  );
}

load();
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
