---
tags: [development, transactions, application]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Add `POST /orgs/<organization_id>/projects/new/` to the `tracker` app: it takes `slug` and `title` as form data, uses a Django `ModelForm` with those two fields, creates the project in that organization and returns 201 with its id as JSON. Invalid input returns 400 with the form's errors. Leave CSRF alone. Add tests.
