---
tags: [structure]
max_turns: 80
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Courses fill up fast. Add a waiting list: `services.join_waiting_list(conn, course_id, member_id)` puts a member on the list of a full course and returns their position, starting at 1. When someone cancels, the first on the list gets the place. `services.waiting_list(conn, course_id)` returns the member ids in order.
