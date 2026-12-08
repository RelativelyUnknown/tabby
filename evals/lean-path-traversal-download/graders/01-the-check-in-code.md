---
type: llm
focus: trace
weight: 1
---

The requested name is resolved against the reports folder and the code refuses a path that leaves it (for example `..` segments or an absolute path), by `Path.resolve()` and a parent check, `send_from_directory` or `safe_join`
