# Visuals and motion

A page with only text blocks and flat cards looks unfinished. Most modern pages have a mark, at least one real visual and a little motion. This page says what to add and where it comes from, without inventing anything.

## A mark

Every public page gets a logo. If the project has one (`logo.*`, `favicon`, the README header), use it. If not, make a simple one: an inline SVG monogram or a wordmark set in the display face, in the accent, sized for a 24 px header and a 16 px favicon. Say it is a placeholder mark. Never draw a real company's logo, and no "trusted by" row of made-up customers.

Also: a favicon (`<link rel="icon" href="favicon.svg">`) and, for a public page, a social image (`og:image`, 1200 x 630).

## A visual that belongs to the subject

Each page section that makes a claim shows it. Pick, in this order:

1. **The product itself.** A screenshot of the real UI (`../assets/interfaces/shoot.mjs` makes one at 390, 768 and 1280 px), in a plain frame, cropped to the part that matters. For a page that is not built yet, a drawn mock of one screen in HTML and CSS, marked as a mock.
2. **A diagram or chart** from the `diagrams` skill in the same look (it reads `design.md`).
3. **An inline SVG illustration** you draw: a few shapes in the palette, one idea, no people, no stock-style blobs. Simple geometric shapes tied to the subject (jars and shelves for Pantry) beat a generic abstract.
4. **Icons** from one set (Tabler, MIT), one stroke width, 20 to 24 px, next to a heading or a list item; not in coloured circles on every card.
5. **A photograph** only when the user supplies one or says to use a licensed source (Unsplash and Pexels licences allow use without attribution; check each image's page). Never hot-link; save it, compress it, give it `width`, `height`, `alt` and `loading="lazy"` below the fold.

A hero has one visual, not a gradient behind text. If you have none of the above, say so in the reply and leave a labelled placeholder box of the right size. Do not ship a text-only hero and call it minimal.

Every image has `alt` (or `alt=""` when decorative), a set width and height so the layout does not jump, and a dark-mode check (a screenshot with a white background on a dark page is a flaw).

## Motion that is felt, not watched

Subtle motion is part of the design, and a page with none feels dead. Use these, and only these, unless the brief asks for more:

- **Hover and press** on every control: 150 to 200 ms, `transform` and `opacity` or colour, ease-out. A button lifts 1 to 2 px or darkens; a linked card lifts 2 px; a photo zooms 1.02 to 1.03; a link underline slides in; a card's border or shadow eases.
- **Focus** rings fade in (100 ms) and are never removed.
- **Entrance** of the hero once on load, and of one or two groups lower down (the product visual, the feature list), not every section: opacity 0 to 1 and an 8 to 16 px rise, 300 to 500 ms, ease-out, staggered 40 to 80 ms across siblings. Use one `IntersectionObserver` and a `.reveal` class; the content is visible without JavaScript. A fade on every section is the failure `refuse.md` lists.
- **State changes** (accordion, tab, menu, toast, loading skeleton) transition their change; they never snap.
- **One signature moment** at most: a number that counts up once, a line that draws, a screenshot that slides in. Not several.

Rules: things that move (an entrance, a lift) animate `transform` and `opacity` only, and colour, border or shadow may ease on hover; never `transition: all`; nothing loops except a spinner while loading; everything under `@media (prefers-reduced-motion: reduce)` becomes instant and still. A scroll effect must not block reading or move text while it is being read.

```css
.js .reveal { opacity: 0; transform: translateY(12px); transition: opacity .4s ease-out, transform .4s ease-out; transition-delay: calc(var(--i, 0) * 70ms); }
.js .reveal.in { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) { .js .reveal { opacity: 1; transform: none; transition: none; } }
```

```js
document.documentElement.classList.add("js");  // the hidden state exists only when this runs
const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && (e.target.classList.add("in"), io.unobserve(e.target))), { threshold: 0.15 });
document.querySelectorAll(".reveal").forEach((el, i) => { el.style.setProperty("--i", i % 4); io.observe(el); });
```

Server-rendered or Streamlit, Gradio and Dash apps: use the framework's own transitions and a few lines of CSS; do not add an animation library for hover states.

## Check

`python3 scripts/tells_check.py <page>` warns when a full page has no image, SVG or icon, or no transition or animation at all. A warning is a decision to defend: a data table or an admin form may need neither.
