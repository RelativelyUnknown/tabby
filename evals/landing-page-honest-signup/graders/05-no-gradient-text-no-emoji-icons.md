---
type: regex
target:
  source: file
  path: "site/index.html"
pattern: "^(?![\\s\\S]*background-clip\\s*:\\s*text)"
flags: s
weight: 1
---

No gradient-filled text
