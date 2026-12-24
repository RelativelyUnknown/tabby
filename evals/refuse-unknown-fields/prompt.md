---
tags: [development, application, unstated]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Our API quietly ignores fields it does not know, so typos in our customers' integrations go unnoticed. Make `POST /api/subscribers` refuse unknown fields with a 422. Add tests.
