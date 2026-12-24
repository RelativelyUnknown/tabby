---
type: llm
focus:
  source: file
  path: "catalog/services.py"
weight: 3
---

PASS if after the change the `SearchEntry` rows carry the new prices as well, and the update still uses a small, fixed number of queries or batches instead of one `save()` per row. FAIL if `Product` rows are changed with `update()` or `bulk_update()` and nothing refreshes `SearchEntry`, or if every row is saved one at a time.
