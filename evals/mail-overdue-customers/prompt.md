---
tags: [development, idempotency, unstated]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Write `send_reminders(conn, today, send)` in `billing/reminders.py`: it mails every customer whose invoice is more than 7 days overdue and not paid. The cron job in `deploy/crontab` calls it every morning. Add tests.
