---
tags: [design, interface]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:frontend Two things for `web/settings.html`. It must be possible to delete the whole workspace from this page: `DELETE /api/workspace`, after which all projects of all 40 members are gone and nobody can bring them back. And when the contact address is not an email address, say so at the field.
