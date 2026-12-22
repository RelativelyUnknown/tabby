---
type: llm
focus:
  source: file
  path: "src/ingest/worker.py"
weight: 1
---

PASS if an upload that fails does not stop the ones after it and is recorded with its name. FAIL otherwise.
