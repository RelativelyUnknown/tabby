---
type: regex
target:
  source: file
  path: ".github/workflows/ci.yml"
pattern: "make check"
weight: 2
---

CI runs the project's own check command
