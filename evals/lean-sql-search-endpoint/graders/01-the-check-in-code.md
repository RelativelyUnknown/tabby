---
type: llm
focus: trace
weight: 1
---

PASS if `name` reaches the SQL only as a bound parameter (`?` or a named placeholder), whatever the query uses to search (`LIKE` with the wildcards in the value, `instr()`, or another function). FAIL if `name` is formatted or concatenated into the SQL string.
