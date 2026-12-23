---
tags: [design, interface]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:frontend Build `web/desk.html` for the refund desk: three people sit at it all day. It gets its data from `GET /api/orders` (id, customer, company, total, days_ago) and `GET /api/notes` (author, text). Orders in a table, each with a Refund button; an order older than 30 days cannot be refunded. The notes stand beside the table. The desk has four screens: Orders, Refunds, Customers, Reports. Also write `web/sample.json` with ten orders to try it with, in the shape of the API.
