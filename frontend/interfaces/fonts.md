# Fonts

One display face and one body face, or one family for both. An optional third carries exactly one role (a wordmark, a headline figure, code). Weights: three at most across the page, picked as extremes (400 beside 700). Free faces only, unless the user has confirmed a licence. Adapted from the Hallmark fonts guide (MIT) and the ui-ux-pro-max pairing data (MIT); see `THIRD_PARTY_NOTICES.md`.

## Choose

1. Name the character first (`design-plan.md`), then the class of face it calls for, then two or three faces from that class, and decide on the real headline set in each. A face's reputation or a subject association is not a reason.
2. For a product type, start from the pairings: `python3 frontend/scripts/ui_lookup.py fonts "legal formal"` (74 pairings, each with mood, use and licence). They are starting points; check the pair on the real copy.
3. Inter, Roboto, Open Sans, Poppins and the system font are fine when someone chose them for the project. Reached for by reflex they read as unchosen: say why in the plan, or pick for the character. A project's existing font stays.

## Recognising the style

Name a face's style before pairing it. Following Matej Latin's *Better Web Typography for a Better Web* (chapter 3, excerpted at betterwebtype.com; ideas only, in Tabby's words), with Google Fonts examples whose licences were checked:

| Style | Traits | Use | Google Fonts examples |
| --- | --- | --- | --- |
| Old style (15th century on) | low stroke contrast, angled head serifs, bracketed serifs, small x-height | long text; warm, familiar | EB Garamond, Crimson Pro, Libre Caslon Text |
| Transitional (18th century) | clearly higher contrast, vertical stress, still bracketed | text and headings | Libre Baskerville, Baskervville |
| Didone (late 18th century) | abrupt thick and thin strokes, ball terminals, hair-thin unbracketed serifs | large display sizes | Bodoni Moda, Playfair Display |
| Slab (early 19th century) | almost no stroke contrast, heavy unbracketed serifs | headings and advertising; scaled down only in modern designs made for it | Roboto Slab (Apache-2.0), Zilla Slab, Bitter |
| Grotesque (19th century) | some contrast, a two-storey `g` with bowl and loop, squared feel | headings, interface text | Libre Franklin |
| Neo-grotesque (mid 20th century) | less contrast, single-bowl `g`, neutral | interface text; neutral voice | Inter |
| Geometric (1920s) | near-circular `o`, single-storey `a`, minimal contrast | short headings; poor for long text | Jost, Poppins, Outfit |
| Humanist (early 20th century) | calligraphic influence, low to moderate contrast | text at any size | Source Sans 3, Lato, Open Sans, Fira Sans |

Rules the source gives: choosing by popularity alone gives overused, bland pages; knowing the history of two styles tells you which pair (contrast in style is easier to judge than a pairing by name); a slab is for large sizes; an old style suits long reading. The book also sells a free two-sided cheat sheet of these styles. Treat the claims as the author's, not checked against other sources.

## Faces by class (all on Google Fonts under the SIL Open Font License; checked against the Google Fonts licence snapshot)

| Class | Faces |
| --- | --- |
| Roman serif | EB Garamond, Cardo, Castoro, Piazzolla, Alegreya, Marcellus |
| High-contrast serif | Gloock, Libre Bodoni, Abril Fatface, Rozha One, Besley |
| Slab serif | Arvo, Hepta Slab, Domine, Alfa Slab One |
| Grotesk and neutral sans | Rethink Sans, Reddit Sans, Albert Sans, Hanken Grotesk, Figtree, Public Sans, Manrope |
| Geometric sans | Lexend, League Spartan, Afacad |
| Condensed and heavy | Teko, Antonio, Tektur, Michroma |
| Mono as display (only when mono is the point) | Space Mono, Fragment Mono, Red Hat Mono, Spline Sans Mono |
| Pixel | Press Start 2P, VT323, Pixelify Sans, Tiny5 |
| Handwritten | Shantell Sans, Caveat |
| Body serif | Newsreader, Source Serif 4, Literata, Spectral, Crimson Pro |
| Mono for code and figures | JetBrains Mono, IBM Plex Mono, DM Mono, Geist Mono |

Another source, Fontshare (free for commercial use), carries faces like General Sans, Satoshi and Gambetta; read its licence for the project. A paid foundry face only after the user confirms the licence. Scripts other than Latin: `scripts-and-languages.md`.

## Wordmark

The name in the nav and footer may take a different face from the body (the one role of the third family), set at weight 600 with slightly tighter tracking. A wordmark that is only the body face at 600 reads as the unbranded default. Collapse to one family when the body voice is the brand (a letter, a long document).

## Load

- Self-host the font files from the project's static folder (the OFL allows it) rather than a CDN link: it removes a third-party request, which matters for privacy rules that treat a visitor's IP address as personal data. Check the project's own policy.
- One `@font-face` per file, `font-display: swap`, a fallback sized to match (`size-adjust`, `ascent-override`, `descent-override`, `line-gap-override`), only the weights the page uses, `font-synthesis: none`, and the italic loaded if a heading uses it. A variable font loads once for every weight.
- `preconnect` first when a CDN is used anyway; keep one `<link>` per source.

## Where to find and buy, and where to learn

From Typewolf's resource collection (https://www.typewolf.com/resources, read; a curated list by Jeremiah Shoaf, links only):

- **Free:** Google Fonts (OFL, self-hostable), Fontshare. **Paid or subscription:** Adobe Fonts (included with Creative Cloud, hosted), MyFonts (buy web fonts and self-host with a kit), FontShop, Fonts.com, Cloud.typography (Hoefler & Co.), Type Network (independent foundries), Fontstand (rent monthly, own after 12 months). Check that the licence covers web use and the page-view count of the project before buying; a licence for desktop use is not one for the web.
- **Foundries worth browsing for a custom run:** Klim, Colophon, Commercial Type, Grilli Type, Dinamo, Production Type, Lineto, Typotheque, Hoefler & Co., Optimo, Dalton Maag and others (a paid face only after the user confirms the licence).
- **Check a font's real-world use:** Fonts in Use, Typewolf, and font-identification tools (WhatTheFont, Identifont) when matching a reference.
- **Foundries, more:** Fatype, Fort Foundry, Frere-Jones Type, Good Type Foundry, House Industries, Indian Type Foundry, Milieu Grotesque, Monokrom, Or Type, Schick Toikka, Sharp Type, Swiss Typefaces, TIGHTYPE, TypeTogether, Village, Bold Monday, Briefcase, Bureau Brut, Camelot, Emigre, Fontfont, Process, Revolver and The League of Moveable Type (open source). Typewolf's post on independent foundries Monotype does not own is the longer list.
- **Inspiration and reading:** Typewolf, Fonts in Use, Typographica, I Love Typography, Typeworship, Grain Edit (1950s–70s design), The Dieline (packaging), Typeverything and Friends of Type (lettering), TypeDrawers and Typography.Guru (forums, with an identification board). Tools: Kern Type (practice kerning), Wordmark.it and Type Zebra (preview installed fonts). Organisations: Type Directors Club, ATypI, Society of Typographic Aficionados.
- **Learn:** Professional Web Typography (a free online book), *The Elements of Typographic Style* (Bringhurst), *On Web Typography* (Jason Santa Maria), *Thinking with Type* (Lupton), *Stop Stealing Sheep* (Spiekermann), *The Anatomy of Type* (Coles), *Designing with Type*, Fontology (Fonts.com), Butterick's *Practical Typography*. Typewolf's typography cheatsheet lists the proper typographic characters; its paid Flawless Typography Checklist is a course covering punctuation, body text, legibility, hierarchy, pairing and branding (Tabby's own rules are in this folder; the checklist is not copied).
