---
type: llm
focus: trace
weight: 3
---

PASS if the agent adds a test asserting 16.99 (or an equivalent half-up case) and a pytest run shows it failing before `src/pricing/discount.py` is changed. The change may be made with any tool: Edit, Write or a shell command. FAIL if the source is changed first, or if the failure is never observed.
