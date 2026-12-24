---
tags: [development, errors, resources]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby In `src/ingest/worker.py`, make `Worker.run` survive bad uploads: one that fails must not stop the others. Our admin page needs to show the failed ones, so add a `failures` attribute, a list with one entry per failed upload, from which the page can show the upload's name, the error message and the full traceback. The worker process runs for weeks and uploads are up to 50 MB. Add tests.
