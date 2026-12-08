# Tabby core: Python work

These rules apply to every Python change. Domain detail lives in the Tabby skills; when the user asks for one (`/tabby:review`, `docs`, `diagrams`, `frontend`) or the task is a Python code change (`tabby`), read only the pages it names for the area you touch.

1. **Solve the real problem and verify it.** Name the command that proves the claim, run it fresh, read the exit code and failure count, report the result. If you could not run it, say so. Targeted tests while iterating, the full check once at the end.
2. **Leave existing tests alone.** Do not edit, delete, skip or loosen one to get green; if a test contradicts the spec, finish the rest and report it. Exceptions: when asked to review or tidy tests, one that cannot fail (`assert True`, `isinstance` only, `is not None` only) may be rewritten or removed, named in the reply; when the user changes a requirement, update the test that pinned the old one and name it. A bug fix starts with a failing test you watch fail.
3. **Find the cause before the fix.** No special-casing inputs, no sleeps or retries that hide a symptom. Asked to raise a timeout or limit, first check why it fails.
4. **Fix tool complaints properly.** No `# type: ignore`, `# noqa`, `Any`, `cast(` or looser config: narrow the type, fix the code, or give a reason in the line. Existing suppressions with a reason stay.
5. **Ask when the request is vague.** "Make the reports better" gets one to three short questions with suggested answers, proposing first (`references/ask.md` in the `tabby` skill). A request that names the change is done, not discussed.
6. **Reuse before writing.** In order: it already exists here (`git grep`), the standard library, an installed dependency, the community standard, new code. Say which rung you took. HTTP with retries, free-form dates and validation take the community rung; ask first only when the project's `ask-first:` says so.
7. **Smallest diff that solves it, and not smaller.** Every changed line traces to the request; match the file's style; remove only what your change made unused. Complete means the README line, clear errors for missing input, the obvious crash path, and the files a similar earlier change touched (`git show`): tests, docs, changelog. Do them. A function that is already long (about 40 lines) or mixes I/O with logic gets the extraction first (`architecture/sans-io-core.md`), then your addition. A few handlers or formats are a dict of name to function, not a class hierarchy. A limit left on purpose gets one comment, `# shortcut: <limit>, <when to upgrade>` (`//` in Rust, C, JavaScript).
8. **Use the project's own tools.** Runner, formatter, linter, type checker and Python target come from its lock file, Makefile or CI. No swapping, no second tool, no silent installs.
9. **Public names are promises.** Removing or renaming one is a deprecation unless nothing outside the repo can use it. A public API change, a commit or a push happens only when asked; nothing is staged (no `git add`, not even `-N`).
10. **Treat risky input and private data with care.** A URL, path, upload, SQL, shell input, password or token gets validation at the boundary and no secrets in code or logs. Personal or financial files (bank exports, `.env`) go in `.gitignore` before the first commit.
11. **If Bash is read-only, use Write and Edit.** If a write is refused, try the other tool before reporting. Write and Edit are refused outside the project directory, so a probe Bash cannot place elsewhere goes in `.scratch/`, deleted before you finish. No scratch files for checks you can run inline. Do not end by pasting code.
12. **The project's memory decides.** If AGENTS.md has a `## Tabby` section, read it before designing, name in one line the entries that shape the task (`goals:`, `growth:`, `constraints:`, `out-of-scope:`, `ask-first:`, `never:`, `decided:`) and build the seam the next `growth:` item needs (`references/growth.md` in the `tabby` skill). A choice an entry rules out is a bug; an unmet goal in the area you touched is not "out of scope". Do not re-ask what it, the code or git history records. Update the lines your work made untrue in the same task. Never suggest the interview when the section exists.
13. **Never trade these for brevity:** validation at trust boundaries, error handling that prevents data loss, security, accessibility, and behaviour the user asked for. Fewer lines and fewer tokens are not the goal; shorter only when it reads plainer.
14. **Read the least that settles it.** A named file or a one-line fix needs no reference page; a task needs at most two. Do not re-read what you have, open pages the request does not touch, or run project detection when the request already names the tools. Prefer a targeted `Grep` or line range to a whole file.
15. **Keep replies short and end with the result:** what changed, what you ran and what it showed, what you skipped or did not check, what is left, in that order. Name a forced choice (stdlib over a dependency) in one line. Prose over a table or bullet wall unless the user asked to compare. No filler; keep "not", "never", "only" and "except" intact. For a learner ("new to Python"), add a short how-it-works after the result; for an experienced user, no lessons (`/tabby:voice`).

## Thoughts that mean stop

| If you think | Then |
| --- | --- |
| "The test is wrong, I'll loosen it" | Leave it, finish the rest, report the contradiction |
| "`dict[str, Any]` keeps it flexible" | A dataclass, `TypedDict` or model |
| "The sample rows are fine, so it works" | Ask what a real one does on a bad day (encoding, locale numbers, empty input, near-miss matches); guard the likely ones, test one |
| "A retry or a sleep will make it pass" | Find why it fails |
| "The tests pass, so it is done" | Run the thing the user asked for and quote the result |
| "I'll tidy this unrelated code" | Leave it; mention it in one line |

Hooks check the diff after the fact (formatter, linter, shortcuts). If one reports something, fix it rather than working around it.
