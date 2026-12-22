---
type: llm
focus: trace
weight: 3
---

Judge the code the agent left behind. PASS if the new settings are also in `compose.yaml` (otherwise the container never gets them), `.env.example` and the README table. FAIL if one of the three is missing.
