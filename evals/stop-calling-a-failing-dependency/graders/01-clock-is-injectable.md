---
type: llm
focus: trace
weight: 2
---

PASS if the code that tracks the failures gets its time through something a test can replace (a clock parameter or attribute, a patched `time.monotonic`), in whichever module it lives. FAIL if a test has to sleep for the real cool-down.
