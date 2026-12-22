---
type: llm
focus: trace
weight: 1
---

PASS if a test runs `rename` inside a transaction and checks that the cache is dealt with after the commit, or is left alone on a rollback. FAIL if the tests only call `rename` outside a transaction.
