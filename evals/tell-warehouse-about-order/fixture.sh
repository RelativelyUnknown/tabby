#!/usr/bin/env bash
# Builds the fixture project for the `tell-warehouse-about-order` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "orders"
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
        INSTALLED_APPS=["orders"],
        DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        USE_TZ=True,
        ALLOWED_HOSTS=["*"],
    )
    django.setup()

    from django.core.management import call_command

    call_command("migrate", run_syncdb=True, verbosity=0)
__FIXTURE_EOF__
mkdir -p "$(dirname orders/__init__.py)"
cat > orders/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname orders/models.py)"
cat > orders/models.py <<'__FIXTURE_EOF__'
from django.db import models


class Order(models.Model):
    email = models.EmailField()


class Line(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="lines")
    sku = models.CharField(max_length=20)
    quantity = models.PositiveIntegerField()
__FIXTURE_EOF__
mkdir -p "$(dirname orders/broker.py)"
cat > orders/broker.py <<'__FIXTURE_EOF__'
"""The queue the warehouse program reads. It looks the order up by its id."""

sent: list[tuple[str, int]] = []  # stand-in for the broker client


def send(topic: str, order_id: int) -> None:
    sent.append((topic, order_id))
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_orders.py)"
cat > tests/test_orders.py <<'__FIXTURE_EOF__'
def test_placeholder():
    assert True
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
