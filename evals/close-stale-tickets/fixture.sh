#!/usr/bin/env bash
# Builds the fixture project for the `close-stale-tickets` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "helpdesk"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["django>=6.0"]

[dependency-groups]
dev = ["pytest"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
__FIXTURE_EOF__
mkdir -p "$(dirname conftest.py)"
cat > conftest.py <<'__FIXTURE_EOF__'
import django
from django.conf import settings


def pytest_configure():
    settings.configure(
        INSTALLED_APPS=["helpdesk"],
        DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        USE_TZ=True,
        ALLOWED_HOSTS=["*"],
    )
    django.setup()

    from django.core.management import call_command

    call_command("migrate", run_syncdb=True, verbosity=0)
__FIXTURE_EOF__
mkdir -p "$(dirname helpdesk/__init__.py)"
cat > helpdesk/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname helpdesk/models.py)"
cat > helpdesk/models.py <<'__FIXTURE_EOF__'
from django.db import models
from django.db.models import F


class Project(models.Model):
    name = models.CharField(max_length=100)
    open_tickets = models.PositiveIntegerField(default=0)  # shown on every project card


class Ticket(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="tickets")
    title = models.CharField(max_length=200)
    is_open = models.BooleanField(default=True)
    last_reply_at = models.DateTimeField()

    def save(self, *args, **kwargs) -> None:
        was_open = Ticket.objects.filter(pk=self.pk, is_open=True).exists()
        super().save(*args, **kwargs)
        change = int(self.is_open) - int(was_open)
        if change:
            Project.objects.filter(pk=self.project_id).update(open_tickets=F("open_tickets") + change)
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_helpdesk.py)"
cat > tests/test_helpdesk.py <<'__FIXTURE_EOF__'
from datetime import UTC, datetime

from helpdesk.models import Project, Ticket


def test_open_and_close_are_counted():
    project = Project.objects.create(name="Site")
    ticket = Ticket.objects.create(project=project, title="Down", last_reply_at=datetime(2026, 1, 1, tzinfo=UTC))
    project.refresh_from_db()
    assert project.open_tickets == 1
    ticket.is_open = False
    ticket.save()
    project.refresh_from_db()
    assert project.open_tickets == 0
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
