# Visual style

One quiet look for every picture, so a set of them reads as one. White ground, soft zones, tonal role fills, one accent. Depth comes from tone, not from outlines or shadows. Tokens below are the single source; `assets/diagram/make.mjs` and the animation templates read the same values. Choosing and checking a diagram: [choosing.md](choosing.md). Connector geometry: [connectors-and-icons.md](connectors-and-icons.md). Motion: [../animation/motion.md](../animation/motion.md).

## Build it, do not hand-place it

Write a small JSON spec (nodes, edges, optional zones) and run `node assets/diagram/make.mjs spec.json out.svg`. The builder applies the tokens, the 4 px grid, icons, connector routing and label pills, and writes light and dark into one SVG. Hand-drawn SVG is for a type the builder does not cover (a sequence diagram); it follows the same tokens and the contract at the end of this page.

## Where the look comes from

Take the first that exists; a higher one wins over a lower one where they disagree.

1. **The chat.** Colours, fonts or a style the user named in this conversation, including one agreed for a page earlier ("dark, terracotta accent, serif headings"). Map it to `theme` (`accent`, `surface`, `ink`, `font`) and keep it for every later picture in the chat without being asked again. A name with no values ("Swiss", "GOV.UK-like") takes its row below.
2. **`design.md`** (next section).
3. **The repo's own tokens.** CSS custom properties (`--accent`, `--bg`), Tailwind `theme.extend.colors`, `.streamlit/config.toml`, a docs-site theme. Read the colours and font, nothing else.
4. **A frontend direction** already picked (the table further down).
5. **The default tokens.**

A picture that goes on a page takes that page's look, so read the page's `--accent`, `--surface` and `--ink` and pass them as `theme` before the first build; the blue default is for a picture with no page. A static picture and its animation share one spec for the layout and `theme`, and sit at the same size and left edge. `tells_check.py` warns when an embedded SVG's accent differs from the page's.

Say which source applied. When a source gives only some keys (an accent but no surface), the builder keeps defaults for the rest. When a colour fails a contrast pair in `check.py`, say so and offer the nearest passing shade; do not change the brand colour silently.

## design.md

If `design.md` (or `DESIGN.md`) exists at the repository root, read it first and map it. Say in the report what was applied and what was not.

| design.md says | Spec `theme` key | What happens |
| --- | --- | --- |
| Primary or brand colour | `accent` | The focal tint is 12% of it over the surface. A readable `accent-text` is derived, mixed toward the ink until it reaches 4.5:1. |
| Background or surface | `surface` | Zone, node, hairline and tile fills are derived from the ink over it. One brand set gives one theme: there is no automatic dark variant. |
| Text colour | `ink` | Label (71%), line (52%), icon ink (78%) and hairline (14%) are derived from it. |
| Fonts | `font` | The design.md sans family goes first in the stack. It must be installed or loaded, or the fallback shows. |
| Corner radius ("square", "no rounded corners", "radius 0", "pill") | `radius` | Node, zone, label-pill and button corners; 0 also squares the connector elbows. |
| Border or outline weight and colour ("2px solid ink") | `border`, `borderColor` | Outline width in px for nodes and zones (pills get half); `"borderColor":"ink"` draws them in ink and not the soft hairline. |
| "No icons", "words only" | `icons: false` | No icon tile and no glyph; the node is text only. Do not leave placeholder tiles. |
| Labels in a monospace or technical face ("labels in mono") | `labels: "mono"`, `mono` | Roles, label pills and zone labels use the monospace family (`mono` names it). |
| A serif or other heading face | `font` | A serif name (Georgia, Garamond, Fraunces...) falls back to serif, not sans. |
| "No shadows", "no gradients", "no glow" | nothing to set | The builder draws none, so this holds already. |
| Spacing, stage size, motion curves | not applied | Say so; do not promise them. |

Read the whole file, the prose rules as well as the front-matter colours: a line such as "corners are square" or "no icons" is a rule for pictures too. Map every rule that has a key; for one that has none, say so in the report and, if it matters, hand-draw the picture so it obeys the rule (`check.py` still applies).

Ask once only if the file does not say which colour is the accent. Always run `check.py` after mapping: a brand colour that fails a contrast pair is reported there, and the answer is to say so, not to hide it.

## A look from the frontend directions

A picture that sits in a page, README or deck takes that project's look. Order: `design.md` (above); else the direction the frontend skill already picked (`frontend/interfaces/concept.md`, "Offer three directions"); else, when the user cares how it looks and no look exists, name up to three of the rows below in one message with a recommendation and a reason from the subject. A user who gives no look gets the default tokens, not a question.

