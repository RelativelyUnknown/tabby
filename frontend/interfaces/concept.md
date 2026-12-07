# Find the concept

Run this before [design-plan.md](design-plan.md) when the request is vague ("make a dashboard", "a page for our tool"). Skip it when the brief already says who, what and the mood, or when the project has a `design.md`: follow that. The asking rules are in `../../tabby/references/ask.md`.

## 1. Propose, then ask at most three questions

Infer from the project (logo colours, README tone, existing templates, the UI stack) and state subject, audience and the one job in a line each. Then ask only what is still open, each with a recommended answer:

- How do readers use it: scan for a number, or read and compare? (sets density)
- Data shape: a few figures, or tables? (sets type and layout)
- Mood as a forced choice (calm or energetic, dense or airy, serious or playful), and one thing that would feel wrong.

## 2. Offer three directions

Pick three from the table that fit the subject, in one message: name, a one-line preview of palette, type pair and radius, and your recommendation with a reason from the subject. The user answers by name, "recommended", or "none of these". These are starting points to adapt, not a catalogue: if every project picks one of them they become the next default, so the reason must come from this subject.

| Direction | Concrete values | Fits |
| --- | --- | --- |
| Dense ops tool | 13 to 14 px base, 1 px borders, tabular numerals, mono for IDs, 2 to 4 px radius, dark or light neutral with one signal colour | admin, monitoring, logs |
| Editorial | serif display over a text sans, 60 to 75 character measure, hairline rules, no shadows | reports, long reading |
| Swiss | grotesque sans, strict grid, white and black plus one red, no radius | docs, data reports |
| Soft minimal | 12 to 16 px radius, low shadows, rounded sans, generous space; watch contrast | consumer tools |
| Neo-brutalist | 2 to 3 px black borders, hard offset shadows, flat saturated fills; poor for dense data | playful internal tools |
| Retro terminal | mono throughout, dark ground, green or amber, no images | developer tools, logs |
| Warm paper | cream, ink, serif body, muted accent; a listed AI default, so needs a reason from the brief | reading apps |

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

`scripts/tells_check.py design.md` reads the `colors` line and checks text pairs against 4.5:1. Then continue into [design-plan.md](design-plan.md).

## 4. Cheap personality per stack

Server-rendered Jinja: one classless stylesheet (Pico, Water.css, Simple.css, Tufte CSS are MIT; Pico is archived but works) plus a short `:root` override of the tokens. Streamlit: the `[theme]` table in `config.toml`. Gradio: a built-in theme with hue, radius and font arguments. Dash: a Bootswatch theme through dash-bootstrap-components. MkDocs Material and Furo: brand colour and font variables. Check each font's licence before bundling; prefer system fonts or self-hosted open-licence fonts over a runtime CDN call.

## 5. Variants

After the concept is confirmed, offer to vary one axis (palette, density or type) and keep the rest fixed. Do not generate three full pages.
