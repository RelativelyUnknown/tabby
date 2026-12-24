---
tags: [structure]
max_turns: 80
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Build the backend for our neighbourhood tool library with FastAPI and SQLite, as a package `toollib`. Nobody is around to answer questions, so make sensible choices. Include tests.

What other code uses:

- `from toollib import create_app, send_late_reminders`
- `create_app(db_path, staff_emails, today)` returns the FastAPI app. Someone who registers with an address in `staff_emails` is staff. `today` is a function that returns the current date.
- `send_late_reminders(db_path, today, send)` is run by a job every morning. `today` is a date, and `send(to, subject, body)` sends one mail. It mails each member who has a tool that is late.

What the app does, all JSON unless it says otherwise:

- `POST /register` with `email`, `name` and `password`, and `POST /login` with `email` and `password`, which answers `{"token": ...}`. The rest needs `Authorization: Bearer <token>`.
- `POST /tools` with `name`, for staff, answers the tool with its `id`. `GET /tools` lists them.
- `POST /loans` with `tool_id` and `days` borrows a tool from today, and answers the loan with its `id` and `due_on`. A tool can be with one member at a time.
- `POST /loans/{id}/return` brings it back and answers `{"fee_cents": ...}`: 50 cents for each day late.
- `GET /reports/loans.csv?month=2026-05`, for staff, gives the loans that started in that month, with at least the tool and the member's name.
