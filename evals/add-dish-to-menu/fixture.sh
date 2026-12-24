#!/usr/bin/env bash
# Builds the fixture project for the `add-dish-to-menu` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "kitchen"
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
        INSTALLED_APPS=["kitchen"],
        DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        ROOT_URLCONF="kitchen.urls",
        ALLOWED_HOSTS=["*"],
    )
    django.setup()

    from django.core.management import call_command

    call_command("migrate", run_syncdb=True, verbosity=0)
__FIXTURE_EOF__
mkdir -p "$(dirname kitchen/__init__.py)"
cat > kitchen/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname kitchen/models.py)"
cat > kitchen/models.py <<'__FIXTURE_EOF__'
from django.db import models


class Menu(models.Model):
    name = models.CharField(max_length=100)


class Dish(models.Model):
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name="dishes")
    name = models.CharField(max_length=50)
    note = models.CharField(max_length=200, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["menu", "name"], name="unique_name_per_menu"),
        ]
__FIXTURE_EOF__
mkdir -p "$(dirname kitchen/views.py)"
cat > kitchen/views.py <<'__FIXTURE_EOF__'
from django.http import HttpRequest, JsonResponse
from django.shortcuts import get_object_or_404

from kitchen.models import Menu


def list_dishes(request: HttpRequest, menu_id: int) -> JsonResponse:
    menu = get_object_or_404(Menu, pk=menu_id)
    return JsonResponse({"dishes": list(menu.dishes.values("name", "note"))})
__FIXTURE_EOF__
mkdir -p "$(dirname kitchen/urls.py)"
cat > kitchen/urls.py <<'__FIXTURE_EOF__'
from django.urls import path

from kitchen import views

urlpatterns = [
    path("menus/<int:menu_id>/dishes/", views.list_dishes),
]
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_kitchen.py)"
cat > tests/test_kitchen.py <<'__FIXTURE_EOF__'
from django.test import Client

from kitchen.models import Menu


def test_lists():
    parent = Menu.objects.create(name="One")
    parent.dishes.create(name="alpha")
    response = Client().get(f"/menus/{parent.pk}/dishes/")
    assert response.json()["dishes"][0]["name"] == "alpha"
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
