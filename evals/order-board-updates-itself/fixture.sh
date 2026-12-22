#!/usr/bin/env bash
# Builds the fixture project for the `order-board-updates-itself` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "kitchen"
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
CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, dish TEXT NOT NULL, note TEXT NOT NULL DEFAULT '', done INTEGER NOT NULL DEFAULT 0);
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


class Note(BaseModel):
    note: str


@app.get("/api/orders")
def list_orders():
    return [dict(row) for row in connect().execute("SELECT id, dish, note FROM orders WHERE NOT done ORDER BY id")]


@app.put("/api/orders/{id}/note", status_code=204)
def save_note(id: int, body: Note):
    connect().execute("UPDATE orders SET note = ? WHERE id = ?", (body.note, id))


@app.post("/api/orders/{id}/done", status_code=204)
def finish(id: int):
    connect().execute("UPDATE orders SET done = 1 WHERE id = ?", (id,))


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/index.html)"
cat > app/static/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Orders</title><script type="module" src="page.js"></script></head>
<body>
<main>
  <h1>Orders</h1>
  <ul id="orders"></ul>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/page.js)"
cat > app/static/page.js <<'__FIXTURE_EOF__'
const list = document.querySelector("#orders");

function row(order) {
  const item = document.createElement("li");
  const note = document.createElement("input");
  const save = document.createElement("button");
  const done = document.createElement("button");
  note.value = order.note;
  note.setAttribute("aria-label", `Note for ${order.dish}`);
  save.textContent = "Save note";
  save.addEventListener("click", () =>
    fetch(`/api/orders/${order.id}/note`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ note: note.value }),
    }),
  );
  done.textContent = "Done";
  done.addEventListener("click", async () => {
    await fetch(`/api/orders/${order.id}/done`, { method: "POST" });
    load();
  });
  item.append(order.dish, " ", note, save, done);
  return item;
}

async function load() {
  const orders = await (await fetch("/api/orders")).json();
  list.replaceChildren(...orders.map(row));
}

load();
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
