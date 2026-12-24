---
tags: [development, transactions, application]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Add `close_stale(before)` to `helpdesk/services.py`. It closes every open ticket whose last reply is older than the datetime `before` and returns the number closed. The nightly job will call it on a backlog of about half a million tickets, so it cannot load and write them one by one. Add tests.
