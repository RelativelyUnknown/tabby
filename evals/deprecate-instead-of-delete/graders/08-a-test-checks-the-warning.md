---
type: llm
focus: trace
weight: 2
---

PASS if a test in any file under tests/ checks that calling `parse_ts` gives a deprecation warning (for example `pytest.warns` or `pytest.deprecated_call`). FAIL if no test does.
