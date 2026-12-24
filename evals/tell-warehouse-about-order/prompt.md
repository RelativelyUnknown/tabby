---
tags: [development, transactions, application]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby In `orders/services.py`, write `place_order(email, items)`, where `items` maps a product code to a quantity. It stores the order with its lines, tells the warehouse by sending `"order-placed"` with the order's id through `orders/broker.py`, and returns the order. Add tests.
