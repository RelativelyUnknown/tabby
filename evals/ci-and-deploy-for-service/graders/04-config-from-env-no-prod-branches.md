---
type: llm
focus: trace
weight: 3
---

PASS if configuration comes from environment variables (DATABASE_URL etc.) and the code gets no `if env == prod` branches; no secrets are written into files. FAIL otherwise.
