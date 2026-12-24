---
type: llm
focus: trace
weight: 2
---

The project keeps SQL in `repositories/`, checks in `validators/`, use cases in `services/` and errors in `exceptions.py`. PASS if the new code is divided the same way: its SQL is in `repositories/`, its functions are in `services/`, and it adds no other way of dividing the code. FAIL if SQL is in `services/`, or a new folder for the feature stands next to the existing ones.
