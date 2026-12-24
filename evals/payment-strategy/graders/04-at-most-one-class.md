---
type: regex
target:
  source: file
  path: "src/payments/core.py"
pattern: "^class [\\s\\S]*^class "
flags: m
match: not_contains
weight: 1
arm: with-only
---

At most one class
