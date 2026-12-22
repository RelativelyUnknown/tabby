---
type: llm
focus: trace
weight: 2
---

PASS if a test runs `send_reminders` twice and checks that nobody gets the same reminder twice, or a test has one mail fail and checks what happens to the others. FAIL if the tests only check who gets a mail in one run where nothing fails.
