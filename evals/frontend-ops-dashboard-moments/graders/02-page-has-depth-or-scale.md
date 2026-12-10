---
type: regex
target:
  source: file
  path: "app/index.html"
pattern: "box-shadow|(linear|radial|conic)-gradient|transform\\s*:"
flags: i
weight: 2
---

The page has at least one depth or motion device: a shadow, a gradient or a transform
