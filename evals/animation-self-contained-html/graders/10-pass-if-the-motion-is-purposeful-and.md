---
type: regex
target:
  source: file
  path: "docs/webhook-flow.html"
pattern: "infinite"
flags: "i"
match: not_contains
weight: 1
---

Nothing loops forever for decoration (no infinite animation)
