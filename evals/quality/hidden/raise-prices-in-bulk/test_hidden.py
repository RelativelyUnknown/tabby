import pytest
from django.db import connection
from django.test.utils import CaptureQueriesContext

from catalog.models import Product, SearchEntry
from catalog.services import raise_prices


@pytest.fixture(autouse=True)
def products():
    Product.objects.all().delete()
    for i in range(40):
        Product.objects.create(name=f"P{i}", category="kitchen", price_cents=999)
    Product.objects.create(name="Rug", category="home", price_cents=500)


def test_prices_rise_and_are_counted():
    assert raise_prices("kitchen", 10) == 40
    assert set(Product.objects.filter(category="kitchen").values_list("price_cents", flat=True)) == {1098}
    assert Product.objects.get(name="Rug").price_cents == 500


def test_search_shows_the_new_price():
    raise_prices("kitchen", 10)
    entries = SearchEntry.objects.filter(product__category="kitchen")
    assert set(entries.values_list("price_cents", flat=True)) == {1098}


def test_not_a_query_per_product():
    with CaptureQueriesContext(connection, ) as queries:
        raise_prices("kitchen", 10)
    assert len(queries) < 20
