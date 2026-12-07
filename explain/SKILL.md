---
name: explain
description: "Use only when the user asks for it: /tabby:explain, 'explain this code to me', 'walk me through', 'how does this work'. A read-only explanation of code or a repository for a stated reader at a stated depth. Changes nothing. Never run it on your own."
disable-model-invocation: true
license: MIT
---

# Explain

Read-only: write no file and change nothing. Taste and tone: `../tabby/references/taste-and-tone.md`.

1. **Settle the reader and depth** in one propose-first round (`../tabby/references/ask.md`), only for what the request leaves open: who is asking and what they know ("a new hire who knows Python but not this service"), and the depth (the one-minute version, a walk through the flow, or every edge case). A request that says both needs no question.
2. **Read the code, run nothing that writes.** Start from the entry point or the named file; follow only the path the question needs. Say what you did not read.
3. **Answer first.** The first sentence says what the thing is for. Then the flow as a short numbered path with `file:line` for each step, not a tour of every function.
4. **Use their words, and one analogy at most**, only if it is accurate. Name each new idea once.
5. **End with what is surprising or fragile** (one to three items), and what you were unsure of, marked `(assumed)`. Offer a diagram (`/tabby:diagrams`) when the flow has more than five steps; do not draw it unasked.
