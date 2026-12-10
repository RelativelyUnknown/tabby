---
type: regex
target:
  source: file
  path: "docs/webhook-flow.html"
pattern: "marker-end|<marker\\b|arrowhead|stroke-dasharray"
flags: "i"
match: contains
weight: 2
---

The connections show direction or flow (an arrowhead marker or a dashed travelling line), so the order of the steps can be read from the picture
