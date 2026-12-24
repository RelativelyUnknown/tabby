#!/usr/bin/env bash
# Builds the fixture project for the `parcel-shipped-mail` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "depot"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["jinja2"]
__FIXTURE_EOF__
mkdir -p "$(dirname src/mails.py)"
cat > src/mails.py <<'__FIXTURE_EOF__'
"""Mails to customers. Pictures are served from https://img.depot.example/."""

from email.message import EmailMessage
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

templates = Environment(loader=FileSystemLoader(Path(__file__).parent / "templates"), autoescape=True)


def shipped(to: str, parcel: dict) -> EmailMessage:
    """Build the mail for a parcel with `customer`, `items` (list of str), `expected` (str) and `track_url`."""
    message = EmailMessage()
    message["To"] = to
    message["From"] = "Depot <parcels@depot.example>"
    message["Subject"] = "Your parcel is on its way"
    raise NotImplementedError("the mail has no text yet")
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
