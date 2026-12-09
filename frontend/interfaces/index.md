# Interfaces

A Python project's screens: a server-rendered web app, a data app, a docs site, a README. The method is the same for each: know the visitor's job, build with the project's own tools, check by measuring and by looking.

0a. **Public page or landing page from scratch?** Name the kind, write the copy first, plan screens, then take the look from a deal: [kinds-and-deal.md](kinds-and-deal.md). It replaces choosing by habit.
0. **Vague request?** Find the concept first ([concept.md](concept.md)): propose subject, audience and job, ask at most three questions, offer three named directions, write `design.md`. Skip it when the brief is specific.
1. **Context before looks.** Read `design.md` (or `DESIGN.md`) and `## Tabby` in AGENTS.md; look at what the project already has (its CSS framework, templates, theme config, existing pages). Match it. A redesign is only for when it is asked.
2. **Brief in five lines, then a plan, then build.** The plan (direction, colour, type, layout, one bold choice, moments) is in [design-plan.md](design-plan.md); review it against the brief before any CSS. Who comes; the one job they came to do; the one thing the screen must make easy; the content that really exists (never invented figures, names or logos); the limits (accessibility, devices, existing components). Write it in the reply, not in a file.
3. **Pick the mode from the visitor's job** and read [layout-and-states.md](layout-and-states.md): *persuade* (a landing page, a project site), *operate* (a dashboard, an admin screen, an internal tool), *read* (documentation, a reference).
4. **Reuse before building.** An existing template or partial, then the project's framework or theme, then a standard HTML element; a new component last. Never cut labels, focus order, contrast or keyboard use for brevity.
5. **Build with the project's tools.** A project on Tailwind, Bootstrap, Pico, Streamlit's theme or MkDocs Material stays on it: set tokens through that tool's own settings, do not add a second system. Read the page for the surface: [server-rendered.md](server-rendered.md), [data-apps.md](data-apps.md), [docs-and-readme.md](docs-and-readme.md).
6. **Design canon.** Before the plan, pick the three or four lines from [design-canon.md](design-canon.md) that bear on this page (type, space, grid, hierarchy, restraint) and name them; in the critique, name the line a flaw breaks.
7. **Moments, visuals and motion.** Every page gets two to four planned moments from [eye-candy.md](eye-candy.md); a dashboard or tool uses its operate-screen section.
   Visuals and motion: A landing or public page gets a mark, one visual that belongs to the subject and subtle motion (hover, focus, a small entrance), none of it invented: [visuals-and-motion.md](visuals-and-motion.md); photos come from `scripts/fetch_image.py`, which needs no key for Wikimedia Commons. A text-only, motionless landing page is a skipped decision; an admin form or data table may need less.
8. **Tokens and type** from [tokens-and-type.md](tokens-and-type.md): the same one-accent palette as the diagrams, so a project's pictures and screens match.
8a. **Both light and dark, or an unusual layout?** [dark-and-responsive.md](dark-and-responsive.md): derive the dark tokens, two `rem` breakpoints, form-field rules.
8b. **Another script or language?** Arabic, Persian, Hebrew, Korean, Japanese or Chinese, or `dir="rtl"`: read [scripts-and-languages.md](scripts-and-languages.md) before the type and layout rules.
8c. **Choosing a font?** [fonts.md](fonts.md): classes with verified-licence faces, the pairing lookup, the wordmark, loading.
8d. **Choosing a voice for the copy?** [copy-registers.md](copy-registers.md): ten registers and the headline forms.
8e. **Planning a landing or public page?** [page-plans.md](page-plans.md): name the shape, a software page's cards, plans by kind, the grid and edges. `ui_lookup.py material "<words>"` finds a whole look (paper, ink, display face, accent) from 50 named materials.
9. **Refuse the known defaults** in [refuse.md](refuse.md) unless the brief earns one, and give a landing, product or showcase page the moments in [eye-candy.md](eye-candy.md) so it is not flat.
10. **Check, then look.** `node assets/interfaces/ui-check.mjs <url or file>` measures what a machine can (it needs Playwright Chromium; ask before installing). A finding is fixed, or waived with a reason of at least 12 characters in `.tabby-ui-waivers.json`. Then look at the page at 390 px and at 1280 px, in light and dark, with the keyboard: the checker does not see hierarchy, fit or voice.

11. **Keep it checked.** A page people will use gets a browser test in the project's own suite: the main path, axe on each page, keyboard and reduced motion ([browser-tests.md](browser-tests.md)). Copy is written from the project's facts and run through `docs/scripts/prose_check.py` (step 0a and `../../tabby/references/copy-that-sounds-human.md`).

Run `python3 scripts/tells_check.py <templates and css>` (from the `frontend` skill's folder) for the default tells and token contrast, then do the critique pass in [design-plan.md](design-plan.md).

Say in the report what the checker measured, what you looked at, and anything not checked.
