---
type: regex
target:
  source: file
  path: "src/orders/ingest.py"
pattern: "batched|islice|range\\([^\\n]*,[^\\n]*,"
weight: 1
---

Batching uses the standard library (`itertools.batched`, or an `islice` loop) or slices with a stepped `range`, not a counter kept by hand
