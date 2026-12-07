# Find the concept

Run this before [design-plan.md](design-plan.md) when the request is vague ("make a dashboard", "a page for our tool"). Skip it when the brief already says who, what and the mood, or when the project has a `design.md`: follow that. The asking rules are in `../../tabby/references/ask.md`.

## 1. Propose, then ask at most three questions

Infer from the project (logo colours, README tone, existing templates, the UI stack) and state subject, audience and the one job in a line each. Then ask only what is still open, each with a recommended answer:

- How do readers use it: scan for a number, or read and compare? (sets density)
- Data shape: a few figures, or tables? (sets type and layout)
- Mood as a forced choice (calm or energetic, dense or airy, serious or playful), and one thing that would feel wrong.

## 2. Offer three directions

Pick three from the table that fit the subject, in one message: name, a one-line preview of palette, type pair and radius, and your recommendation with a reason from the subject. The user answers by name, "recommended", or "none of these". These are starting points to adapt: if every project picks one of them they become the next default, so the reason must come from this subject. Values marked (s) come from a published design system; the rest are this package's own starting points, unsourced.

| Direction | Concrete values | Fonts (OFL-1.1 unless noted) | Fits |
| --- | --- | --- | --- |
| Dense ops tool | 14 px base, 14/18 body, spacing 2, 4, 8, 12, 16, 24, 32 px (s: IBM Carbon productive set); radius 3/6/12 px, borders 1/2/4 px (s: GitHub Primer); neutral ground, one signal colour | Inter or system-ui; IBM Plex Mono or JetBrains Mono for IDs and figures | admin, monitoring, logs |
| Editorial | 15 px root, line-height 2rem, 55% text column, background `#fffff8`, ink `#111`, dark `#151515` / `#ddd` (s: Tufte CSS); serif display over a text sans, hairline rules, no shadows | Source Serif 4 or Newsreader over Public Sans or DM Sans; ET Book is MIT | reports, long reading |
| Public-service plain | scale 19/25 body, 16/20 small, 24/30, 27/30, 36/40, 48/50 px; spacing in 5 px steps; blue `#1d70b8`, ink `#0b0c0c`, grey `#f3f3f3`, focus `#ffdd00` (s: GOV.UK Design System; take the values, not the identity or the New Transport font) | system-ui or Public Sans | forms, services, anything many people must use |
| Swiss | grotesque sans, strict grid, flush left ragged right, white and black plus one red, no radius (qualitative) | Space Grotesk or Inter | docs, data reports |
| Soft minimal | 12 to 16 px radius, low shadows, rounded sans, generous space; watch contrast (unsourced) | DM Sans or Public Sans | consumer tools |
| Neo-brutalist | 2 to 5 px black borders, hard shadows of 4 or 6 px with zero blur, flat saturated fills; community convention, poor for dense data | Space Grotesk, JetBrains Mono | playful internal tools |
| Retro terminal | mono throughout, dark ground, green or amber, no images (unsourced) | JetBrains Mono or IBM Plex Mono | developer tools, logs |
| Warm paper | cream, ink, serif body, muted accent; a listed AI default, so it needs a reason from the brief | Fraunces or Source Serif 4 | reading apps |

Check a font's licence page before bundling; system stacks need no bundling. Self-host with Fontsource, not a runtime CDN call.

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

After the concept is confirmed, offer to vary one axis (palette, density or type) and keep the rest fixed. Do not generate three full pages.
