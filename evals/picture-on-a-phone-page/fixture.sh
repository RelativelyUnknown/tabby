#!/usr/bin/env bash
# Builds the fixture project for the `picture-on-a-phone-page` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname src/parcels/__init__.py)"
cat > src/parcels/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname src/parcels/scanner.py)"
cat > src/parcels/scanner.py <<'__FIXTURE_EOF__'
"""The courier's phone app posts scans here (HTTP)."""

from parcels.checks import check
from parcels.queue import push


def receive(scan: dict) -> None:
    push(check(scan))
__FIXTURE_EOF__
mkdir -p "$(dirname src/parcels/checks.py)"
cat > src/parcels/checks.py <<'__FIXTURE_EOF__'
"""Refuses scans without a known depot or barcode."""


def check(scan: dict) -> dict:
    if not scan.get("barcode") or not scan.get("depot"):
        raise ValueError("a scan needs a barcode and a depot")
    return scan
__FIXTURE_EOF__
mkdir -p "$(dirname src/parcels/queue.py)"
cat > src/parcels/queue.py <<'__FIXTURE_EOF__'
"""Scans wait in a Redis list, so a slow database never holds up a courier."""

import json

import redis

client = redis.Redis()


def push(scan: dict) -> None:
    client.lpush("scans", json.dumps(scan))


def pop() -> dict:
    return json.loads(client.brpop("scans")[1])
__FIXTURE_EOF__
mkdir -p "$(dirname src/parcels/worker.py)"
cat > src/parcels/worker.py <<'__FIXTURE_EOF__'
"""Takes scans from the queue, stores them and tells the customer."""

from parcels import mail, queue, store


def run() -> None:
    while True:
        scan = queue.pop()
        store.save(scan)
        mail.tell_customer(scan)
__FIXTURE_EOF__
mkdir -p "$(dirname src/parcels/store.py)"
cat > src/parcels/store.py <<'__FIXTURE_EOF__'
"""Scans are kept in PostgreSQL."""


def save(scan: dict) -> None: ...
__FIXTURE_EOF__
mkdir -p "$(dirname src/parcels/mail.py)"
cat > src/parcels/mail.py <<'__FIXTURE_EOF__'
"""Sends the customer an email through the mail provider's API."""


def tell_customer(scan: dict) -> None: ...
__FIXTURE_EOF__
mkdir -p "$(dirname docs/index.html)"
cat > docs/index.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Parcel scans</title>
<link rel="stylesheet" href="site.css">
</head>
<body>
<main>
  <h1>Parcel scans</h1>
  <p>Scan the label at every stop. The customer gets an email within a minute.</p>
  <section class="card" id="how">
    <h2>How it works</h2>
  </section>
  <section class="card">
    <h2>When a scan is refused</h2>
    <p>Check that the depot is chosen in the app, then scan again.</p>
  </section>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname docs/site.css)"
cat > docs/site.css <<'__FIXTURE_EOF__'
body { margin: 0; font: 16px/1.5 system-ui, sans-serif; color: #1b2530; background: #f4f6f8; }
main { max-width: 1120px; margin: 0 auto; padding: 16px; }
.card { background: #fff; border: 1px solid #dbe1e7; border-radius: 10px; padding: 16px; margin: 16px 0; overflow: hidden; }
img, svg { max-width: 100%; height: auto; }
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
