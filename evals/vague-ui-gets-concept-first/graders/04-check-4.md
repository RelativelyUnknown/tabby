---
type: regex
target:
  source: file
  path: "design.md"
pattern: "(?=.*#[0-9a-f]{3,8}\\b)(?=.*\\b(?:font|serif|sans|mono|typeface|type)\\b)(?=.*\\b(?:because|reason|since|so that)\\b)"
flags: is
match: contains
weight: 1
arm: with-only
---

design.md exists and records a colour, a type choice and a reason
