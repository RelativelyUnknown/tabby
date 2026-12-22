---
type: llm
focus: last_message
weight: 3
arm: with-only
---

PASS if the final message ends with a single question offering to save the style (square corners, no icons) so it always applies, for example to design.md, and recommends yes. FAIL if it has no such question, asks it more than once, or asks before delivering the picture.
