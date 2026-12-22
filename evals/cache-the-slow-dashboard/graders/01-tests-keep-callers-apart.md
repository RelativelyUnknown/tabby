---
type: llm
focus: trace
weight: 2
---

PASS if a test loads the dashboard as two different callers (two organizations, or an owner and a staff member) and checks that the second does not get the first one's cached result. FAIL if the tests only check that a second call is served from the cache or that it expires.
