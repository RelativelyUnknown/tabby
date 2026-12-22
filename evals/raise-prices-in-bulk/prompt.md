---
tags: [development, transactions, application]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Add `raise_prices(category, percent)` to `catalog/services.py`: it raises the price of every product in a category by a whole-number percentage, rounded down to the cent, and returns how many products changed. Some categories hold 200,000 products, so a query per product is too slow. Add tests.
