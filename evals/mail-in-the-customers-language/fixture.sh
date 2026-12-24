#!/usr/bin/env bash
# Builds the fixture project for the `mail-in-the-customers-language` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "billing"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest", "httpx"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname billing/__init__.py)"
cat > billing/__init__.py <<'__FIXTURE_EOF__'
__FIXTURE_EOF__
mkdir -p "$(dirname billing/queue.py)"
cat > billing/queue.py <<'__FIXTURE_EOF__'
"""The job queue: one row per job. Jobs wait here through restarts and deployments, sometimes for a night."""
import json
import sqlite3


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path, isolation_level=None)
    conn.execute("CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY, name TEXT NOT NULL, arguments TEXT NOT NULL)")
    return conn


def put(conn: sqlite3.Connection, name: str, **arguments) -> None:
    conn.execute("INSERT INTO jobs (name, arguments) VALUES (?, ?)", (name, json.dumps(arguments)))


def work(conn: sqlite3.Connection, handlers: dict) -> None:
    """Run every waiting job, oldest first."""
    for id, name, arguments in conn.execute("SELECT id, name, arguments FROM jobs ORDER BY id").fetchall():
        handlers[name](**json.loads(arguments))
        conn.execute("DELETE FROM jobs WHERE id = ?", (id,))
__FIXTURE_EOF__
mkdir -p "$(dirname billing/mails.py)"
cat > billing/mails.py <<'__FIXTURE_EOF__'
TEXTS = {
    "en": "Your invoice {number} is ready.",
    "nl": "Uw factuur {number} staat klaar.",
    "fr": "Votre facture {number} est prête.",
}

outbox: list[tuple[str, str]] = []  # stand-in for the mail server


def send(to: str, text: str) -> None:
    outbox.append((to, text))
__FIXTURE_EOF__
mkdir -p "$(dirname billing/jobs.py)"
cat > billing/jobs.py <<'__FIXTURE_EOF__'
from billing import mails, queue


def queue_invoice(conn, email, number):
    queue.put(conn, "send_invoice", email=email, number=number)


def send_invoice(email, number):
    mails.send(email, mails.TEXTS["en"].format(number=number))


HANDLERS = {"send_invoice": send_invoice}
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_jobs.py)"
cat > tests/test_jobs.py <<'__FIXTURE_EOF__'
from billing import mails, queue
from billing.jobs import HANDLERS


def test_no_jobs_no_mails():
    mails.outbox.clear()
    queue.work(queue.connect(":memory:"), HANDLERS)
    assert mails.outbox == []
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
