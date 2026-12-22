#!/usr/bin/env bash
# Builds the fixture project for the `search-while-typing` case in the empty workspace.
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
mkdir -p "$(dirname app/main.py)"
cat > app/main.py <<'__FIXTURE_EOF__'
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()
PRODUCTS = ["Mug", "Mug, large", "Muffin tin", "Milk jug", "Tea towel", "Teapot"]


@app.get("/api/products")
def products(q: str = ""):
    return [name for name in PRODUCTS if q.lower() in name.lower()] if q else []


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/index.html)"
cat > app/static/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Products</title><script type="module" src="search.js"></script></head>
<body>
<main>
  <h1>Products</h1>
  <form id="search" role="search">
    <label>Search <input name="q" type="search" autocomplete="off"></label>
    <button>Search</button>
  </form>
  <p id="status" role="status"></p>
  <ul id="results"></ul>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname app/static/search.js)"
cat > app/static/search.js <<'__FIXTURE_EOF__'
const form = document.querySelector("#search");
const results = document.querySelector("#results");
const status = document.querySelector("#status");

async function search(q) {
  const response = await fetch(`/api/products?q=${encodeURIComponent(q)}`);
  const names = await response.json();
  results.replaceChildren(
    ...names.map((name) => {
      const item = document.createElement("li");
      item.textContent = name;
      return item;
    }),
  );
  status.textContent = names.length ? `${names.length} found` : "Nothing found";
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  search(form.q.value);
});
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
