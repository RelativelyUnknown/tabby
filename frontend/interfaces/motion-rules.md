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

## Recipes for stateful controls

From the Hallmark microinteractions guide (MIT), fitted to server-rendered pages. Durations: 120 ms for a press or colour change, 220 ms for hover, tooltip and menu, 300 ms for a modal, drawer or accordion; arrivals ease out, exits ease in and take 60 to 75% of the entrance.

- **Silent success.** When the user can see the result, no toast. Toasts are for failures and for effects the page cannot show: one corner, 4 to 6 s on screen, paused on hover and focus, an error toast carries one retry.
- **Optimistic with rollback.** Update the screen at once, send the request, and on failure put it back and offer a retry. On a server-rendered page without JavaScript this is a redirect to the same page with the error, keeping the input.
- **Press and focus.** Hover is one signal (a colour step); press is a 1 px drop; the focus ring appears at once and never animates. The label sits above a field and never moves: a floating label is a placeholder pretending to be a label.
- **Validation.** First on blur once the field was touched, then on every input, never on the first keystroke. The helper line swaps for the error in the same reserved line so nothing jumps.
- **Modal.** Use `<dialog>` with `showModal()` (the page behind becomes inert and Escape works). The backdrop fades and the panel scales from 0.96 over 300 ms; first focus goes to the first interactive element, and focus returns to the opener on close.
- **Menu.** The Popover API gives light-dismiss, Escape and stacking for free; items may stagger 30 ms when there are eight or fewer.
- **Tooltip.** Opens after 800 to 1000 ms on hover and at once on focus; it stays while the pointer moves onto it and closes on Escape (WCAG 1.4.13).
- **Tabs.** Move the indicator with `transform`, never `width`; a panel that changes height animates `grid-template-rows` from `0fr` to `1fr`.
- **Number tick.** Only for real figures: count from the previous value over 400 to 800 ms, format with the locale tools, and announce the final value once (`aria-live="polite"`).
- **Copy to clipboard.** The button's label swaps to `Copied` for about 2.5 s; no toast, the label is the feedback.
- **Drag to reorder.** The handle shows on hover and focus, a ghost at half opacity follows, a thin accent line marks the drop target, release snaps in 220 ms with no spring, and arrow keys reorder too.
- **At most three motion primitives per page** (for example one reveal, one hover signal, one functional loop). Under reduced motion, spatial movement collapses to a 150 ms fade and state still changes.

## Scroll-linked motion: at most one

From Hallmark's scroll-choreography guide (MIT). The default is none; a reveal-once is the norm. Use one scroll-linked pattern per page, on structure only (a pinned section whose steps appear in turn, one display headline that wipes in mid-page, a 2 px progress line, a pinned half of a two-column section), never on body text and never on the hero headline.

- The base CSS shows the finished page. Put the effect inside `@supports (animation-timeline: view())` and `@media (prefers-reduced-motion: no-preference) and (min-width: 40rem)`, so reduced motion, phones and older browsers get the complete layout.
- Declare `animation-timeline` and `animation-range` after the `animation` shorthand, which resets them.
- Use `linear` easing: scrubbing maps scroll distance to progress, and a curve detaches the page from the thumb.
- Where the CSS is unsupported, the one fallback is an `IntersectionObserver` that adds a class once. Hide the element only under a `.js` class, so a failed script never leaves a blank page. No scroll listeners, no scrub polyfills.
- It counts as one of the page's three motion primitives.

## Motion character

Pick one for the whole product and scale every duration by it: **still** (print; nothing moves), **severe** (about 0.7 times the durations, snaps, no spring), **brisk** (0.85 to 0.9, an instrument panel), **calm** (1.0 to 1.3, gentle ease-out). Most pages carry too much motion, so the still answer is often right. Search as you type: debounce 250 ms, mark matches with `<mark>`, and announce the result count once when it settles, never per keystroke.

## Accessibility

- Do not answer reduced motion with a global `animation-duration: 0.01ms` kill: it destroys useful feedback (a state change, a progress cue). Replace spatial movement with a short fade and keep the state change and the hierarchy.
- `@media (prefers-reduced-motion: reduce)` makes non-essential motion instant. WCAG 2.2 criterion 2.3.3 (AAA) asks that motion triggered by interaction can be turned off; the OS setting counts as that signal (W3C WAI).
- Content that scrolls is essential movement. Extra motion added to scrolling must be controllable.
- Motion that runs by itself falls under 2.2.2: anything over five seconds needs a way to pause, stop or hide it.

## Sources

Read: Josh Comeau (CSS transitions, keyframe animations), web.dev animations guide, MDN "Using CSS animations", W3C WAI understanding 2.3.3, Chris Coyier's "ease-out, in" (2016, dated), Emil Kowalski "You don't need animations", greensock/gsap-skills (MIT), mblode/agent-skills `ui-animation` (licence not checked), anthropics/skills `frontend-design` (licence not verified). Not read: Material 3 motion and Apple HIG motion (the pages need JavaScript), Val Head's book (reached through Coyier only), Kowalski's paid course.
