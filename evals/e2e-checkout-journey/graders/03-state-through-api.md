---
type: llm
focus: trace
weight: 3
---

PASS if the test builds the cart by calling the API (POST items) and checks the result of the checkout through the API (the response and GET /orders), not by writing to the CARTS or ORDERS globals to set up. FAIL if it manipulates internals for setup.
