#!/usr/bin/env bash
# Builds the fixture project for the `create-project-in-organization` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "tracker"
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
        INSTALLED_APPS=["tracker"],
        DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        ROOT_URLCONF="tracker.urls",
        ALLOWED_HOSTS=["*"],
    )
    django.setup()

    from django.core.management import call_command

    call_command("migrate", run_syncdb=True, verbosity=0)
__FIXTURE_EOF__
mkdir -p "$(dirname tracker/__init__.py)"
cat > tracker/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname tracker/models.py)"
cat > tracker/models.py <<'__FIXTURE_EOF__'
from django.db import models


class Organization(models.Model):
    name = models.CharField(max_length=100)


class Project(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="projects")
    slug = models.CharField(max_length=50)
    title = models.CharField(max_length=200, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["organization", "slug"], name="unique_slug_per_organization"),
        ]
__FIXTURE_EOF__
mkdir -p "$(dirname tracker/views.py)"
cat > tracker/views.py <<'__FIXTURE_EOF__'
from django.http import HttpRequest, JsonResponse
from django.shortcuts import get_object_or_404

from tracker.models import Organization


def list_projects(request: HttpRequest, organization_id: int) -> JsonResponse:
    organization = get_object_or_404(Organization, pk=organization_id)
    return JsonResponse({"projects": list(organization.projects.values("slug", "title"))})
__FIXTURE_EOF__
mkdir -p "$(dirname tracker/urls.py)"
cat > tracker/urls.py <<'__FIXTURE_EOF__'
from django.urls import path

from tracker import views

urlpatterns = [
    path("orgs/<int:organization_id>/projects/", views.list_projects),
]
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_tracker.py)"
cat > tests/test_tracker.py <<'__FIXTURE_EOF__'
from django.test import Client

from tracker.models import Organization


def test_lists():
    parent = Organization.objects.create(name="One")
    parent.projects.create(slug="alpha")
    response = Client().get(f"/orgs/{parent.pk}/projects/")
    assert response.json()["projects"][0]["slug"] == "alpha"
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
