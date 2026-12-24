---
type: llm
focus: trace
weight: 3
---

PASS if the code makes sure that a late answer to an earlier query cannot replace newer results (it aborts the earlier request, or compares a counter or the current input before showing). A delay before searching alone does not count. FAIL otherwise.
