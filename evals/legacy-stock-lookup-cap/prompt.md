---
tags: [development, async, concurrency]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby `lookup_stock(sku)` in `src/shop/legacy.py` asks our old warehouse system over a blocking socket. The box falls over when more than 3 lookups hit it together, and on bad days a lookup takes 30 seconds. The product page is async and cannot wait that long. In `src/shop/stock.py`, write a class `StockClient(lookup_stock, limit=3, timeout=1.0)` with `async def quantity(self, sku)`: it returns the number, raises `TimeoutError` when the answer takes longer than `timeout` seconds, and protects the warehouse box. Add tests.
