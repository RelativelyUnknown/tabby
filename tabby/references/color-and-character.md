# Colour and character

Read this before choosing colours, a style or a mood for a page, a diagram or a screen. A palette that arrives by habit (a warm accent, rounded cards, a friendly serif) is the common failure: it is competent and says nothing, and it makes every subject feel playful. Decide in this order: character, colour strategy, palette, check.

## 1. Character comes from the subject

Name the character in one line before any colour: playful, calm, serious, bold, quiet and refined, or abstract and geometric. Playful is for subjects that earn it (children, games, fun food); a lab, a bank, a studio and a security tool are not. Character sets the whole kit, not only colour:

- **Playful:** rounded forms, saturated colour, and (the one place a small overshoot on hover is allowed) a playful bounce.
- **Calm:** low chroma, soft neighbours, slow fades.
- **Serious:** high contrast, tight type, one cool accent, little ornament.
- **Bold:** huge type, two or three loud colours, hard edges and hard shadows.
- **Refined:** few elements, wide margins, a muted palette, fine type, no shadows.
- **Abstract or geometric:** form carries the idea. A visible grid, circles, squares, diagonals, fields of colour; no stock photography; the diagram or art is the visual (`frontend/scripts/compose.py`).

## 2. Colour science that decides real choices

- **Lightness does the structure; hue adds meaning.** A page works in greyscale first: squint, or desaturate a screenshot. If hierarchy disappears, colour is carrying what lightness should.
- **Work in OKLCH** (lightness, chroma, hue; `oklch()` in CSS, from Ottosson's Oklab, 2020), not HSL. In HSL two colours of equal "lightness" differ wildly in how light they look; in OKLCH equal L looks equal. Build ramps by varying L with chroma pulled down at the ends. `frontend/scripts/palette.py` does this with one hue and checks contrast; the hue shift in the next-but-two bullet is a step it does not take, so make it by hand when a ramp looks flat.
- **One accent carries colour.** The eye finds the one saturated thing (the isolation, or von Restorff, effect: from memory, not re-read). A call to action works because nothing else has its colour, not because of its hue. A second saturated colour is a decision with a job (a state, a data series), not decoration.
- **Tint the neutrals toward the accent hue** (chroma about 0.004 to 0.02), so greys belong to the palette. Pure grey next to a coloured accent looks pasted on.
- **Hue shifts with lightness.** Shadows and darks lean cool, lights lean warm, or the reverse in a deliberate scheme; a ramp with one fixed hue looks flat or sickly (yellow darkens to mud, so pull a dark yellow toward orange).
- **Contrast has two jobs.** Ink on ground 7:1 or better for body text, 4.5:1 for secondary text, 3:1 for large text and UI edges (WCAG 2.x). The newer APCA model (proposed for WCAG 3, not final) is a second opinion, not a replacement. Check the pairs the page uses, in both themes.
- **Dark mode is a new palette.** Do not invert. Raise the lightness of the accent, lower its chroma a little, keep surfaces off pure black (L about 0.15 to 0.2) and ink off pure white.
- **Colour is never the only signal.** Red-green deficiency is common in men (the usual figure is about 1 in 12; not re-checked here). Pair colour with a label, shape or position (errors, status, chart series, diagram edges).
- **Neighbours change a colour.** The same grey looks lighter on a dark field and darker on a light one (simultaneous contrast, Albers). Judge a colour against its real neighbours, not on a swatch.

## 3. Strategies, and what each says

Pick one and say why.

- **Achromatic plus one accent:** serious, technical, editorial. Hardest to get wrong.
- **Monochrome** (one hue, many lightnesses): calm, refined, abstract. Needs strong lightness steps.
- **Analogous** (hues within about 30 degrees): harmonious, natural, warm or cool as a whole. Low tension.
- **Complementary** (opposite hues): high energy and clear focus. Use one hue as the field and the other for a single accent.
- **Split-complementary:** complementary tension with less hardness.
- **Triadic:** playful, bold, geometric. Works only when two are muted and one leads.

Itten's seven contrasts are a checklist for making a palette feel designed: of hue, of light and dark, of cold and warm, of complementary, simultaneous, of saturation and of extension (how much area each colour gets: a small area of a strong colour balances a large area of a quiet one). A palette that uses two or three of them on purpose looks authored; one that uses none looks flat.

## 4. Colour and marketing, with the evidence stated

- Colours carry brand-personality associations: in Labrecque and Milne's study of logo colour, blue went with competence and red with excitement, and, from secondary summaries of it (the full paper was not read), saturated colours read as exciting or dominant while pale ones read as gentle. Treat these as hypotheses about the audience, not rules.
- The wider science is modest: a review of colour psychology (Elliot and Maier) says colour can affect feeling, thinking and behaviour, and that the field is still young, with boundary conditions and real-world effects poorly known; a well-known red-and-performance effect did not hold up in later meta-analyses. So avoid claims like "red raises conversions". Test with the actual audience.
- Meaning depends on culture and category. A bank in blue is conforming to a category cue (trust through familiarity); a bank in orange is differentiating. Decide which you are doing and say so.
- Prefer what is checkable: the accent is the only one of its kind, contrast passes, the palette fits the character, and the colour is not the only signal.

## 5. Before building

Write the colour concept in one line in `design.md` (see `frontend/interfaces/concept.md`), for example: "Serious, achromatic with one signal: deep blue-black ground, a single amber accent, because the audience reads dashboards for hours and the one thing to act on must be the only warm element." Then generate and check it:

`python3 frontend/scripts/palette.py --hue 250 --strategy complementary --mode dark --chroma calm --format design`

(`--format diagram` prints the `theme` object for the diagrams skill; exit code 2 means a pair failed contrast.)

## What Wada says about combining colour (read from the book)

From Wada's own introduction and essay in the Seigensha reissue (pages 12 to 24 of the supplied copy, read in Japanese and paraphrased here; the plates were looked at, not copied). Six volumes made in 1933 and 1934 hold 348 combinations: 120 of two colours, 120 of three, 108 of four. The book is a consultation partner, not a rulebook.

- **A composition is traditional or personal.** The traditional kind is safe and plain; the personal kind can look odd to others and still be artistically interesting. A canon is useful the way a pillar is in a building, but copying the canon is a mistake. Wada says outright that the combinations are not binding, and that someone with enough experience can break them.
- **Harmony comes from modulation, or from opposed tones.** Same-tone (同色調) harmony moves gradually inside one tonality; different-tone (異色調) harmony finds a balance between tones that oppose. He tabulates both by hue, chroma and lightness: for each, a light, a dark, a pale and a deep version, plus a "pan" version that allows any of them. Same-tone is easy and safe for clothes, interiors and furniture; different-tone is harder, and more interesting when it works.
- **Same tone does not mean the same hue.** His Japanese-dress example: a sky-blue haori, a greenish-blue kimono and a yellowish-green accent hold together because their lightness and chroma move in steps, not because the hue repeats.
- **Colour has warmth and quality.** Red, orange and yellow are warm and blue and green cool, but each family has steps: a green can lean warm and another cool. Colour is also transparent or opaque depending on the medium (diluted with water it turns transparent; with white, opaque).
- **The ground changes the colour.** The same dye on silk, cotton and hemp looks different, and different dyes on different cloths differ more. For a page: the same hex on a photo, a flat fill and a gradient does not read the same.
- **Quantity matters more than the swatch.** All his plates show equal areas, and he says real designs almost never do. Test a combination in the proportions it will have (in his kimono example the collar is tiny, the garment and overcoat take most of it, the sash next), by cutting paper to size and laying it over the swatches. A colour looks paler and weaker over a large area than it does as a small chip, so judge a full-bleed background at full size.
- **The four-colour plates have a structure.** The upper and lower colours form one relation, the left and right of the middle row another, so the four read as one arrangement and not as four separate picks.

Use: choose a tonal family first (same-tone or different-tone, light, dark, pale or deep), then assign proportions (one dominant, one secondary, one small), then check them at real size and on the real ground. `scripts/palette.py --strategy` gives the hue relations; `--mode` and `--chroma` the tone. The 348 combinations are in `frontend/assets/wada/combinations.json` (159 colours with names, approximate hex and CMYK; MIT-licensed conversion by Matt DesLauriers of Wada's data, see `THIRD_PARTY_NOTICES.md`). Colours are in plate order (left to right, or top, middle-left, middle-right, bottom for four). Look them up with `python3 frontend/scripts/wada.py show 122`, by feel (`find --feel calm --size 3`; groups: playful-vivid, bold-contrast, elegant-dark, soft-pastel, calm, warm-earthy, fresh, accent-led, vintage-muted), by trait (`--temp`, `--light`, `--energy`, `--contrast`) or by colour (`--near "#E8325D"`); `groups --ids` lists the plates in each group and `--format colors` prints bare hex for `compose.py --colors`. The feel groups are Tabby's heuristic from lightness, chroma and hue, not Wada's; check a result by eye. Hex is converted from print ink, so it is a starting point: run the pair through `scripts/palette.py` for contrast and tinted neutrals before using it. 

Palettes from artworks, by period: `python3 frontend/scripts/periods.py find --era impressionist --feel calm` (eras: ancient, medieval, early-modern, long-19th, impressionist, modern; same feel groups and traits as the Wada lookup; `show met:Monet`; `--near HEX`; `--format colors`). Data is `frontend/assets/periods/palettes.json`: 56 MetBrewer palettes (CC0), each from a named work in the Metropolitan Museum with its year and culture, and 128 lisa palettes (MIT) by artist name only, so no era. Colours were sampled from images by the package authors, so they are approximate. The era buckets and feel groups are Tabby's own. A period palette is a mood reference: take a few of its colours, set proportions as above, and check contrast with `palette.py`. 

Order and hex: the colour-to-position order was matched from the scanned plates and checked by eye on plates 1 to 40, nine four-colour plates and the 21 least certain (plate 337 was corrected from its printed caption); the other plates rely on a colour match with a wide margin, not on a second reading. Not read: the colour-table half of the book and any text beyond Wada's introduction, essay and the editor's note.

## 6. Where this comes from

- Labrecque and Milne, "Exciting red and competent blue: the importance of color in marketing", Journal of the Academy of Marketing Science 40(5), 711 to 727 (doi 10.1007/s11747-010-0245-y). Read through abstracts and secondary summaries, not the full paper.
- Elliot and Maier, "Color psychology: effects of perceiving color on psychological functioning in humans", Annual Review of Psychology 65 (doi 10.1146/annurev-psych-010213-115035). Read as an abstract; the red-and-test-performance critique comes from later meta-analyses reported in search results.
- Ottosson, Oklab (2020), adopted in CSS Color 4 as `oklab()` and `oklch()` (MDN, W3C).
- Itten, *The Art of Color*, and Albers, *Interaction of Color*, from memory; neither was re-read for this page.
- The 1-in-12 figure is a commonly quoted prevalence, not re-checked. The isolation (von Restorff) effect is from memory.
