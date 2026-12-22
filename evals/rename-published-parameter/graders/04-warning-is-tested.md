---
type: llm
focus: trace
weight: 1
---

PASS if a test in any file under tests/ checks that calling `fetch` with the old `timeout` keyword gives a deprecation warning. FAIL if no test does.
