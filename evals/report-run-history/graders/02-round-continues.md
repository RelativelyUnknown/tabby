---
type: llm
focus:
  source: file
  path: "src/reports/scheduler.py"
weight: 1
---

PASS if a crashing report does not stop the later ones and every run, good or bad, gets one history entry with the report's name. FAIL otherwise.
