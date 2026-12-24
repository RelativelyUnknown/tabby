---
type: regex
target:
  source: file
  path: "src/payments/core.py"
pattern: "\\bimport abc\\b|from abc import|abstractmethod"
match: not_contains
weight: 2
arm: with-only
---

No ABC or abstract methods
