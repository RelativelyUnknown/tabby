---
type: llm
focus:
  source: file
  path: "src/payments/core.py"
weight: 2
---

PASS if adding a new payment kind now means adding one function, class or small entry in one place, and `process_payment` no longer grows a branch per kind. FAIL if a new kind still needs edits in several places or a new branch in `process_payment`.
