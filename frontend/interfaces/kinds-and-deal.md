# Kind, copy first, and the deal

A page that keeps looking the same does so because the model picks by habit. This page replaces the habit with a procedure: classify the business, write the words, plan the screens, then take the look from a deal instead of choosing it. The idea comes from the taste-skill project (MIT, credited in `THIRD_PARTY_NOTICES.md`); the lists, scripts and wording here are Tabby's own.

Skip the deal when the user, the chat or `design.md` already fixed the look (follow that), when the project has its own design system, and for a fragment or an internal tool.

## 1. Read the brief and name the kind

Record in two lines: what is sold, to whom, and the one action the page is for; and the real material at hand (logo, screens, photos, prices, address, hours). Then name the kind. The kind decides what leads the page and what effects are allowed.

- **software** (apps, SaaS, AI, developer tools, fintech): its own interface drawn in HTML, in one window, leads. One effect allowed.
- **gaming:** key art at full width; the game's name and genre in the h1. One effect.
- **tech** (hardware): the product large, from new angles. One effect.
- **product** (other goods): photographs lead, two or more per screen. No effects, scroll scenes or loops.
- **service** (clinics, law, agencies, trades): people, rooms and the work in photographs; at most one still diagram. No effects.
- **place** (cafe, shop, gym, guesthouse): twelve to twenty photographs over a full page, flat colour, no effects. Address and hours at hand.
- **studio** (art, design, music, research): the work itself, or generative art in the palette. One effect.

Effects means a shader, a scroll scene, a pointer-driven scene or a looping background (a `film` hero counts). Anything else gets photographs, flat colour, type and a hero entrance. A kind that allows one effect gets one: a `film` hero is that effect, otherwise the dealt moment may be one. The dealt moment on product, service and place pages is never an effect.

## 2. Write the copy first

Before any markup write a fact sheet (only facts you were given or can see), then the h1, the sections' headlines and one line each. Rules:

- The h1 names the category and who it is for, or the place; the first screen carries one hard fact.
- 60 to 80 words per screen outside interface mocks. A noun in every heading. Buttons are a verb and an object ("Book a table", "Start a commission"); at most two actions in the hero.
- Nothing invented except a coined brand name; assumed prices and hours are marked on the page. No real street numbers, postcodes, coordinates, tax numbers or phone numbers in a real format.
- Run `docs/scripts/prose_check.py <page>` and the swap test in `../../tabby/references/copy-that-sounds-human.md`.

These kind rules win over the general budgets in `design-plan.md` for place and product pages, which are photograph-led (twelve to twenty photographs, two or more per screen); for the other kinds the 450-word and photo-share budgets there also hold. A `collage` or `triptych` hero counts as one composed visual.

## 3. Plan the page as screens

One line per section: its idea, its picture, its height. A section is one or two screens tall at 1440 x 900, never a stack of equal cards. Choose the photos now (`visuals-and-motion.md`). Equal left and right content edges; the same container width throughout.

## 4. Deal, do not choose

`python3 scripts/deal.py --kind <kind> [--character <c>]` prints a deal: character, direction (see `concept.md`), hero layout, a contrast-checked palette, a type pairing, a radius and one or two moments. Take the first deal. For a vague brief, run the questions in `concept.md` first (subject, audience, the character), then deal with `--character` set to the answer; the deal supplies the three directions and the user can pick another by name. Write one sentence on why its palette and character fit this subject. If they do not fit, say so and ask for a different character or deal again with `--character` set; do not quietly swap the hue or the direction, because that returns to habit (a bakery goes warm brown and italic serif). A palette the deal gave that you still think is wrong for the subject is a question for the user, not an override. The deal keeps a history file so consecutive pages differ; pass `--seed` to repeat one exactly (a seed skips the history). A character the user named is dealt as named, even when the kind rarely uses it.

Colour choices follow `../../tabby/references/color-and-character.md`; the palette in the deal comes from `scripts/palette.py`.

## 5. Build from one system

Tokens first (`:root` from the deal), then the sections. Real interface fragments, real icons from one set. Credits for photos go in one footer line, not under each picture. Hover micro-animation on every linked element (a 2 px lift on cards, a 1.02 to 1.03 zoom on photos, a drawn underline, a pressed button); the hero enters once on load; the dealt moment once. No fade-in of every section, no parallax on text, no scroll-jacking, no carousel or timed tabs, nothing that blinks, anything moving longer than 5 s has a pause control. Under reduced motion everything rests and nothing stays hidden.

## 6. Check, then stop

Run `ui-check.mjs`, `scripts/tells_check.py`, the copy check and a look at 1440, 1024, 768 and 390 px. Fix what they find. At most three rounds: a fourth means the plan is wrong, so say what is still open instead of fixing forever. A waiver (`.tabby-ui-waivers.json`) needs a reason of at least 12 characters; keep them to five or fewer, and never edit a checker to clear a finding.
