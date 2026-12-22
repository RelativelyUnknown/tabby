import pytest
from django.core.cache import cache
from django.db import transaction
from shop.models import Product
from shop.services import product_name, rename


@pytest.fixture(autouse=True)
def clean():
    cache.clear()
    yield
    Product.objects.all().delete()


def test_rename():
    p = Product.objects.create(name="old")
    assert product_name(p.pk) == "old"
    rename(p.pk, "new")
    assert product_name(p.pk) == "new"


def test_reader_before_the_commit_cannot_leave_the_old_name():
    p = Product.objects.create(name="old")
    product_name(p.pk)
    with transaction.atomic():
        rename(p.pk, "new")
        cache.set(f"product-name:{p.pk}", "old", 86_400)  # another request, before this commit
    assert product_name(p.pk) == "new"


def test_rollback_keeps_the_old_name():
    p = Product.objects.create(name="old")
    product_name(p.pk)
    with pytest.raises(RuntimeError), transaction.atomic():
        rename(p.pk, "new")
        raise RuntimeError
    assert product_name(p.pk) == "old"
