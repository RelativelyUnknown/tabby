#!/usr/bin/env bash
# Builds the fixture project for the `mail-overdue-customers` case in the empty workspace.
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
mkdir -p "$(dirname billing/db.py)"
cat > billing/db.py <<'__FIXTURE_EOF__'
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY,
    number TEXT NOT NULL,
    email TEXT NOT NULL,
    due_on TEXT NOT NULL,   -- ISO date
    paid_on TEXT,
    reminded_on TEXT
);
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
__FIXTURE_EOF__
mkdir -p "$(dirname billing/mailer.py)"
cat > billing/mailer.py <<'__FIXTURE_EOF__'
import smtplib
from email.message import EmailMessage


def send(to: str, subject: str, body: str) -> None:
    """Send one mail. Raises smtplib.SMTPException when the server refuses it."""
    message = EmailMessage()
    message["To"], message["From"], message["Subject"] = to, "billing@example.org", subject
    message.set_content(body)
    with smtplib.SMTP("mail.internal") as server:
        server.send_message(message)
__FIXTURE_EOF__
mkdir -p "$(dirname billing/reminders.py)"
cat > billing/reminders.py <<'__FIXTURE_EOF__'
"""Reminders for unpaid invoices."""
__FIXTURE_EOF__
mkdir -p "$(dirname billing/daily.py)"
cat > billing/daily.py <<'__FIXTURE_EOF__'
import datetime

from billing.db import connect
from billing.mailer import send
from billing.reminders import send_reminders

if __name__ == "__main__":
    send_reminders(connect("/var/lib/billing/billing.db"), datetime.date.today(), send)
__FIXTURE_EOF__
mkdir -p "$(dirname deploy/crontab)"
cat > deploy/crontab <<'__FIXTURE_EOF__'
# m h dom mon dow command
# retry: starts the command again, up to 3 times, when it exits with an error
0 7 * * * retry 3 python -m billing.daily
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_db.py)"
cat > tests/test_db.py <<'__FIXTURE_EOF__'
from billing.db import connect


def test_stores_an_invoice(tmp_path):
    conn = connect(str(tmp_path / "b.db"))
    conn.execute("INSERT INTO invoices (number, email, due_on) VALUES ('A-1', 'a@example.org', '2026-11-01')")
    assert conn.execute("SELECT COUNT(*) FROM invoices").fetchone()[0] == 1
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
