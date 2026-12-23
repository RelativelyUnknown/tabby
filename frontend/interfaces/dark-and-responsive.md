# Dark mode and responsive

Read when a page ships both light and dark, or has an unusual layout.

## Dark mode is a second design, not an inversion

- Derive each token again: paper at lightness 12 to 18% with a slight tint of the page's hue (never `#000`), ink at 92 to 96% (never `#fff`), elevated surfaces lighter than the canvas (about +3% per level), hairlines at 26 to 34%. The hue of a token never changes between modes.
- The accent drops in chroma and rises a little in lightness (a saturated light-mode accent glares on dark), and its on-colour pairing is checked again.
- Shadows go: elevation is lightness or an inset hairline ring (`box-shadow: inset 0 0 0 1px var(--rule)`). A card is lighter than its ground; a darker card reads as a hole. Headings share one colour.
- Light text on dark reads heavier: drop body weight a step (400 to 350 on a variable font) or add line height, as in `tokens-and-type.md`.
- Never `filter: invert()` or `brightness()` on photographs. Pick images that hold on dark, or set a light one in a lighter well like a mounted plate. Chart marks re-derive like the accent; gridlines come from the dark rule colour.
- Emit it as `[data-theme="dark"] { only the tokens that change }` plus the same overrides under `@media (prefers-color-scheme: dark) { :root:not([data-theme]) { ... } }`, so an explicit choice wins over the OS setting. A toggle sets the attribute and saves it, and a 4-line inline script in `<head>` reads it before first paint so the page does not flash. Set `color-scheme: light dark`.
- Check every contrast pair in both modes with numbers (`palette.py` or `tells_check.py`); a screenshot only shows one mode.

## Responsive

- Two breakpoints at most, in `rem` so they follow the user's font size: about 60rem for layout (grids to one column, sticky panes unstick, gutters shrink) and about 40rem for type (display sizes step down, side captions move inline). Fluid sizes use `clamp()`; layouts that change in kind use media queries. Never breakpoints in `px`, never device sniffing.
- Ask for capability, not width: `@media (hover: hover)` for hover styles, `@media (pointer: coarse)` for larger targets (at least 44 px, 48 px for primary controls). Expand a small control's hit area without changing its look (`::before { content: ""; position: absolute; inset: -12px }`).
- Clickable text never wraps at 320 to 1920 px. In order: shorten the label (`Start free`), then `white-space: nowrap` on the control, then collapse the row behind a menu and keep the two or three short links that fit.
- Use `dvh` or `svh`, not `vh`, for heights that meet the phone's toolbar; `width: 100%`, not `100vw`; with `viewport-fit=cover`, add the safe area to the gutter (`max(16px, env(safe-area-inset-left))`).
- A table on a phone keeps the column that names the row and the one that acts, restacked as labelled blocks or with the first column pinned; ten columns on a phone is a redesign.
- Images carry `width` and `height`, use `srcset` and `<picture>` for another crop, and are `loading="lazy"` below the fold but never on the largest above-the-fold image.
- A phone gets a different arrangement, not fewer functions: never hide a core action on a small screen. When blocks are reordered, change the order in the HTML, because keyboard and screen reader follow that and not the CSS.
- A component used in both a wide and a narrow place asks its container (`@container`), not the window.
- Every page renders without a fault from 320 to 1920 px; look at 320, 390, 768 and 1280, not only the two the checker measures.

## CSS that breaks without an error

- A menu or date picker inside an ancestor with `overflow: hidden` or `auto` is cut off. Put it in the top layer (`popover`, or `<dialog>` with `showModal()`), and flip it when it would leave the window.
- `overflow-x: hidden` on an ancestor stops `position: sticky` from working; `overflow-x: clip` does not.
- A grid column of `1fr` grows with a wide image, table or code block and pushes the page sideways; `minmax(0, 1fr)` does not.
- `content-visibility: auto` with `contain-intrinsic-size` spares the browser a long list below the fold. Measure before and after.

## Print and email

- **Print** (an invoice, a report, a recipe): hide navigation and buttons, open what is collapsed, print the address behind a link that matters, and keep a table row or a heading with its text from being split (`break-inside: avoid`, `break-after: avoid`). Look at the PDF.
- **Email:** one column of at most 600 px, tables for layout, inline styles, no script and nothing that needs hover, and the message still clear with images blocked. Send a plain-text part too.

## Form fields

- A field's border never changes width between states (a shifting border moves the layout): change `background-color`, `border-color`, `outline` or `box-shadow`, and reserve a transparent outline at rest so the focus ring appears without a shift. A field's edge needs 3:1 against the page.
- A placeholder shows a format (`01 Jan 2026`), never an instruction. Validate on blur once touched, then on every input. Disable submit only while a request is in flight, never at rest.
- Disabled is three signals together: reduced opacity (about 0.55), `cursor: not-allowed` and the `disabled` attribute (or `aria-disabled="true"` where it must stay focusable). Success shows the server's actual answer; no toast for something the user already sees, and no success state where no request was made.
