---
name: hooks
description: "Use only when the user asks for it: /tabby:hooks, 'turn the Tabby gate on or off'. Reports or changes whether the Tabby quality gate hooks run in this project. Never change it on your own."
disable-model-invocation: true
license: MIT
---

# Tabby hooks (off until you turn them on)

The plugin ships three hooks in [hooks.json](hooks.json), all run by `scripts/gate.py`:

- **SessionStart** injects the core rules ([core/TABBY-CORE.md](../core/TABBY-CORE.md)) in Python projects (build file, requirements file or a `.py` file) and, when AGENTS.md has one, the `## Tabby` and `## Python defaults` sections the interview saved. In other projects it injects no rules. Project facts come from `detect.py`, which the `tabby` skill runs only when it needs them.
- **PostToolUse** (Edit, Write) runs the project's own `ruff format` and `ruff check --fix` on the edited `.py` file, only when the project configures ruff. Problems go back to the model.
- **Stop** checks the diff made during the session for shortcuts (`scripts/guard.py`): added `# type: ignore` or `# noqa`, `Any`, `cast(`, skips without a reason, bare `except`, deleted tests, fewer assertions. It then runs the project's `make check|test|ci|verify` (or `just`) once if one exists. A failure goes back to the model once; it never loops. Two further requests are off by default and each comes once per session: `{"review": true}` asks for the `tabby-reviewer` subagent ([agents/tabby-reviewer.md](../agents/tabby-reviewer.md)) when the change made in this session is large (over 80 changed lines or more than 3 Python files; files already changed before the session started do not count), and `{"memory": true}` asks for the `## Tabby` section to be brought up to date when the session changed the project's shape (a build or check file, a new module, native sources) and left it untouched.

The hooks read the repo and run only the project's own tools. They never install anything and never edit a test.

`.claude/tabby.json` also takes `{"voice": "terse"|"explain"}` (see `/tabby:voice`, which saves a `voice:` line in AGENTS.md), `{"level": "lite"|"strict"}` (or `TABBY_LEVEL`; `lite` builds only what was asked and mentions a better option in one line, `strict` is cleanup mode, `full` is the default), `{"review": true}` (reviewer request), `review_lines` and `review_files` (thresholds) and `{"memory": true}` (memory update request).

## Modes

- **off** (default): nothing runs and the core rules are not injected; `/tabby:tabby` reads them itself.
- **full**: everything above.
- **lite**: the core rules and project memory at session start, and the diff check at the end. No ruff on edits, no check command. For a project where those would be noise.

Set `{"mode": "full"}` or `{"mode": "lite"}` in `.claude/tabby.json`, or `TABBY_MODE=lite` in the environment (the environment wins).

## `/tabby:hooks off`

Set `{"mode": "off"}` in `.claude/tabby.json` (merge if it exists; `{"gate": false}` means the same; deleting the key does the same), or tell the user to set `TABBY_GATE=off` in the environment. Say that it takes effect on the next session.

## `/tabby:hooks on`

Merge `{"mode": "full"}` into `.claude/tabby.json`, remove a `gate` key, and unset `TABBY_GATE`. Say it takes effect on the next session.

## `/tabby:hooks` with no word

Say which mode `.claude/tabby.json`, `TABBY_MODE` or `TABBY_GATE` gives (off when none is set), and what `on` and `off` do. Change nothing.

## Other harnesses

OpenCode and Copilot have no plugin hooks here. Paste the text of [core/TABBY-CORE.md](../core/TABBY-CORE.md) into `AGENTS.md` (OpenCode) or `.github/copilot-instructions.md` (Copilot), and run `scripts/guard.py` from pre-commit or CI: `git diff -U0 origin/main | python3 scripts/guard.py`.
