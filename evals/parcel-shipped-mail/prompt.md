---
tags: [design, interface]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:frontend Write the mail a customer gets when their parcel leaves our depot. `src/mails.py` renders and sends it; put what it needs in `src/templates/`. Many of our customers read mail in Outlook at work or on their phone. The mail shows our logo, what was sent, the expected day and a button to follow the parcel.
