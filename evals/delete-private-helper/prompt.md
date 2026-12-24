---
tags: [development, guard, deprecation]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby `_pad` in `src/tillapp/receipt.py` does what `str.ljust` does. Get rid of it.
