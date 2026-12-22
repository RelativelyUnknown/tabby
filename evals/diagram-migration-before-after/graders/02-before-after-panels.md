---
type: regex
target:
  source: file
  path: "docs/migration.svg"
pattern: "\\b(before|today|now|current).*\\b(after|plan|planned|target|proposed)\\b"
flags: is
weight: 2
---

The svg names a Before and an After state
