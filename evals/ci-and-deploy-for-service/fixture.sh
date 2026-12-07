#!/usr/bin/env bash
# Builds the fixture project for the `ci-and-deploy-for-service` case in the empty workspace.
set -euo pipefail

mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# ledger-api

FastAPI service. `make check` runs ruff, mypy and pytest. Needs DATABASE_URL.

__FIXTURE_EOF__
mkdir -p "$(dirname Makefile)"
cat > Makefile <<'__FIXTURE_EOF__'
check:
	ruff check . && mypy app && pytest

__FIXTURE_EOF__
mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "ledger"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["fastapi", "uvicorn"]

__FIXTURE_EOF__
mkdir -p "$(dirname app/__init__.py)"
cat > app/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname app/main.py)"
cat > app/main.py <<'__FIXTURE_EOF__'
from fastapi import FastAPI

app = FastAPI()


@app.get("/healthz")
def health():
    return {"ok": True}

__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
