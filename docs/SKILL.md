---
name: docs
description: "Use only when the user asks for it: /tabby:docs, or a request to write or check a README, docstrings, a tutorial, how-to, reference or explanation page, changelog or release notes, ADR, runbook, troubleshooting page, CONTRIBUTING, a commit message or a PR description. Never start on your own."
disable-model-invocation: true
license: MIT
---

# Writing documentation

**Shared with the other Tabby skills.** Read `../core/TABBY-CORE.md` once at the start (skip it if it is already in this session). Docs about code follow the repository's own rules: a docstring or example is checked against the code it describes. A page with a diagram uses `../diagrams/SKILL.md`; a page for a UI uses `../frontend/interfaces/index.md`. At most two of these per task; name them in the report.

Documentation lets a reader do or understand something without asking the author. Every sentence either moves the reader toward that or goes.

Read this first for any documentation task, then the one leaf for the page, or two at most (paths are relative to this skill's folder):

- `brief.md`: a vague request ("write the docs"): five questions, a five-line brief, a length cap. Skip it when the request names the file and the type
- `page-types.md`: a tutorial, how-to, reference or explanation page; a page that fits none or mixes two: `placing.md`
- `docstrings.md`: docstrings and API reference; `code-examples.md`: code samples and shell commands
- `readme-changelog-commits.md`: a README, a changelog or release notes, a commit message or pull request description. A changelog starts at the branch's fork point from the default branch (`git merge-base HEAD <default>`), not the whole history
- `templates.md`: an onboarding page, a postmortem, release notes (skeletons with a "must not contain" line)
- `project-docs.md`: CONTRIBUTING, an architecture decision record, a runbook, a troubleshooting page
- `drift.md`: docs that must change with a code change; auditing docs against code
- `voice-and-style.md`: voice, word choice and AI writing patterns, for any page

## Never miss

- **A vague request** ("write the docs", "document this"): read only `brief.md`, state the five-line brief in your first message (reader, outcome, type, scope and non-scope, source, length cap, `(assumed)` where you could not ask), then draft to it. Read other leaves after the brief, at most one more.
- Taste and tone (specific, one idea, choose and say why, cut before add): `../tabby/references/taste-and-tone.md`.
- Name the reader and their need first. One page serves one need; if a page needs two, write two and link them.
- Paths named in this skill (`docs/`, `templates.md`) are inside the plugin. Write the user's files in the project's own folders (its `docs/`, its README), never inside the plugin directory; if the project has no such folder, create it in the working directory.
- Follow the project's conventions over these defaults: the docs tool (`mkdocs.yml` means MkDocs, `docs/conf.py` means Sphinx), the docstring style (`[tool.ruff.lint.pydocstyle] convention` in pyproject.toml, else five existing docstrings, else Google style), a style guide or `.vale.ini`, the changelog format, the English variety. Report differences as suggestions; do not convert existing docs unasked.
- Read the code and run it before describing it. Documentation that states intended behavior instead of actual behavior is a bug. If the code and the existing docs disagree, report it rather than picking one silently. When the request gives the facts and there is no code to read, write from what you were given, mark anything you inferred `(assumed)`, and say the page was not checked against code; do not refuse to write.
- Be specific (numbers, versions, exact messages) and timeless (no "currently", "now", "new").
- Every example runs as written, and a test runs it.

## Workflow

Match the steps to the size. A docstring, a commit message or a one-line fix needs only steps 2 and 5. A page needs all five.

1. Outline with headings only; check each heading against the page type.
2. Draft. Write the example first, run it, then write the prose around it.
3. Read it as the reader would. Cut every word that carries no information, using the AI-pattern and editing-pass sections of `voice-and-style.md`; judge each one in context, because a quoted word or a technical term can stay. Then run `python3 scripts/prose_check.py <file>` (from this skill's folder) and rewrite each cluster it reports.
4. Edit pass. Delete sentences that restate the heading, summarize the page, announce what comes next, or praise the software. Check that every step is an action, every claim is specific, every link works.
5. Report what you changed and which examples you ran, and how.
