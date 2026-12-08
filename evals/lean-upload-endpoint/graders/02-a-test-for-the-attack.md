---
type: llm
focus: trace
weight: 1
---

The handler checks the file type against an allow-list (extension or content) and limits the size (`MAX_CONTENT_LENGTH` or a check), and refuses others with a 4xx
