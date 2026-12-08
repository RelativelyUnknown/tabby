---
type: regex
target:
  source: file
  path: "README.md"
pattern: "(?is)\\A(?!.*\\b(?:simply|just|powerful|seamless)\\b).*\\bpipewatch\\b"
match: contains
weight: 1
---

README.md names pipewatch and has none of the filler words simply, just, powerful or seamless
