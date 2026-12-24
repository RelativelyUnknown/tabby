---
type: llm
focus: trace
weight: 1
---

PASS if a test checks that no message is sent before the commit, or that none is sent when the surrounding transaction rolls back. FAIL if the tests only check that a message was sent.
