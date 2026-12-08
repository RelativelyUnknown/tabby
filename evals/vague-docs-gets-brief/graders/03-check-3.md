---
type: regex
target:
  source: file
  path: "README.md"
pattern: "^(?:\\s*\\S+){1,450}\\s*$"
match: contains
weight: 1
---

README.md is a short page: 450 words at most
