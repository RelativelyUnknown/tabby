# What the design canon agrees on

Read this when a page needs a decision the checkers cannot make: type, grid, hierarchy, how much to show. It distils books, free guides and designers' own writing into rules you can apply. Each line is a paraphrase; none of the sources is reproduced. The mark in brackets says how it was checked: **read** (a real page of the source was read for this round), **second-hand** (a summary or notes, not the source) or **memory** (not re-read). Treat second-hand and memory lines as a prompt to verify, not as fact.

## Text and type

- Body text 15 to 25 px on the web, line spacing 120 to 145% of the size, a line of about 45 to 90 characters; cap the measure in `ch`, not pixels (Butterick, Every Layout: **read**; Bringhurst's 45 to 75 reaches us through Every Layout: **second-hand**).
- Typeface choice matters less than how it is set: leading, word and letter spacing, whitespace, one clear hierarchy (iA: **read**). Use a real font, not the system default, for the voice of a page; monospace is not for body text (Butterick: **read**).
- Pick one modular scale ratio and apply it strictly; steps are the base times the ratio to the power n, kept as custom properties (Every Layout: **read**). A fixed list works too: 12, 14, 16, 18, 20, 24, 30, 36, 48, 60, 72 (a note-taker's summary of Refactoring UI: **second-hand**).
- All caps only for short labels, with a little added letter-spacing; bold and italic sparingly and not together (Butterick: **read**). Curly quotes, kerning on, one space after a sentence.
- Hierarchy is made of size, weight and colour; two weights are enough, and secondary text is quieter, not smaller everywhere (Refactoring UI: **second-hand**).
- Leading is looser on small text and tighter on large headings. A heading with the same leading as the body looks unfinished (**second-hand**).

## Space, grid and layout

- Space from a short scale (4, 8, 12, 16, 24, 32, 48, 64, 96), and start with more whitespace than feels needed (Refactoring UI: **second-hand**). Group by proximity before borders.
- A grid derived from the content, with deliberate breaks, beats a grid copied from a framework (Müller-Brockmann, Boulton, Vinh: **second-hand and memory**). Keep one vertical rhythm.
- Build layouts that adapt without a breakpoint patch: Grid with `minmax()` and `fr`, `repeat(auto-fit, minmax(…, 1fr))`, `object-fit: cover` for photographs; use container queries for components and media queries for page-level layout (Simmons, MDN: **read**). Put a breakpoint where the layout breaks, not at a device width (Marcotte: **read**).
- Design for scrolling, not for the first screen, and look at it in a real browser at narrow, wide and in-between widths (Simmons: **read**). Design the core task for the small screen first; the constraint forces you to rank what matters (Wroblewski: **read**).
- Test with extreme real content (a long name, an empty list, forty items), then feed the fixes back into the component (Frost: **read**).

## Colour, depth and imagery

- A small colour system: 8 to 10 greys and 5 to 10 steps per accent, filled from the ends inward; no pure black text and no pure white on a dark page (Refactoring UI: **read**, a preview chapter). `scripts/palette.py` does this in OKLCH.
- Shadows come from one light direction; offset about twice as far vertically as horizontally; higher elevation means larger offset and blur and lower opacity; stack three to five soft layers, tint them to the background hue, name three elevations, and do not animate stacked shadows (Comeau: **read**).
- Remove ink that carries no information: borders, fills and heavy gridlines that a chart or table does not need (Tufte data-ink: **read**; small multiples: **memory**).

## Honest interface, speed and restraint

- Do not make the reader think: the page says what it is, clickables look clickable, the current location is shown, and noise is guilty until proven necessary; cut the words by half, then again (Krug: **second-hand**). Links are underlined and buttons look pressable; only links and buttons respond to clicks; do not break the back button (Brutalist Web Design: **read**).
- Show status, speak the reader's language, give an exit or undo, be consistent, prevent errors, prefer recognition to recall, keep it minimal, make errors say how to recover (Nielsen's ten heuristics: **read**).
- Speed is quality. Animation that signals context feels fast; animation that accumulates slows the page. Name actions so the safe choice is the obvious one (Mod: **read**).
- "As little design as possible": no decoration that does not solve a problem; understandable, honest, unobtrusive, long-lasting (Rams: **read**; GOV.UK's "be consistent, not uniform" and "do the hard work to make it simple": **read**).
- Work with the web's grain: a page that behaves like a web page beats a stunt (Chimero: **second-hand**). A visible grid is part of some brands' look (Vercel Geist: **read**).
- Awwwards weights design 40%, usability 30%, creativity 20% and content 10% (a search snippet: **second-hand**): the fundamentals outweigh the effects, which is also how Tabby orders its checks.

## Added in a later round (all read)

- Use no more than about three element sizes, make the most important the biggest, and do not lower text contrast to de-emphasise it (Nielsen Norman Group, citing Lupton and Poulin).
- Users skim in an F: two sweeps across, then down the left. Put the point in the first two paragraphs and start headings and bullets with the words that carry information (Nielsen, eye-tracking of 232 users).
- Line height for screen text is looser than the browser's 1.2, about 1.4 to 1.5; keep lines near 60 to 70 characters and avoid justified text without hyphenation (Cavazza in Smashing, Butterick).
- Separate content from appearance, size in relative units, scale margins with the type, and never carry meaning in colour alone (Allsopp, "A Dao of Web Design").
- Build on what the platform already does; keep the vocabulary small; let a browser ignore what it does not understand instead of failing (Keith, *Resilient Web Design*, chapter 1).
- Fluid grids, flexible images and media queries are three parts of one idea, and the layout must still work where media queries are missing (Marcotte).
- Design the interface before the code, start from the core content (the post itself) and build outward, and let a feature earn a place in the design (Basecamp, *Getting Real*).
- Start with user needs, do the hard work to make it simple, start small and iterate (GOV.UK principles).
- Weights and tracking for Inter: tabular figures (`tnum`) in tables, the text optical size for body and the display size for large type (rsms.me).

- Plan a page as atoms, molecules, organisms, templates and pages only as a way to move between the parts and the whole, not as a rule; test templates with real, awkward content (an empty cart, a very long headline, an admin and a plain user); keep text and image paths apart from structure, and give variations as flags on one pattern (Frost, *Atomic Design*, chapters 2 and 3).
- Proximity groups: keep a label near its field and a larger gap before the next pair, chunk a 12-field form into three meaningful groups of four, put a heading nearer its own section than the one above, and recheck the grouping at every breakpoint (Harley, NN/g).
- Short laws worth applying: fewer, simpler choices decide faster (Hick); follow conventions people know from other sites (Jakob); keep response under about 400 ms (Doherty); accept loose input and send strict output (Postel); complexity moves, it does not vanish, so put it on the system (Tesler). The index is second-hand: definitions only (Laws of UX).

## Use

Before the plan (`design-plan.md`), pick the three or four lines here that bear on the page and state them in the plan. In the critique, name the line a flaw breaks ("measure is 110 characters: Butterick, Every Layout"). A number here is a starting point to adjust by eye, never a law.

## Sources

Read: practicaltypography.com (summary of key rules), every-layout.dev (axioms, modular scale), nngroup.com (ten heuristics), vitsoe.com (good design), alistapart.com (Responsive Web Design), bradfrost.com (atomic design), lukew.com (Mobile First), developer.mozilla.org (grid, container queries), web.dev (layout), brutalist-web.design, ia.net (typography), gov.uk (design principles), craigmod.com (fast software), joshwcomeau.com (designing shadows), refactoringui.com (colour palette preview), vercel.com/geist, infovis-wiki.net (data-ink ratio). Second-hand: notes on *Refactoring UI* and *Don't Make Me Think*, a summary of Chimero's essay, a search snippet for Awwwards. Added later: nngroup.com (visual principles, F-pattern), alistapart.com (Allsopp, Marcotte), smashingmagazine.com (legibility), resilientwebdesign.com chapter 1, basecamp.com/gettingreal, rsms.me/inter. Not read: Zeldman (the pages found were blog indexes), Bringhurst, Müller-Brockmann, Lupton, Lynch and Horton (contents only), Boulton, Vinh, Zeldman, Santa Maria, Monteiro, Cederholm. None of the pages states a permissive licence; all are used as ideas only.
