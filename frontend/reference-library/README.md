# Reference library: the shared skills, verbatim

Copies of text files from three design skills, kept so a reader can open the reasoning behind a choice when Tabby's own pages (`../interfaces/`) are not enough. Nothing here is loaded by a task, and nothing here is a menu or a rule: do not pick a theme, shape or direction from it. Read one file for its reasoning and say which.

| Folder | Source | Licence | What is in it |
| --- | --- | --- | --- |
| `taste-skill/` | taste-skill (github.com/Leonxlnx/taste-skill) | MIT, `taste-skill/LICENSE` | section recipes, layout, cards, system, copy, moments, scenes, effects, backgrounds, photos, icons, performance |
| `hallmark/` | Hallmark (github.com/Nutlope/hallmark) | MIT, `hallmark/LICENSE` | gates, layout, flow, patterns, imagery, 50 themes (`references/themes/`), 21 page shapes (`references/macrostructures/`) |
| `impeccable/` | impeccable (github.com/pbakaus/impeccable) | Apache-2.0, `impeccable/LICENSE` and `impeccable/NOTICE.md` | craft, critique, audit, polish, harden, adapt, typeset, colorize, motion, onboarding and the rest |

How to use them:

- **They name scripts that are not here.** The sources lean on Node tools (`sloplint.mjs`, `gate.mjs`, `deal.mjs`, `photos.mjs`, `icons.mjs`, `theme.mjs`) and on asset kits. None of these were copied, so a step that says "run" one cannot be run from Tabby. Take the rule, and use `../scripts/tells_check.py` and `../assets/interfaces/ui-check.mjs` for the check.
- **Images are not included** (the theme preview pictures).
- **Tabby's pages win** where they disagree: they were checked against the same sources and reduced to what a Python project can run. The originals carry their own opinions, some strict (one section per screen, banned fonts), and they are offered as sources, not rules.
- **What changed from the sources.** Each page carries a one-line banner saying it is source material, not Tabby guidance. Pages that only run the source's own product (its launcher, live overlay, hooks and doctor, sub-agent prompts, native-app pages) or that open a whole dealing or gating system (`taste-skill/ORIGINAL-SKILL.md` and `gate.md`, `hallmark/ORIGINAL-SKILL.md`) were removed, because they send an agent to tools Tabby does not ship or override Tabby's own pages. The full copies are in the git history. Otherwise the text is unchanged.
- The font, photo and icon sets those pages mention have their own licences; check them before use.
