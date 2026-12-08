# Other scripts and languages

Read this when a screen is in Arabic, Persian, Urdu, Hebrew, Korean, Japanese or Chinese, or has `dir="rtl"`. A page in these languages is not a Latin page with the words swapped: the type rules, line breaks and copy rules change. Where a line here differs from `tokens-and-type.md`, this page wins. Adapted from the right-to-left and CJK notes of unslop by Damir Sokolovsky (https://github.com/heydamir/unslop, CC BY 4.0), restated in new words and fitted to Python template stacks; this page is a modified version, shared under the same licence (see `THIRD_PARTY_NOTICES.md`).

## Every non-Latin screen

- Set `lang` on `<html>` (`ar`, `fa`, `he`, `ko`, `ja`, `zh-Hans`, `zh-Hant`) and, for right-to-left, `dir="rtl"`. The browser picks glyph shapes, line breaking and fallback fonts from them. Han characters are shared by three languages, so `lang` decides which shapes you get.
- In Django, `{% get_current_language_bidi as bidi %}` gives the direction; in Jinja, pass `dir` from the locale. Do not hard-code `ltr`.
- Choose a font drawn for the script, with real weights, and check that it loads; a screen that falls back to a system font looks cheap. Pairs that exist as free families: IBM Plex Sans Arabic with IBM Plex Sans (precise, calm), Noto Sans Arabic with Noto Sans (neutral), Readex Pro (warm), Vazirmatn (Persian), Noto Sans Hebrew or Rubik, Noto Sans KR, Noto Sans JP, Noto Sans SC or TC. Keep a font that is part of a real brand; otherwise pick for the character.
- Format numbers, dates and money with the locale tools (Babel's `format_decimal`, `format_currency`, `format_date`, or `Intl` in the browser), never by hand. Choose Western or Arabic-Indic digits once for the whole screen.

## Right to left

- Use logical properties everywhere (`margin-inline-start`, `padding-inline-end`, `text-align: start`) so the layout mirrors itself: sidebar and logo on the right, back arrows point right, progress fills from the right. Never flip a container with `scaleX(-1)`; it mirrors the text too.
- Mirror icons that show direction or order (back, next, chevrons, undo, send). Leave real objects and universal signs alone (play, clock, check, search, download, logos).
- Wrap Latin words, numbers, code, emails, links and anything a user typed in `<bdi>` so punctuation does not jump sides; put signed changes like `+12%` in `<bdi dir="ltr">`. Email, URL, phone and code inputs stay `dir="ltr"` aligned to the end.
- Arabic: letter spacing 0, even on display text, because tracking pulls joined letters apart. No italic and no stretching with tatweel. It looks smaller than Latin at the same size, so body 15 to 17 px and line height 1.6 to 1.8 (marks clip at the tight 1.05 used for Latin headlines). Arabic punctuation (`،` `؛` `؟`), quotes chosen once.
- Hebrew: letters do not join, but keep tracking 0 and no italic. Headlines need line height 1.15 to 1.25 (final letters drop below the line), body 1.5 to 1.6, text with vowel points 1.7 to 1.9. Use geresh and gershayim in abbreviations, and a hyphen between a one-letter prefix and a Latin word or number (`ב-2026`). Buttons use the noun or infinitive (`שמירה`), not slash forms like `הירשם/י`.
- Quoted scripture and poetry are copied exactly from a verified source, with their marks, never rewritten or invented, set in a face made for them and with no glow or animation. If you have none, leave the slot and say so.

## Korean, Japanese, Chinese

- Weights 400, 500 and 700; a 500 heading hardly separates from 400 body, so headings are 600 to 700. No italic. Body line height 1.5 to 1.7, letter spacing 0 (headings may go to -0.02em).
- Korean breaks between words: `word-break: keep-all` plus `overflow-wrap: anywhere` for long links. Japanese and Chinese break between characters: `line-break: strict` keeps small kana and closing marks off the line start. Balance short headings (`text-wrap: balance`).
- Full sentences keep their full stop, even in a caption (`。` or a polite Korean ending); labels, buttons and titles still have none. Japanese and Chinese use full-width punctuation, and the quote style is chosen once per screen (corner brackets for Japanese and Traditional Chinese, curly quotes for Simplified); do not mix them with Latin punctuation.
- A small bold label above every heading is the same tic as the tracked-capitals eyebrow (`refuse.md`): drop it and let the heading carry itself.

## Copy in any language

The copy rules hold: no greeting headline, no exclamation marks, no trailing full stop on labels and buttons, no hype words (the translation of "seamless" or "supercharge" is still hype), one register, no copy that reads as translated. Say what the thing does.
