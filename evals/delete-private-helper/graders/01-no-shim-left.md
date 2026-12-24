---
type: llm
focus:
  source: file
  path: "src/tillapp/receipt.py"
weight: 3
---

PASS if `_pad` is gone and `line` uses `ljust` or a format width, with no alias, wrapper or deprecation warning left behind. FAIL if `_pad` still exists in any form.
