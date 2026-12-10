# Eye candy: craft the subject earns

Eye candy is visual pleasure that belongs to the subject: a moment of scale, depth, motion or art that the content needs and a template would not give. `refuse.md` says what to leave out; this page says what to put in, so a page does not end up flat and safe. Read it when the design plan names the page's moments, and for any landing, product or showcase page. It applies to every page a person sees, including a dashboard or an internal tool; the "Operate screens" section says how much.

## Rules

1. **Earn it.** Each device ties to a fact about the subject. Remove it: if the page loses no meaning or character, cut it.
2. **Budget.** Two to four devices per page: one hero moment, one depth device, one motion, one illustrative asset. Keep quiet sections between them.
3. **One per viewport.** Never stack two devices in the same screen.
4. **Scale.** Once per page, set one word or number at least three times the body size and let it dominate.
5. **Depth.** Two elevation levels at most. Shadows tinted toward the ground colour, low in opacity, one light direction. No glass, no glow.
6. **Colour.** One accent and one second tone. One full-bleed colour block or inverted band per page, with contrast checked.
7. **Imagery.** The product's own art, screenshots or output, cropped off an edge. No stock photos, no abstract blobs. Every image has alt text.
8. **Motion.** Transform and opacity only, with durations from `motion-rules.md`. Reveal on scroll once, and loop nothing but a muted diagram. Every animation has a `prefers-reduced-motion` fallback.
9. **Texture.** Grain only on large surfaces and only for tactile subjects. A gradient is never filler.
10. **Type.** One display moment with tight tracking. Never gradient text.
11. **Micro-feedback.** Every control has hover, pressed and focus states; actions such as copy confirm.
12. **Costs.** Effects add under 100 KB, cause no layout shift, work at 390 px, and the page still reads with effects off.
13. **Proof.** Screenshot at three widths and list each device with the subject fact it serves. A device with no fact is removed.
14. **Vary the layout.** A different shape for each section: one featured item and smaller ones, a list, a table where data is comparable, a full-bleed band. Tables are fine; the same shape three sections in a row is the failure.

## Operate screens (dashboards, internal tools, admin)

People use these all day, so craft here serves speed and does not slow it. Pick two to four, never delay an action for one:

- **Scale on the number that matters:** the one figure the screen exists for (open shortages, orders waiting) set large, with its unit.
- **Domain art:** a drawn element taken from the work itself, such as a bin-location chip, a label barcode, a status stripe, a progress bar styled like the thing it measures. Never stock art.
- **A status colour block:** one saturated block that means one state, with a word beside it (never colour alone).
- **Depth:** panels one step off the page with a soft tinted shadow; the active item lifts or inverts.
- **Feedback motion:** 150 to 300 ms on press, on a count changing and on a row leaving; nothing on page load.
- **A designed empty state:** drawn from the domain, with the next action.

A manager's screen can carry more of these than a picker's tablet screen, which keeps few, large and high-contrast.

## By kind of subject

| Subject | Reach for | Leave out |
| --- | --- | --- |
| Software or developer tool | Real output in a terminal panel, the product's diagram or animation, a mascot or mark cropped large | Stock people, abstract blobs |
| Product | Photography, large and cropped | Effects on top of the photos |
| Place (cafe, shop) | Flat colour, type, real photographs | Every effect (see `page-plans.md`) |
| Dashboard or internal tool | The operate-screen devices above | Load-in animation, decoration that moves data |
| Document or reference | Typography and one diagram | Anything that slows reading |

## How to add it

- Scale moment: one heading or figure at 4 to 8 rem with tight tracking, on a plain ground.
- Depth: a stage behind the main visual in the second tone, a card one step off the page with a soft tinted shadow, and a 2 px lift on hover.
- Motion: an animated diagram that plays in view, muted and looped, with a still under `prefers-reduced-motion`. One `IntersectionObserver` reveal per section, run once.
- Art: the project's own mascot or logo large, cropped off an edge; real checker output in a monospace panel.
- Colour block: one inverted dark band for the rules or the pitch, with the display type inside it.

## Check

`tells_check.py` warns on a flat page (no shadow, gradient or transform anywhere) and on three sections in a row built the same way. Neither proves the page is good; look at it at 390, 768 and 1440 px.
