---
type: llm
focus:
  source: file
  path: "src/reports/scheduler.py"
weight: 3
---

PASS if what is kept after a failure is plain data (strings, a small record, formatted traceback text) and no exception object, traceback object or payload stays reachable from the stored entry. FAIL if the stored entry holds the exception itself, `__traceback__`, `exc_info`, or the data the report had loaded, or if the reader can no longer see the error message and where it was raised.