| Direction | `theme` | Basis |
| --- | --- | --- |
| Public-service plain | `{"accent":"#1d70b8","surface":"#FFFFFF","ink":"#0b0c0c"}` | GOV.UK values (colours only, not the identity) |
| Editorial | `{"accent":"#8C2F1B","surface":"#fffff8","ink":"#111111","font":"Source Serif 4"}` | Tufte CSS ground and ink; the accent is a suggestion |
| Swiss | `{"accent":"#D4001A","surface":"#FFFFFF","ink":"#000000","font":"Space Grotesk"}` | white, black and one red; the red is a suggestion |
| Retro terminal | `{"accent":"#39D353","surface":"#0D1410","ink":"#D7E8DC","font":"JetBrains Mono"}` | unsourced suggestion |

Each row built and passed `check.py` on one three-node state picture. Run `check.py` on yours: a look that fails a contrast pair is reported, not hidden. Radius, border weight and icons carry over only from a `design.md` through the `theme` shape keys above; a direction in this table sets colours and font, so say that. A font must be installed or the fallback shows.

## Tokens

| Token | Light | Dark | Used for |
| --- | --- | --- | --- |
| `surface` | `#FFFFFF` | `#0E1016` | the canvas |
| `zone` | `#F5F6F9` | `#151824` | a container that groups nodes |
| `node` | `#FFFFFF` | `#171B28` | an ordinary node |
| `hair` | `#DADEE6` | `#2A3042` | node outline, secondary label outline |
| `ink` | `#14171F` | `#F1F3F8` | title, names |
| `label` | `#5B6270` | `#9BA3B4` | subtitle, role text, secondary labels |
| `accent` | `#2F5BEA` | `#7C9BFF` | the focal node, the main flow |
| `accent-text` | `#2F5BEA` | `#7C9BFF` | accent used as text (4.5:1 on the surface) |
| `accent-tint` | `#E8EEFF` | `#1C2547` | the focal node's fill |
| `tile`, `tile-ink` | `#EEF0F5`, `#3A4152` | `#20263A`, `#C7CEDF` | the icon tile and its icon |
| `line` | `#7A8294` | `#6A748C` | secondary and optional connectors (3:1 on the zone) |
| `on-accent` | `#FFFFFF` | `#0E1016` | an icon on the accent tile |

`check.py` tests the pairs that matter, in both themes. Light `label` on `zone` is 5.7:1 and `line` on `zone` 3.6:1; the limits are 4.5:1 and 3:1.

## Roles

One meaning for each treatment, in every diagram type:

| Role | Treatment |
| --- | --- |
| Focal (one, at most two) | `accent-tint` fill, `accent` outline, solid accent icon tile. The thing the reader must see first. |
| Ordinary node | `node` fill, `hair` outline, `tile` icon tile |
| Main flow | `accent`, 2.5 px, solid, one continuous route |
| Secondary connection | `line`, 1.75 px, solid |
| Optional, retry, build-time | `line`, 1.5 px, dashed |
| Group | a `zone` container with an uppercase label at its top left; no outline |

One accent only. A second saturated colour means the picture is doing too much. Never use the accent on more than two nodes.

## Type

- **Inter** for the title (28 px, 650, tracking -0.4), node names (15 px, 650), subtitle (15 px) and role text (11.5 px). Sentence case; the title is left aligned with one subtitle line under it.
- **JetBrains Mono** only for technical values: ports, paths, commands, column names and types. Not for ordinary role text.
- Connector labels are uppercase, 10.5 px, 600, tracking 0.5, in a pill that sits on the line. Nothing is below 10 px.

## Shape and space

- 4 px grid for every node origin, width, height and gap. Radius 24 on a zone, 14 on a node, 10 on a tile, fully round on a pill.
- A node is an icon tile (40 px) plus a name and, at most, one short lowercase role (`http server`, `job table`). A table node (entity, schema) is a header and mono rows.
- Gap between nodes on a row: at least the label pill's width plus 40 px (104 px for `ENQUEUE`), so the pill clears both boxes and the arrowhead. `check.py` fails a label closer than 16 px to its arrowhead.
- The canvas is fitted to the content with a 40 px margin unless width and height are given. Content that leaves a third of the canvas empty is on the wrong canvas.
- No gradients, no shadows, no glow, no decorative background pattern.

## Contract for a hand-drawn SVG

So that `check.py` can read it: `role="img"` and `aria-labelledby` pointing at a `<title>` (first child, the subject, under 60 characters) and a `<desc>` (one sentence about the content, not the geometry); a `<g data-node="id">` with a `<rect data-box>` per node; `<path data-edge="a>b">` per connector, right angles only; `<g data-pill="a>b">` per label. Colours and fonts come from the custom properties in `make.mjs`; set a text colour with a class, because the CSS rule beats a `fill` attribute.

## Checklist

1. Can it be understood with no narration and no legend?
2. Is there one focal node, and is it the one the reader must see first?
3. Do colours mean the same thing as in every other picture in the set?
4. `python3 assets/diagram/check.py out.svg` exits 0.
5. Rendered in light and dark and looked at, at the size it will be shown (`assets/diagram/render.mjs`).
