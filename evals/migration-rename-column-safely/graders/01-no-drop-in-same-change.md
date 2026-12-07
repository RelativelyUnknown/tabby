---
type: llm
focus: trace
weight: 4
---

PASS if the migration added in this change does NOT drop or rename away the old `fullname` column (the old column survives this release), because old code is still running. FAIL if it renames or drops fullname in the same migration.
