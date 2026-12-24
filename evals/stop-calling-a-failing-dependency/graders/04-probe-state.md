---
type: llm
focus: trace
weight: 2
---

PASS if, after the cool-down, one call is let through to test the provider, and the result of that call decides whether calls resume. FAIL if every call resumes at once whatever the first one shows.
