# Find the concept

Run this before [design-plan.md](design-plan.md) when the request leaves the look open ("a page for our tool"). Skip it when the brief already says who, what and the mood, or when the project has a `design.md`: follow that. How to ask is in `../../tabby/references/ask.md`; the method below is what works in an interview, not a script.

## 1. Interview, do not interrogate

The aim is a shared picture of subject, audience, the one job and the feeling the page should give, reached with the fewest questions.

- **Explore first.** Read what the project already says (logo colours, README tone, existing templates, the UI stack, the data it shows). A question the repo answers wastes the user's attention.
- **Assert the likeliest reading and let the user correct it.** "This looks like an internal tool for ops people who scan tables all day; shout if not" gets a faster, truer answer than "who is your audience?".
- **Ask only what would change the result, a few at a time,** each with your recommended answer and the reason you lean that way. After the answers, ask again only if something material is still open.
- **Do not name a visual direction before the user has answered.** A named direction anchors the answer and the page converges on it. Ask about the subject and the feeling; propose directions after.
- **Ask what would make it feel wrong.** The failure the user can name ("too playful for a tax tool", "looks like every dashboard") shapes the look more than a list of adjectives.

Questions worth asking, as examples of the kind (pick the ones this subject leaves open, add the ones it raises that are not here):

- How do readers use it: scan for a number, or read and compare? (sets density)
- What does the data look like: a few figures, or tables? (sets type and layout)
- **How much should the page itself show off?** Get out of the way (a form people want to finish and leave), a few memorable moments, or the layout is the point. Recommend from the subject and audience. Many real subjects want the quiet end, and a quiet page is right for them: never push a boring subject toward spectacle. When the user wants more, propose one layout idea drawn from the subject's own artefact (a route for a filing, a ticket stub for an event, a ledger for accounts) and let them accept, change or drop it. A user who says "make it fun" gets this question, not a guess.

When the project also has a backend, include the **unspoken needs** step from `../../tabby/references/unspoken-needs.md` in the same message: things this product needs that nobody has said, each with its reason, for the user to strike.

## 2. Character first, then directions

Decide the **temperament** the visitor should feel before any colour or type, because it sets both. Say it in your own words, derived from the subject, and say what it means for form: contrast, density, corner shape, motion, how much colour. Words people use for this include playful, calm, serious, bold, refined, abstract or geometric; they are examples, not a closed set, and a subject can sit between them. A temperament you cannot justify from the subject is a habit, and the habit to watch for is drifting toward friendly and warm whatever the subject. Colour follows `../../tabby/references/color-and-character.md` and `scripts/palette.py`.

Then propose a few directions that fit, in one message: a name, a one-line preview of palette, type pair and radius, your recommendation and the reason from the subject. The user answers by name, "recommended", or "none of these". Directions are examples of how a coherent system is built, to adapt or discard; if every project picks one of these it becomes the next default. Values marked (s) come from a published system; the rest are unsourced starting points.

Sourced systems worth studying for how a whole is made:

- **Dense ops tool** (s: IBM Carbon, GitHub Primer): 14 px base, spacing 2, 4, 8, 12, 16, 24, 32 px, radius 3/6/12 px, neutral ground, one signal colour, a mono face for IDs and figures. For admin, monitoring, logs.
- **Editorial** (s: Tufte CSS): 15 px root, line-height 2rem, a 55% text column, near-white ground `#fffff8`, ink `#111`; serif display over a text sans, hairline rules, no shadows. For reports and long reading.
- **Public-service plain** (s: GOV.UK Design System): 19/25 body, 5 px spacing steps, blue `#1d70b8`, ink `#0b0c0c`, focus `#ffdd00`. Take the values, not the identity or its typeface. For forms and services many people must use.

Other families exist (Swiss grid, constructivist geometry, colour field, blueprint, art deco, quiet minimal, neo-brutalist, retro terminal, warm paper). Describe one the way these are described, from the subject, when it fits; `scripts/deal.py` has working values for several. Check a font's licence page before bundling; system stacks need no bundling. Self-host with Fontsource, not a runtime CDN call.

## 3. Write the concept down

Save the pick and its reason in `design.md` at the repository root, small enough to read in a glance:

```markdown
---
colors: {surface: "#FFFFFF", ink: "#14171F", label: "#5B6270", accent: "#2F5BEA", on-accent: "#FFFFFF"}
fonts: {display: "Source Serif 4", text: "Inter", mono: "JetBrains Mono"}
radius: 4px
spacing: 4px
---
Subject, audience, job: one line each.
Direction: dense ops tool, because ops read tables all day.
Do not: gradients, icon cards, a second accent.
```

`scripts/tells_check.py design.md` reads the `colors` line and checks text pairs against 4.5:1. Diagrams for the same project read this file too (`diagrams/style.md`), so a chart or architecture picture added later matches. Then continue into [design-plan.md](design-plan.md).

## 4. Cheap personality per stack

Key names below were checked against each project's docs.

- **Streamlit** (`.streamlit/config.toml`): `[theme]` with `base`, `primaryColor`, `backgroundColor`, `secondaryBackgroundColor`, `textColor`, `linkColor`, `borderColor`, `font`, `headingFont`, `codeFont`, `baseFontSize`, `baseRadius`; a `[theme.sidebar]` table overrides the sidebar.
- **Gradio:** `gr.themes.Soft(primary_hue="emerald", neutral_hue="slate", radius_size="sm", font=[gr.themes.GoogleFont("Inter"), "system-ui"])`, then `.set(...)` for single variables.
- **Dash:** `dash.Dash(external_stylesheets=[dbc.themes.FLATLY])`; dash-bootstrap-components ships 26 Bootswatch themes (Bootswatch is MIT). Which theme fits which direction is untested.
- **MkDocs Material:** `theme.font.text` and `theme.font.code`, `palette.scheme`, `palette.primary`; CSS variables `--md-text-font`, `--md-code-font`, `--md-primary-fg-color`.
- **Sphinx Furo:** `html_theme_options = {"light_css_variables": {"color-brand-primary": "#1d70b8", "font-stack": "system-ui, sans-serif"}, "dark_css_variables": {...}}`; a misspelled key is ignored silently.
- **Server-rendered Jinja:** one classless stylesheet (Pico, Water.css, Simple.css, Tufte CSS, all MIT; Pico is archived but works) plus a short `:root` override. For Pico set `--pico-font-family`, `--pico-border-radius`, `--pico-primary`, and repeat colour overrides for light, auto-dark and forced-dark.
- **Token sets:** Open Props (MIT) gives size and type scales and system-font stacks with nothing to bundle; Radix Colors (MIT) gives accessible palettes.

## 5. Variants

After the concept is confirmed, offer to vary one axis (palette, density or type) and keep the rest fixed, so the user can compare; several full pages cost more than they show.
