---
name: diagrams
description: "Use only when the user asks for it: /tabby:diagrams, or a request for a diagram, flowchart, architecture, sequence, state, entity-relationship, deployment or data-flow picture, or an explainer animation, as SVG or animated HTML. It holds the builder and the checkers. Never start on your own."
disable-model-invocation: true
license: MIT
---

# Diagrams and explainer animations

Say one thing per picture. Delete a node or a line when the picture still works without it. Write the first valid file early, then check and look.

- **A diagram:** read `diagrams/quickstart.md` and follow it.
- **An animation:** read `animation/quickstart.md` and follow it.
- **Only when a check finding or an unusual request needs it:** `diagrams/style.md` (look, tokens, the `design.md` mapping), `diagrams/connectors-and-icons.md`, `diagrams/types.md` (one section per type), `animation/motion.md`, `animation/pipeline-and-formats.md` (video, only if asked).

Never miss:

- Taste and tone: `../tabby/references/taste-and-tone.md`.
- If `design.md` or `DESIGN.md` exists at the repository root, read it first and map it (`diagrams/style.md`). Say in the reply what was applied and what was not.
- Build from a JSON spec with `assets/diagram/make.mjs` (or `assets/animation/animate.mjs`); do not hand-place coordinates. Then run `assets/diagram/check.py` (or `assets/animation/check-motion.mjs`) and fix every finding before you report. Show what the checker said, not "looks fine".
- Content comes from the code or the user's material. A part or arrow you cannot point to is left out or marked `(assumed)`.
- A picture with more than 9 nodes, 12 connections or 2 focal points is two pictures.

Needs: Node 22 for the builders; Playwright Chromium to render and to check motion; ffmpeg only for video. Ask before installing any of them; if one is missing, say what was not checked. Playwright is the Node package: run the renderer or `check-motion.mjs` to find out (they say when it is missing); Python's `import playwright` failing says nothing about it.

Defaults come from `## Tabby` or `## Python defaults` in AGENTS.md. Ask only what is still unknown, and for a vague request ("draw our architecture") propose first: the one thing the picture says, who reads it and the type, as in `../tabby/references/ask.md`; restate in a line and go. A screen, dashboard, template or docs site is the `frontend` skill, not this one.
