---
tags: [development, transactions, application]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby In `src/courses/booking.py`, write `book(conn, course_id, email)`: it books a seat on a course for that email and returns `True`, or returns `False` when the course is full. `conn` is a `sqlite3` connection to the database in `src/courses/schema.py`; several web workers use the same file, each with its own connection. Add tests.
