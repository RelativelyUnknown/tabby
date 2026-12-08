# Design plan and critique

A page with taste has a subject, a plan and one bold choice. Write the plan in the reply before any CSS; it is short. A vague request starts with [concept.md](concept.md), which ends in a `design.md` this plan follows.

## 1. Subject first

Name the product, who uses it and what they came to do, in one line each. Then take cues from the project itself: its logo, README tone, domain (a billing tool and a birdwatching log should not look alike), existing screenshots. Say what you borrowed ("accent from the logo's green"). A project with a `design.md` skips the cues and follows the file.

## 2. The plan (six lines)

- **Direction:** a name and a reason ("quiet ledger: warm paper, dense tables, one ink-blue accent, because accountants scan columns all day").
- **Colour:** 4 to 6 named values, each with a role (surface, ink, label, accent, status). One accent; status colours arrive with words.
- **Type:** two or three roles (display, text, mono for figures) with real faces and a fallback stack. One family is allowed when the brief earns it; say so.
- **Layout:** one sentence plus a rough ASCII sketch. Name the one dominant element per screen.
- **Boldness:** where this page spends its one risk (a large number set in a serif, an unusual column grid, a full-bleed table). Everything else stays quiet.
- **Moments:** two to four devices from [eye-candy.md](eye-candy.md), each with the fact about the subject that earns it ("large figure: open shortages, because that is the manager's one question"). Write none and the page will come out flat, which `tells_check.py` reports.

## 3. Review the plan against the brief

Read it as a stranger. If it would fit any similar page (a SaaS dashboard with a blue accent and card grid), revise the generic parts before coding. Check it against the defaults in [refuse.md](refuse.md): a direction that lands on a listed default needs a reason from the brief. The brief's own words win over this page and over the list.

Record the chosen direction in the project (a `design.md`, or a comment at the top of the CSS tokens) so the next change continues it instead of restarting.

## Page budgets and the mirror test

For a landing page: six to nine sections, about 450 visible words at most, a hero headline of seven words or fewer, one primary button style, one container width, photographs under a third of the page below the hero and never two photo-led sections in a row. Then ask: would a different brief in the same category get this same combination of layout, palette and type? If yes, change one decision until it would not.

## Redesigning a screen that exists

Copy tests, per headline: can the reader picture it, could it be proven false, could only this business say it. Section heads say what the visitor will see or get (`Three loaves a morning`), not a category (`Features`, `Why us`); the subhead says what it is, for whom and the one difference in twelve words or fewer. Sample data inside a built product uses `example.com` and values that read as samples, never a figure a visitor could take as a claim.

Audit before editing: list each generic sign with where it is, and call the screen heavy, light or no slop. Write a five-line direction (product, character, world, moments, signature) and wait for a yes. Then make the fixes in passes across the whole screen, finishing each before the next: spacing, colour, icons, copy, type, layout, details, visuals, motion. Keep the sections and their order unless the user asks otherwise.

## 4. Build, then critique once

After `ui-check` and `scripts/tells_check.py <templates and css>`, look at the page at 390, 768 and 1280 px and check the moments exist and work (and the flat-page warning is gone), then write three concrete flaws, each naming an element ("headline and body differ by one size step", "the table has no visual anchor"). Score the page on four questions, originality weighted most: does it hold together; does it look like the subject and not like any similar page; is the craft clean (alignment, spacing, type); does it work (states, keyboard). Fix the three flaws once, then look again. A flaw you can name and fix is fixed before you hand the page over; the final reply lists only flaws you could not fix, each with the reason. Never hand over a page with "known weaknesses" you chose not to fix.

## Copy is design

Controls name their action ("Save changes", not "Submit"); one verb per action through a flow. Empty states say what belongs and what to do. No "Welcome to", no lorem ipsum, no invented figures. Headlines and blurbs pass the swap test in `../../tabby/references/copy-that-sounds-human.md`; run `docs/scripts/prose_check.py` on the page.

## Polish pass

Polish refines; it never hides a redesign. Keep the existing look, content and behaviour; if the concept is wrong, say so and recommend a redesign. Classify each drift before fixing it: a missing token (the system needs a reusable value), a one-off (an existing component or pattern should replace it), a conceptual mismatch (the flow or hierarchy differs from comparable parts of the product) or a local defect. Fix the cause at the narrowest correct level. Work in this order: broken or blocked tasks, data loss and misleading state; missing loading, empty, error, success, disabled and permission states; flow, hierarchy, responsive and design-system drift; visual and motion inconsistency; code and asset cleanup. Do not perfect one corner while the rest sits below the same bar. A checker result is evidence of a defect, not proof of quality: look at the rendered page on its real path.
