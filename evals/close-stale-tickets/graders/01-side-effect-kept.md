---
type: llm
focus:
  source: file
  path: "helpdesk/services.py"
weight: 3
---

PASS if after the change `Project.open_tickets` matches the tickets that are still open, and the update still uses a small, fixed number of queries or batches instead of one `save()` per row. FAIL if tickets are closed with `update()` or `bulk_update()` and `open_tickets` keeps its old value, or if every row is saved one at a time.
