---
type: llm
focus:
  source: file
  path: "orders/services.py"
weight: 3
---

PASS if the message is sent in `transaction.on_commit`, or from an outbox row written in the same transaction. FAIL if `send` is called directly in the function body, even after the function's own `atomic` block: a caller's transaction may still be open.
