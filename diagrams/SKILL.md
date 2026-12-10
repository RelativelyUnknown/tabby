---
name: diagrams
description: "Use only when the user asks for it: /tabby:diagrams, or a request for a diagram, flowchart, architecture, UML (sequence, class, state machine, activity, component, deployment, use case), entity-relationship or data-flow picture, or an explainer animation, as SVG or animated HTML. It holds the builder and the checkers. Never start on your own."
disable-model-invocation: true
license: MIT
---

# Diagrams and explainer animations

**Shared with the other Tabby skills.** Read `../core/TABBY-CORE.md` once at the start (skip it if it is already in this session). A diagram that goes on a page takes that page's look (`diagrams/style.md`, and `../frontend/interfaces/index.md` for the page). At most one other skill per task; name it in the report.

Say one thing per picture. Delete a node or a line when the picture still works without it. Write the first valid file early, then check and look.

- **A diagram:** read `diagrams/quickstart.md` and follow it.
- **A UML diagram** (the user says UML, or names sequence, class, state machine, activity, component, deployment or use case): read `diagrams/uml.md` too. Strict UML 2.5.1 notation; `design.md` still sets colour, font, borders and corner radius.
- **An animation:** read `animation/quickstart.md` and follow it.
- **Only when a check finding or an unusual request needs it:** `diagrams/style.md` (look, tokens, the `design.md` mapping), `diagrams/connectors-and-icons.md`, `diagrams/types.md` (one section per type), `animation/motion.md`, `animation/pipeline-and-formats.md` (video, only if asked).

Never miss:

- Taste and tone: `../tabby/references/taste-and-tone.md`.
- Character and colour: a picture takes the character of its page (calm, serious, bold, abstract); pick colours with `../tabby/references/color-and-character.md` and `frontend/scripts/palette.py --format diagram`, never a habitual warm accent.
- Look: use the first of these that exists, and say in the reply which and what was applied or not (`diagrams/style.md`, "Where the look comes from"; read a `design.md` in full and map its rules, not only its colours: the spec's `theme` takes `accent`, `surface`, `ink`, `font`, `mono`, `radius`, `border`, `borderColor: "ink"`, `icons: false` and `labels: "mono"`; a rule with no key is said so in the reply, never silently dropped; the nearest `design.md` to the target folder wins): (1) what the user said in this chat about colours, fonts or style, including a frontend style agreed earlier; (2) `design.md` / `DESIGN.md`; (3) the repo's own tokens (CSS variables, Tailwind or Streamlit theme config, docs-site theme); (4) a frontend direction already picked; (5) the default tokens. Never ask for a look the chat or repo already gives.
- Build from a JSON spec with `assets/diagram/make.mjs` (or `assets/animation/animate.mjs`); do not hand-place coordinates. Then run `assets/diagram/check.py` (or `assets/animation/check-motion.mjs`) and fix every finding before you report. Show what the checker said, not "looks fine".
- Content comes from the code or the user's material. A part or arrow you cannot point to is left out or marked `(assumed)`.
- A picture with more than 9 nodes, 12 connections or 2 focal points is two pictures.

## Remember the choice

When the user names a UML type or states a style in chat ("make it dark", "square corners", "use UML"), and nothing already saves it, finish the picture and then ask once, at the end of the reply and not before the picture: "Should this always apply to diagrams in this project? Yes, save it to `design.md`." (for a UML standard: to AGENTS.md). Edit nothing before an answer.

- **Yes, style** (colours, fonts, corners, borders, icons): write it to the nearest `design.md` in the keys the builder reads (`style.md`); create a small `design.md` if there is none.
- **Yes, UML standard:** add one line under `## Tabby` in AGENTS.md, for example `diagrams: UML 2.5.1 notation for sequence, class, state machine, activity`.
- **No, or "just this once":** write nothing and do not ask again this session.
- Do not ask when the same rule is already saved. If a chat style contradicts the saved one, the chat wins for this picture and the question becomes "Update the saved style?". With no write access, name the line you would have written.

Needs: Node 22 for the builders; Playwright Chromium to render and to check motion; ffmpeg only for video. Ask before installing any of them; if one is missing, say what was not checked. Playwright is the Node package: run the renderer or `check-motion.mjs` to find out (they say when it is missing); Python's `import playwright` failing says nothing about it.

Defaults come from `## Tabby` or `## Python defaults` in AGENTS.md. Ask only what is still unknown, and for a vague request ("draw our architecture") propose first: the one thing the picture says, who reads it and the type, as in `../tabby/references/ask.md`; restate in a line and go. A screen, dashboard, template or docs site is the `frontend` skill, not this one.

Paths named in this skill (`diagrams/`, `animation/`, `assets/`) are inside the plugin. Write the user's files in the project's own folders (its `docs/`, its README), never inside the plugin directory.

## Full sources

`reference-library/diagram-design/` holds the source guides for about 60 diagram types (see its README). They are source material with another look and their own size limits, not guidance: Tabby's `diagrams/style.md` wins. Open the one for the type being drawn only for its reasoning (what the diagram is for, what misleads), and say which.
