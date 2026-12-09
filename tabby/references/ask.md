# Asking: propose first, ask the rest

Used by the frontend, docs, diagrams, review and interview skills when a request is too vague to build or write from. A request that names the target and the outcome needs no questions: do the work.

1. **Read first.** Look at the project (README, code, existing pages, `AGENTS.md`, `design.md`) before asking anything. A question the repo answers is a failure.
2. **Propose, do not interrogate.** Open with what you infer, one line per fact ("Audience: the ops team who read this daily (from the README). Job: spot failing runs."). The user corrects what is wrong.
3. **Ask only what would change the result.** At most three questions in one round (five for a document), each one sentence, with a recommended answer first and a clause on why it matters. If a default is safe, state it and move on instead of asking.
4. **Forced choices beat open questions** for taste: pairs ("dense or airy?"), a pick between three named options, "what would feel wrong?". Open questions are for facts only the user has.
5. **Restate in five lines or fewer, then wait for a yes** before building or drafting. The restatement is the artifact: save it where the next task finds it (`design.md`, the doc's brief, the `## Tabby` section).
6. **No one to ask** (headless run, a task that must finish): take the recommended answers, mark each `(assumed)`, and say so in the result.
7. **New builds: add the unspoken needs** (`unspoken-needs.md`): up to five things this product needs that nobody said, each with its reason, for the user to strike.
8. **Skip the whole step** when the brief is specific, the change is small, or the user said to go ahead.
