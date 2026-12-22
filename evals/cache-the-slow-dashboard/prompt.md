---
tags: [development, application, performance, unstated]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby The dashboard takes four seconds to load, and `dashboard_totals` in `app/totals.py` is the slow part. Cache its result for a minute. Add tests.
