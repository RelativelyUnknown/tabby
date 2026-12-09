---
name: frontend
description: "Use only when the user asks for it: /tabby:frontend, or a request for a page, form, table, chart, dashboard, report, internal tool UI, template or admin screen, a Streamlit, Dash or Gradio app, a docs site or landing page, or an accessibility, mobile or dark-mode fix. Not for diagrams (diagrams). Never start on your own."
disable-model-invocation: true
license: MIT
---

# Interfaces

**Shared with the other Tabby skills.** Read `../core/TABBY-CORE.md` once at the start (skip it if it is already in this session). When the project also has a backend, the same job includes its tests and security: read `../tabby/development/testing/test-quality-scorecard.md` before writing tests (see each new test fail once, and assert the reason, not only the status) and `../tabby/development/application/apis/shared/api-security-owasp.md` for the HTTP layer. A picture on the page: `../diagrams/diagrams/style.md`. A README or user text: `../docs/SKILL.md`. At most two of these per task; name them in the report.

Read `interfaces/index.md` and follow it (for a vague request, `interfaces/concept.md` first: propose, ask at most three questions, offer three directions, write `design.md`; then `interfaces/design-plan.md`: plan before CSS, critique once after), plus the one page for the surface you touch (two pages at most; say which). It covers the method (context, a five-line brief, the mode, build with the project's own tools, tokens, refuse list, check and look) and links one page per surface: `interfaces/server-rendered.md`, `interfaces/data-apps.md`, `interfaces/docs-and-readme.md`, plus `interfaces/layout-and-states.md`, `interfaces/tokens-and-type.md` and `interfaces/refuse.md` for the details; `interfaces/eye-candy.md` for the moments a page gets so it is not flat.

Required steps, in order, for any page a person will see (a dashboard or internal tool included). Name in the report which of these you ran, with the file or command for each:

1. **Concept and `design.md`** (`interfaces/concept.md`) when the request is vague; otherwise read the existing `design.md`.
2. **Look lookup:** `python3 scripts/ui_lookup.py product "<subject>"` and `material "<words>"` (or `scripts/deal.py` for a landing page) for palette, type and material; say what you took from it.
3. **Plan with moments:** `interfaces/design-plan.md`, including its Moments line: two to four devices from `interfaces/eye-candy.md`, each with the fact about the subject it serves. A dashboard or tool screen uses the "Operate screens" section there. A plan with no moments is not finished.
4. **Build** with the project's tools, then `node assets/interfaces/ui-check.mjs` and `python3 scripts/tells_check.py`. A flat-page warning is fixed (add a moment) or waived with a reason.
5. **Look** at 390, 768 and 1280 px and critique once.
6. **Write the copy from the project's facts**, not from habit: read `../tabby/references/copy-that-sounds-human.md` and the AI-patterns section of `../docs/voice-and-style.md` first, list three real things the product does and write about one, then run `python3 ../docs/scripts/prose_check.py --copy <page or template>` (for a page whose text is built in JavaScript, save its rendered `innerText` to a file and check that). Fix the signals it lists or say why one stays. Slogans that fit any product are the failure.
7. **Test it** (`interfaces/browser-tests.md`): the main path, axe on each distinct page, keyboard and reduced motion, in the project's own suite. Skip a kind only with a reason in the report.

`concept.md`, `design-plan.md` and `eye-candy.md` do not count toward the two-page limit below.

Never miss:
- Fix every flaw you can name before delivering; report only what you could not fix, and why.

- **Design canon:** for any page, read `interfaces/design-canon.md` once, pick the three or four lines that bear on it (type, grid, hierarchy, restraint) and name them in the plan. Lines marked second-hand or memory there are to verify, not to quote as fact.
- **A landing or public page from scratch:** read `interfaces/kinds-and-deal.md` first (for a vague one-line brief ask the `concept.md` questions, character included, then deal): name the kind, write the copy before markup, plan the page as screens, and take character, palette, type and hero from `python3 scripts/deal.py --kind <kind>` (full path) instead of choosing by habit. Skip it when the user, the chat or `design.md` fixed the look.
- **Character and colour first:** before any colour or style, name the character (playful, calm, serious, bold, refined, abstract or geometric) from the subject and say why; playful is not the default. Choose colour with `../tabby/references/color-and-character.md` and `scripts/palette.py`, and use `scripts/compose.py` for abstract or geometric art. For a ready-made set of two to four colours that already balance, look one up with `scripts/wada.py` (Wada's 348 combinations; hex is approximate, so run it through `palette.py`). For a starting palette, font pairing, landing pattern or chart form by kind of product, use `scripts/ui_lookup.py` (194 product types, 74 pairings, every font OFL or Apache; read `interfaces/fonts.md`). Other languages and scripts: `interfaces/scripts-and-languages.md`. For palettes taken from artworks by period (ancient to modern) use `scripts/periods.py` (MetBrewer's 56 museum works with year and culture, and lisa's 128 by artist).
- **Marks, visuals and motion:** a page has a logo or mark, one visual that belongs to the subject (the real UI, a diagram, a drawn SVG, never an invented customer or photo), and subtle motion (hover, focus, a small entrance, reduced-motion honoured). Read `interfaces/visuals-and-motion.md` when you build a page, not a fragment, and `interfaces/motion-rules.md` when you set durations and easing. When a photo helps or the user asks for photos, find them yourself: run `python3 scripts/fetch_image.py search "<subject>" --source wikimedia --landscape --out img/candidates` (from this skill's folder, full path; no key needed), look at the candidates, `keep` one and credit it. Do not hand the job back to the user or guess photo IDs.
- **A vague request** ("make a dashboard"): read only `interfaces/concept.md`, state the concept in your first message (subject, audience, job; three named directions with a recommendation), write `design.md`, and only then read the other pages and build. With no one to answer, take the recommended answers and mark them `(assumed)`. Do not read `index.md`, `design-plan.md` or `refuse.md` before the concept is written.
- Taste and tone: `../tabby/references/taste-and-tone.md`.
- Read `design.md` (or `DESIGN.md`) and the project's existing pages, CSS framework and theme config first, and match them. A redesign only when it is asked.
- Build with the tools the project already has (Tailwind, Bootstrap, Pico, Streamlit theme, MkDocs Material). Do not add a second styling system. Reuse in order: an existing template or partial, the project's framework or theme, a standard HTML element, then a new component.
- Never cut for brevity: labels, focus order, contrast and keyboard use.
- Content that exists: no invented figures, names or logos.
- Check by measuring: `node assets/interfaces/ui-check.mjs <url or file>` (Playwright Chromium; ask before installing). Playwright here is the Node package, not Python's: run `ui-check` itself to find out, and only its message `Playwright is not installed here` means it is missing (`python3 -c "import playwright"` failing says nothing). Measure and look only at pages the change touches. Then look at the page at 390 px and 1280 px, in light and dark, with the keyboard. A finding is fixed or waived with a reason in `.tabby-ui-waivers.json`. Say what was measured, what you looked at and what you did not check; a page change you have not measured and looked at is not done.

A diagram or an explainer animation is the `diagrams` skill, not this one; it reads the same `design.md`, so when a style is agreed in chat, write it to `design.md` before the page ships and later pictures follow it. Defaults come from `## Tabby` or `## Python defaults` in AGENTS.md.

## Full sources

`reference-library/` holds copies of the taste-skill, Hallmark and impeccable pages Tabby's own pages were distilled from (see its README). They are source material, not guidance: no theme, shape or direction is picked from them. Open one file only for the reasoning behind a choice `interfaces/` does not explain, and say which.
