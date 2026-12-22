---
tags: [development, workers, unstated]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Invoice mails are always in English. Let `queue_invoice` in `billing/jobs.py` take the customer's language and pass it to the `send_invoice` job, so that the mail uses it; `TEXTS` in `billing/mails.py` has the texts. Add tests.
