# Reference library: the shared skills, verbatim

Unmodified copies of the text files from three design skills, kept so a reader can open the full source when Tabby's own distilled pages (`../interfaces/`) are not enough. Nothing here is loaded by a task. Read one file when the work needs it, and say which.

| Folder | Source | Licence | What is in it |
| --- | --- | --- | --- |
| `taste-skill/` | taste-skill (github.com/Leonxlnx/taste-skill) | MIT, `taste-skill/LICENSE` | section recipes, layout, cards, system, copy, moments, scenes, effects, backgrounds, photos, icons, performance |
| `hallmark/` | Hallmark (github.com/Nutlope/hallmark) | MIT, `hallmark/LICENSE` | gates, layout, flow, patterns, imagery, 50 themes (`references/themes/`), 21 page shapes (`references/macrostructures/`) |
| `impeccable/` | impeccable (github.com/pbakaus/impeccable) | Apache-2.0, `impeccable/LICENSE` and `impeccable/NOTICE.md` | craft, critique, audit, polish, harden, adapt, typeset, colorize, motion, onboarding and the rest |

How to use them:

- **They name scripts that are not here.** The sources lean on Node tools (`sloplint.mjs`, `gate.mjs`, `deal.mjs`, `photos.mjs`, `icons.mjs`, `theme.mjs`) and on asset kits. None of these were copied, so a step that says "run" one cannot be run from Tabby. Take the rule, and use `../scripts/tells_check.py` and `../assets/interfaces/ui-check.mjs` for the check.
- **Images are not included** (the theme preview pictures).
- **Tabby's pages win** where they disagree: they were checked against the same sources and reduced to what a Python project can run. The originals carry their own opinions, some strict (one section per screen, banned fonts), and they are offered as sources, not rules.
- **Files are unchanged.** Each folder's `ORIGINAL-SKILL.md` is the source's entry file, renamed only so that no tool mistakes it for a skill of this plugin.
- The font, photo and icon sets those pages mention have their own licences; check them before use.
