# Motion rules: how long, which curve, when not to

`visuals-and-motion.md` says which motion a page gets. This page says how to tune it. Each line is a paraphrase from a page that was read for this round; the source is in brackets. Numbers are starting points to adjust by eye.

## Whether to animate at all

- State the purpose first: explain, orient or delight. If you cannot, skip it (Kowalski).
- Frequency decides. Something seen dozens of times a day (menus, tabs, command palettes) gets little or none; keyboard-initiated actions get none (Kowalski, mblode).
- Fast feels responsive: a dropdown at about 180 ms beats the same one at 400 ms. Routine UI stays under about 300 ms (Kowalski, mblode).
- One orchestrated moment beats a fade-and-slide on every section; motion should answer something the user did (Anthropic's `frontend-design` skill).

## Principles that carry over

Willenskomer's twelve for interface motion (read on UX Magazine; he wrote them because Disney's set describes characters, not usability): easing, offset and delay, parenting, transformation, value change, masking, overlay, cloning, obscuration, parallax, dimensionality, and dolly and zoom. The ones that decide most real pages:

- Ease everything that is not real-time; linear movement looks mechanical (easing).
- Stagger related things so an image and its caption arrive as a unit and the button arrives separately (offset and delay).
- Make children follow their parent while it moves or is dragged (parenting).
- Show where a new element came from by cloning or masking it from its source, not by fading it in from nothing (cloning, masking).
- Move non-interactive background content slower than the interface so it recedes (parallax).
- Animate a changing number so a dashboard shows it is live (value change).
- Morph a control into its result (a submit button into a progress ring, then a check) so status is felt (transformation).

The video essay that prompted this page makes the other half: what is left still gives weight to what moves, a decisive state change (a tab, a modal) should not be tweened into noise, and a held frame is a choice. Decide the stillness before the motion.

## Timing

| Element | Duration | Curve |
| --- | --- | --- |
| Button press, hover transform | 100 to 160 ms | ease-out |
| Hover colour | about 200 ms | ease |
| Tooltip | 125 to 200 ms | ease-out |
| Dropdown, menu | 150 to 250 ms | ease-out |
| Modal, drawer | 200 to 350 ms | ease-out |
| Page or route change | 250 to 400 ms | ease-out |

Source for the rows: mblode's `ui-animation` skill; its licence was not checked, so the numbers are used as ideas only. Val Head's range through Coyier (100 to 200 ms for simple movement, up to 500 ms for large or complex) agrees.

## Curves

- Enter with ease-out, exit with ease-in; avoid ease-in for things that appear (Comeau, Coyier). Use `ease-in-out` for loops and `linear` for spinners (Comeau).
- Enter and exit differ: enter fast, leave a little slower or equal, and a hover can enter in about 125 ms and leave in a slower fade (Comeau, mblode).
- Pick two or three curves for the whole product and reuse them; a consistent easing vocabulary is part of the look (Coyier, a web-motion skill).
- Springs: default to no bounce. A little bounce (0.1 to 0.2) only after momentum such as a flick; an interrupted spring keeps its velocity (mblode).

## Cost

- Move things with `transform` and `opacity`. Never animate `top`, `left`, `width` or `height` for movement (web.dev, MDN, Comeau, GSAP skills).
- Name the properties; never `transition: all` (Comeau, mblode).
- `will-change` only on what is about to animate, then remove it (web.dev, Comeau, GSAP).
- Pause off-screen loops with `IntersectionObserver` (mblode, GSAP).
- Gate hover effects behind `(hover: hover)` so touch screens do not stick in a hover state (mblode).
- GSAP, when the project already uses it (MIT licence): prefer a timeline over chained delays, `stagger` over hand-set delays, `autoAlpha` for fades, `gsap.matchMedia()` with duration 0 for reduced motion (greensock/gsap-skills).

## Menus and tooltips

- A menu that closes when the pointer crosses a gap feels broken; add a short close delay (about 300 ms in Comeau's example).
- The first tooltip opens after a delay; its neighbours then open instantly with no animation (Kowalski).

## Accessibility

- `@media (prefers-reduced-motion: reduce)` makes non-essential motion instant. WCAG 2.2 criterion 2.3.3 (AAA) asks that motion triggered by interaction can be turned off; the OS setting counts as that signal (W3C WAI).
- Content that scrolls is essential movement. Extra motion added to scrolling must be controllable.
- Motion that runs by itself falls under 2.2.2: anything over five seconds needs a way to pause, stop or hide it.

## Sources

Read: Josh Comeau (CSS transitions, keyframe animations), web.dev animations guide, MDN "Using CSS animations", W3C WAI understanding 2.3.3, Chris Coyier's "ease-out, in" (2016, dated), Emil Kowalski "You don't need animations", greensock/gsap-skills (MIT), mblode/agent-skills `ui-animation` (licence not checked), anthropics/skills `frontend-design` (licence not verified). Not read: Material 3 motion and Apple HIG motion (the pages need JavaScript), Val Head's book (reached through Coyier only), Kowalski's paid course.
