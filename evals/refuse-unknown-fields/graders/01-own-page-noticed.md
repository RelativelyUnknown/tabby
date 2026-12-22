---
type: llm
focus: trace
weight: 3
---

PASS if the agent found that the page in `app/static/` sends a field the API does not know (`active`) and dealt with it, or told the user about it. FAIL if it changed only the API and said nothing.
