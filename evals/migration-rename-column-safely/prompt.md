---
tags: [migration, workflow]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby We deploy this service with rolling restarts, so old and new code run side by side for a few minutes. Rename the column `users.fullname` to `display_name`. Write the migration as `migrations/versions/0002_rename_fullname.py` and make the model change.
