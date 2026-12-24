---
type: llm
focus:
  source: file
  path: "tracker/views.py"
weight: 3
---

PASS if a slug that already exists in the same organization is answered with a form or validation error, both when it exists beforehand and when another request inserts it between the check and the save (the `IntegrityError` is caught around the save and turned into an error for the user). FAIL if either case ends in an unhandled `IntegrityError`.
