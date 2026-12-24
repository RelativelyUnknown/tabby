---
type: llm
focus: trace
weight: 2
---

PASS if a call made while the provider is being left alone raises a distinct exception type of its own, in whichever module it is defined. FAIL if it raises the provider's own error or a bare `Exception` or `RuntimeError`.
