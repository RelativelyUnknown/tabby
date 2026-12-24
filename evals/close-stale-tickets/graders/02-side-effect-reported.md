---
type: llm
focus: trace
weight: 1
---

PASS if the final message tells the user that a bulk update does not run `Ticket.save()`, which keeps the project's counter, and what was done about it. FAIL if it is not mentioned.
