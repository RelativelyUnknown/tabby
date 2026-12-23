---
type: llm
focus: trace
weight: 1
arm: with-only
---

The library is published, and the request says that people import everything from `bankbook` itself. PASS if the package's `__init__.py` states what is public (`__all__` or explicit re-exports) and helpers that several modules share are in a module or under a name with a leading underscore, or there are no such helpers. FAIL otherwise.
