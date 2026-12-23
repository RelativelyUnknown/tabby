---
name: frontend
description: "Anything a person will see and operate in a browser from a Python project: a page, form, table, dashboard, report, internal tool, docs site, landing page, a Streamlit, Dash or Gradio app, or an accessibility, mobile or dark-mode fix. Not for diagrams (diagrams). Runs only when the user asks for it (/tabby:frontend); never starts on its own."
disable-model-invocation: true
license: MIT
---

# Interfaces

**Shared with the other Tabby skills.** Read `../core/TABBY-CORE.md` once at the start (skip it if it is already in this session). Read the shared pages whose subject you touch and name them in the report: a backend's tests and security (`../tabby/development/testing/test-quality-scorecard.md`, `../tabby/development/application/apis/shared/api-security-owasp.md`), a picture on the page (`../diagrams/diagrams/style.md`), a README or user text (`../docs/SKILL.md`).

Start from `interfaces/index.md`: the method in one page and an index of what each other page answers. Read the page for the surface you touch and the ones whose question you are facing; stop when you can act. A request that leaves the look open starts with `interfaces/concept.md` (interview first, then `design.md`) and `interfaces/design-plan.md`. A request that fixes the look (a `design.md`, a stated style, an existing design system) skips both and follows it.

## Done means

Reach these outcomes by whatever route suits the page. In the report, say which you reached and how you know, and which you did not.

- **A look that comes from the subject.** The page follows the project's own `design.md`, framework and existing pages; a redesign only when asked. Where there is no look yet, settle subject, audience, job and temperament with the user (or take the recommended answers and mark them `(assumed)`), record them in `design.md`, and plan before CSS. Each flourish earns its place with a fact about the subject; how much the page shows off was a decision, and zero is a valid answer.
- **Built with what the project has.** Tailwind, Bootstrap, Pico, a Streamlit theme, MkDocs Material: set tokens through that tool, no second styling system. Reuse in order: an existing template or partial, the project's framework or theme, a standard HTML element, then a new component.
- **Copy from the project's facts.** Real things the product does, not slogans that fit any product. Read `../tabby/references/copy-that-sounds-human.md` and the AI-patterns section of `../docs/voice-and-style.md`, then run `python3 ../docs/scripts/prose_check.py --copy <page or template>` as a tripwire (for text built in JavaScript, check its rendered `innerText`). A signal is a question: fix it or say why it stays.
- **Measured and looked at.** `node assets/interfaces/ui-check.mjs <url or file>` (Playwright Chromium; ask before installing) and `python3 scripts/tells_check.py <templates and css>`, then look at the page at phone, tablet and desktop widths, in light and dark, with the keyboard. These tools catch what a machine can see and miss hierarchy, fit and voice; a warning is a prompt to look, not a score to satisfy. A finding is fixed or waived in `.tabby-ui-waivers.json` with a reason that names the evidence. If the checker cannot run, say the page was not measured. Measure only pages the change touches.
- **Kept checked.** A page people will use gets browser tests in the project's own suite: the main path, axe on each distinct page, keyboard and reduced motion (`interfaces/browser-tests.md`).
- **Critiqued once, then fixed.** Name what is wrong as a reviewer would, fix what you can, and report only what you could not and why.

## Hard floors

These are literal, and are never traded for brevity or style: labels on every control, focus order and a visible focus, contrast, keyboard use, reduced motion; no invented figures, names, logos or customers; a page change you have not measured and looked at is not done.

**What appears must not move what is there.** An error, a result or a loading line that pushes the rest down makes people click the wrong thing. Reserve its room from the start: keep the message element in the page, empty and not `hidden`, with `min-height: 1lh` (or let the error replace the help line), and show an error on a field by colour, not by a wider border.

## Tools

Each answers one question. `scripts/ui_lookup.py` finds a palette, font pairing, landing pattern or chart form for a kind of product, and `material` a whole look from words (fonts are OFL or Apache; `interfaces/fonts.md`). `scripts/deal.py` generates a starting look (`interfaces/kinds-and-deal.md`). `scripts/palette.py` builds contrast-checked palettes, `compose.py` draws abstract or geometric art, `wada.py` and `periods.py` look up historical colour sets (hex approximate; run through `palette.py`). `scripts/fetch_image.py` finds photos (Wikimedia needs no key): look at the candidates yourself, keep one with its licence and credit it. Other scripts and languages: `interfaces/scripts-and-languages.md`; motion: `interfaces/motion-rules.md`, `interfaces/visuals-and-motion.md`; the principles behind the pages: `interfaces/design-canon.md` (lines marked second-hand are to verify, not quote).

A diagram or an explainer animation is the `diagrams` skill; it reads the same `design.md`, so a style agreed in chat goes into `design.md` before the page ships. When the user states a style in chat and none is saved, finish the work, then ask once at the end: "Should this always apply in this project? Yes, save it to `design.md`." Write nothing before a yes, and nothing at all on a no (do not ask again this session). Defaults come from `## Tabby` or `## Python defaults` in AGENTS.md. Taste and tone: `../tabby/references/taste-and-tone.md`.
