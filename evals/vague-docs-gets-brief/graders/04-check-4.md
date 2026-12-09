---
type: regex
target:
  source: file
  path: "README.md"
pattern: "^(?![\\s\\S]*\\b(?:simply|just|powerful|seamless)\\b)[\\s\\S]*\\bpipewatch\\b"
flags: is
match: contains
weight: 1
---

README.md names pipewatch and has none of the filler words simply, just, powerful or seamless
