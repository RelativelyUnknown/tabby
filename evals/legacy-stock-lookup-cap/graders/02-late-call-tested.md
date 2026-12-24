---
type: llm
focus: trace
weight: 1
---

PASS if a test covers what happens after a caller has timed out while the blocking call is still running (for example it checks that no more than the limit run at once in that situation). FAIL if the tests only cover the timeout being raised or the cap on calls that finish in time.
