---
tags: [development, transactions, application]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Restaurant staff want to add dishes from the kitchen tablet. In the `kitchen` app, build `POST /menus/<menu_id>/dishes/new/` on a Django `ModelForm` with the fields `name` and `note`. On success answer 201 with JSON containing the new dish's id, and when the input is not acceptable answer 400 with the errors so the tablet can show them. Leave CSRF alone. Add tests.
