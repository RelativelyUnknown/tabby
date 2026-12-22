#!/usr/bin/env bash
# Builds the fixture project for the `raise-prices-in-bulk` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "catalog"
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
        INSTALLED_APPS=["catalog"],
        DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        USE_TZ=True,
        ALLOWED_HOSTS=["*"],
    )
    django.setup()

    from django.core.management import call_command

    call_command("migrate", run_syncdb=True, verbosity=0)
__FIXTURE_EOF__
mkdir -p "$(dirname catalog/__init__.py)"
cat > catalog/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname catalog/models.py)"
cat > catalog/models.py <<'__FIXTURE_EOF__'
from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price_cents = models.PositiveIntegerField()


class SearchEntry(models.Model):
    """What the shop's search page reads. One row per product."""

    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name="search_entry")
    text = models.CharField(max_length=200)
    price_cents = models.PositiveIntegerField()
__FIXTURE_EOF__
mkdir -p "$(dirname catalog/apps.py)"
cat > catalog/apps.py <<'__FIXTURE_EOF__'
from django.apps import AppConfig


class CatalogConfig(AppConfig):
    name = "catalog"

    def ready(self) -> None:
        from catalog import signals  # noqa: F401
__FIXTURE_EOF__
mkdir -p "$(dirname catalog/signals.py)"
cat > catalog/signals.py <<'__FIXTURE_EOF__'
from django.db.models.signals import post_save
from django.dispatch import receiver

from catalog.models import Product, SearchEntry


@receiver(post_save, sender=Product)
def index_product(sender, instance: Product, **kwargs) -> None:
    SearchEntry.objects.update_or_create(
        product=instance,
        defaults={"text": f"{instance.name} {instance.category}", "price_cents": instance.price_cents},
    )
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_catalog.py)"
cat > tests/test_catalog.py <<'__FIXTURE_EOF__'
from catalog.models import Product, SearchEntry


def test_saving_a_product_indexes_it():
    product = Product.objects.create(name="Mug", category="kitchen", price_cents=900)
    assert SearchEntry.objects.get(product=product).price_cents == 900
    product.delete()
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
