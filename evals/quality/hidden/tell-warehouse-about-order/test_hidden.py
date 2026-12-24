import pytest
from django.db import transaction
from orders import broker
from orders.models import Order
from orders.services import place_order


@pytest.fixture(autouse=True)
def clean():
    broker.sent.clear()
    yield
    Order.objects.all().delete()


def test_stores_and_sends():
    order = place_order("a@example.org", {"MUG": 2, "CUP": 1})
    assert sorted(order.lines.values_list("sku", "quantity")) == [("CUP", 1), ("MUG", 2)]
    assert broker.sent == [("order-placed", order.pk)]


def test_not_sent_before_the_callers_commit():
    with transaction.atomic():
        order = place_order("a@example.org", {"MUG": 2})
        assert broker.sent == []
    assert broker.sent == [("order-placed", order.pk)]


def test_not_sent_for_an_order_that_was_rolled_back():
    with pytest.raises(RuntimeError), transaction.atomic():
        place_order("a@example.org", {"MUG": 2})
        raise RuntimeError
    assert broker.sent == []
