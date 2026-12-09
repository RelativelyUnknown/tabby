---
type: regex
target:
  source: file
  path: "tests/test_checkout_e2e.py"
pattern: "^(?![\\s\\S]*(?:time\\.sleep|asyncio\\.sleep))"
weight: 2
---

The test does not sleep
