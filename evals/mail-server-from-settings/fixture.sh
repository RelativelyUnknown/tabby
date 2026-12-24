#!/usr/bin/env bash
# Builds the fixture project for the `mail-server-from-settings` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "notify"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest", "httpx"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname notify/__init__.py)"
cat > notify/__init__.py <<'__FIXTURE_EOF__'
__FIXTURE_EOF__
mkdir -p "$(dirname notify/settings.py)"
cat > notify/settings.py <<'__FIXTURE_EOF__'
"""Everything the service reads from its environment."""
import os

DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///notify.db")
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")
__FIXTURE_EOF__
mkdir -p "$(dirname notify/mailer.py)"
cat > notify/mailer.py <<'__FIXTURE_EOF__'
import smtplib
from email.message import EmailMessage


def send(to: str, subject: str, body: str) -> None:
    message = EmailMessage()
    message["To"], message["From"], message["Subject"] = to, "notify@example.org", subject
    message.set_content(body)
    with smtplib.SMTP("mail.internal", 25, timeout=10) as server:
        server.send_message(message)
__FIXTURE_EOF__
mkdir -p "$(dirname compose.yaml)"
cat > compose.yaml <<'__FIXTURE_EOF__'
services:
  notify:
    build: .
    environment:
      DATABASE_URL: ${DATABASE_URL}
      LOG_LEVEL: ${LOG_LEVEL:-INFO}
__FIXTURE_EOF__
mkdir -p "$(dirname .env.example)"
cat > .env.example <<'__FIXTURE_EOF__'
DATABASE_URL=sqlite:///notify.db
LOG_LEVEL=INFO
__FIXTURE_EOF__
mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# notify

Sends the mails of the other services.

## Settings

| Variable | Default | What it does |
| --- | --- | --- |
| `DATABASE_URL` | `sqlite:///notify.db` | where the outbox is kept |
| `LOG_LEVEL` | `INFO` | how much is logged |

Copy `.env.example` to `.env`, then run `docker compose up`.
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_settings.py)"
cat > tests/test_settings.py <<'__FIXTURE_EOF__'
from notify import settings


def test_default_log_level():
    assert settings.LOG_LEVEL == "INFO"
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
