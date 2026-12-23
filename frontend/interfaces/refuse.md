# Known defaults to refuse

These are what an interface drifts into when nobody decides. Each is a default, not a ban: the brief's own words can earn one, and reaching for one without a reason means a decision was skipped. Items the checker detects are marked (c). Fix the element, do not soften it.

## Whole-page directions that became defaults

Models converge on a few looks. Each is fine when the subject earns it and a skipped decision when it does not: a cream page with a terracotta accent and a serif headline; near-black with one acid-green or violet accent; newspaper hairlines and small caps on everything; the identical rounded card repeated across the page; template chrome (caps eyebrows, middle-dot strings, arrow suffixes on links, a gradient number in a hero). Name the direction you chose and why in the plan ([design-plan.md](design-plan.md)). Banning one default tends to produce its neighbour, so choose from the subject, not from the list.

## Scaffolds

- Same-size cards of icon, heading and text as the whole page structure. Cards inside cards. (Use a table for tabular data, a list for a list.)
- The hero-metric block: one huge number, a small label, supporting stats, an accent.
- A small label above a heading (an eyebrow), or section numbers (01, 02, 03) when order carries no meaning. The heading carries its own weight.
- A modal for something that needs no interruption.
- A page with a card and a gradient for every idea; one idea per screen needs one treatment.

## Surfaces

- Gradient text (c). Emphasis is weight or size.
- Glass and blur as decoration; backdrop blur on many elements (c, warning).
- A coloured side stripe on a card, callout or list item: a border of 3 px or more on one side only (c).
- A hard offset block shadow (`6px 6px 0`) in a design that is not deliberately that style (c).
- A coloured glow: a zero-offset shadow with a wide blur (c).
- A hairline border under a wide soft shadow (the "ghost card"). Pick one device.
- Over-rounded corners (a 40 px radius on a card) and pills used for everything.
- Decorative backgrounds: grid lines, stripes, noise, radial halos, with nothing real under them.
- Sparklines, progress rings and soft-shadowed rectangles standing in for content.
- Unicode glyphs or emoji as icons. One icon set, one stroke weight.

## Sameness of structure

Tables, grids of equal cards and bullet stacks are what a model builds whenever it has a list. Each is right somewhere; the habit is the failure.

- A table where the content is not a grid: a feature list, steps, a label and its description, pricing as rows of ticks. Use prose, a list, a numbered list, a table where the data is comparable, or a form. A table is not banned; the failure is one shape repeated, so vary the layout from section to section. A table is right for data people compare; the habit of one in every section is the failure.
- Three or more tables on one page or screen (a reference page may have them). Keep the ones that are lookups and give the rest another shape.
- A row of three equal cards with an icon, a heading and two lines under each. Make one feature larger, run them as a list with a visual beside it, or tell one in a sentence. A grid of equal tiles on every section is the same failure.
- Cards nested inside cards, and a rounded icon tile above every heading.
- Every section the same shape (heading, subtitle, grid). Alternate: a wide image beside text, a single large statement, a list, a quote from a real user, a screenshot.
- A dashboard that is a wall of stat cards over a table. Lead with the one number or chart the user came for: one chart is the largest thing on screen, the rest are smaller and different in kind (a ranked list beside a wide chart). A stat card is a label, a figure and a change against a stated comparison, with no sparkline or icon added.

`tells_check.py` warns about three or more `<table>`s and about repeated equal three-column grids.

## Type and colour

- A system display face as a headline voice when the page has its own world; the nearest installed font is a failure, not a fallback.
- Mono type as a costume for "technical". It is for code, identifiers and aligned figures.
- A flat hierarchy: every level the same weight and size. Crushed tracking, all-capital body text, justified text, a single word alone on the last line.
- Grey text on a coloured background. Low-contrast text (c).
- Purple-to-blue gradients, glowing accents on near-black, a cream palette chosen because it is fashionable. Pick the theme from where and when the page is used.
- Tiny text under 12 px (c).

## Motion

- The same large fade-and-rise on every section, or one that moves text while it is read. A small entrance on the hero and one or two groups lower down is expected (`visuals-and-motion.md`); having no motion at all is the opposite failure.
- Photos that show nothing about the subject (smiling people at laptops), or one that stands in for a customer. A page with no logo, image, illustration or icon at all, a text-only hero called minimal, or stock-style abstract blobs.
- Pulsing status dots, blinking cursors, marquees, bounce or elastic easing (a playful character may overshoot slightly on hover, nowhere else).
- Infinite animations that ignore `prefers-reduced-motion` (c).

## Copy

- A hero or tagline that fits any product ("tracks everything in your A, B and C, so you stop D and always know E"): read `../../tabby/references/copy-that-sounds-human.md`, name the mechanism and one concrete thing, and use only features the project has.
- Generic claims ("a seamless, powerful platform"), forced contrast ("Not a tool. A platform."), and puffery. Say what it does.
- The same sentence repeated inside one block; filler in a button; an error with no way out.
- Figures, quotes, logos or testimonials the project does not have. Mark a placeholder as one.
- A greeting as the title (`Welcome back, Sam! 👋`): the title names the context (the page, the period). No exclamation marks in interface text; headings, labels and buttons end without a full stop; hype badges (`New ✨`, `Beta 🚀`, `PRO`) go unless the product needs them, and then they are quiet text; keyboard shortcuts are small keycaps.
- Em dashes used as a tic. (See `voice-and-style.md` in the `docs` skill for the wider list.)

## Opening a section without an eyebrow

Ask what the reader does not yet know. If nothing, open with nothing: space above, the heading flush. Otherwise: let the heading announce its subject in its first two words; a bold lead-in inside the first paragraph; a rule that does more than rule; a real numbered list when the sequence is real; a caption below the content instead of a label above it; a change of paper at the band's edge; or a running head that persists. Two moves in a section at most. A label is legitimate when it names something present: a `figcaption`, a table head, a form label, a byline, a unit after its figure.

## Pages that pretend

These are about honesty rather than looks:

- **The fake send.** A form that answers "Sent" or "You're on the list" with no request behind it invents an outcome. Until it is wired, it validates, posts nowhere and says so ("Nothing was sent; this form is not connected yet").
- **The fake product.** If the product exists (a URL, a running app, a project in the folder), show captures of it, not a drawn mock of styled divs. A built mock is right only for a product not built yet, and the hand-off names the screens to capture later.
- **Invented proof.** No made-up metric, testimonial, logo wall or case-study count. Use the user's number, a labelled placeholder, or nothing. The same few people (Priya, Marcus, Sarah J.) and companies (Acme, Northwind, Lumen) give sample data away: take names that fit the place and the trade.
- **The echo.** Say each fact (a price, a date, a count) once, where it does work, not in the hero, on every card, in the FAQ and in the footer. A section's last line should not restate its heading.
- **The stock close.** Do not end every page on an email sign-up. End on what the visitor came to do: the booking, the buy box, the download, the next date and the address.
- **Blank frames.** Many empty image boxes read as a wireframe somebody forgot to finish; set a set of people or products in type, and keep a slot or two for the real pictures. The opposite also fails: a page that is only photographs reads as a stock gallery.
- **Hidden at rest.** A reveal that sets `opacity: 0` and needs JavaScript to show it ships a blank page when the script fails. Hide only under a `.js` class, or animate from visible.
- **Drawn pictures.** An inline SVG of a loaf, a plant or a mountain in strokes reads as generated; use a photograph, the product itself, or type at scale. A chart or diagram of real data is fine.

## Never the whole page

A page that avoids every item above is not thereby good. These are floors. Spend the page on a clear brief, real content and one committed choice of look.
