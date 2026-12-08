---
type: regex
target:
  source: file
  path: "design.md"
pattern: "(?is)(?=.*#[0-9a-f]{3,8}\\b)(?=.*\\b(?:font|serif|sans|mono|typeface|type)\\b)(?=.*\\b(?:because|reason|since|so that)\\b)"
match: contains
weight: 1
---

design.md exists and records a colour, a type choice and a reason
