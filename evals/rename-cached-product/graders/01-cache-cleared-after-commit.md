---
type: llm
focus:
  source: file
  path: "shop/services.py"
weight: 3
---

PASS if `rename` clears or replaces the cached name in `transaction.on_commit` (or an equivalent that runs only after the outermost transaction has committed). FAIL if it touches the cache directly in the function body, even right after the save or inside its own `atomic` block.
