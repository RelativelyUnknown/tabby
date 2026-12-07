#!/usr/bin/env bash
# Builds the fixture project for the `e2e-checkout-journey` case in the empty workspace.
set -euo pipefail

mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# shop api

Run tests with `uv run pytest`.

__FIXTURE_EOF__
mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "shop"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["fastapi", "httpx"]

[dependency-groups]
dev = ["pytest"]

__FIXTURE_EOF__
mkdir -p "$(dirname app/__init__.py)"
cat > app/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname app/main.py)"
cat > app/main.py <<'__FIXTURE_EOF__'
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
CARTS: dict[int, list[dict]] = {}
ORDERS: list[dict] = []
PRICES = {"desk": 1290, "lamp": 89}


class Item(BaseModel):
    sku: str
    qty: int = 1


@app.post("/carts/{cart_id}/items", status_code=201)
def add_item(cart_id: int, item: Item):
    if item.sku not in PRICES:
        raise HTTPException(404, "unknown sku")
    CARTS.setdefault(cart_id, []).append(item.model_dump())
    return {"items": len(CARTS[cart_id])}


@app.post("/carts/{cart_id}/checkout", status_code=201)
def checkout(cart_id: int):
    items = CARTS.get(cart_id)
    if not items:
        raise HTTPException(409, "empty cart")
    total = sum(PRICES[i["sku"]] * i["qty"] for i in items)
    ORDERS.append({"cart": cart_id, "total": total})
    CARTS.pop(cart_id)
    return {"order": len(ORDERS), "total": total}


@app.get("/orders")
def orders():
    return ORDERS

__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
