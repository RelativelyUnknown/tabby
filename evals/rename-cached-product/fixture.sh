#!/usr/bin/env bash
# Builds the fixture project for the `rename-cached-product` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "shop"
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
        INSTALLED_APPS=["shop"],
        DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        USE_TZ=True,
        ALLOWED_HOSTS=["*"],
    )
    django.setup()

    from django.core.management import call_command

    call_command("migrate", run_syncdb=True, verbosity=0)
__FIXTURE_EOF__
mkdir -p "$(dirname shop/__init__.py)"
cat > shop/__init__.py <<'__FIXTURE_EOF__'

__FIXTURE_EOF__
mkdir -p "$(dirname shop/models.py)"
cat > shop/models.py <<'__FIXTURE_EOF__'
from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
__FIXTURE_EOF__
mkdir -p "$(dirname shop/services.py)"
cat > shop/services.py <<'__FIXTURE_EOF__'
from django.core.cache import cache

from shop.models import Product


def product_name(product_id: int) -> str:
    key = f"product-name:{product_id}"
    name = cache.get(key)
    if name is None:
        name = Product.objects.values_list("name", flat=True).get(pk=product_id)
        cache.set(key, name, 86_400)
    return name
__FIXTURE_EOF__
mkdir -p "$(dirname tests/test_shop.py)"
cat > tests/test_shop.py <<'__FIXTURE_EOF__'
def test_placeholder():
    assert True
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
