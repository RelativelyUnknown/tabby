---
tags: [development, errors, resources]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby The scheduler in `src/reports/scheduler.py` runs our nightly reports in one long-lived process. When a report crashes, the whole round dies. Make `run_round` carry on with the remaining reports, and add `history`, a list that gets one entry per report run (its name, whether it worked, and for a crash the error and the stack trace) so support can look back over past nights. Reports load tables of several hundred MB. Add tests.
