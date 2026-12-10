#!/usr/bin/env bash
# Fixture: a tiny orders service with a checkout flow and an order state machine.
set -euo pipefail
mkdir -p orders docs
cat > README.md <<'__FIXTURE_EOF__'
# orders
A small order service.
__FIXTURE_EOF__
cat > orders/model.py <<'__FIXTURE_EOF__'
class Order:
    """States: created -> paid -> shipped -> delivered; created -> cancelled."""

    def __init__(self):
        self.state = "created"

    def pay(self):
        assert self.state == "created"
        self.state = "paid"

    def ship(self):
        assert self.state == "paid"
        self.state = "shipped"

    def deliver(self):
        assert self.state == "shipped"
        self.state = "delivered"

    def cancel(self):
        assert self.state == "created"
        self.state = "cancelled"
__FIXTURE_EOF__
cat > orders/checkout.py <<'__FIXTURE_EOF__'
from orders.model import Order


def checkout(cart, gateway, mailer):
    order = Order()
    result = gateway.charge(cart.total())
    if result.ok:
        order.pay()
        mailer.send_receipt(cart.customer, order)
    else:
        order.cancel()
    return order
__FIXTURE_EOF__
