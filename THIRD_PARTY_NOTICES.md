# Third-party notices

Tabby's own text, code and pictures are MIT-licensed (see `LICENSE`). It was written after reading a lot of other people's work and using a lot of other people's tools, and this page says what came from where.

The material comes in four kinds, ordered by how much each one binds us:

1. **Files shipped with the package.** Two fonts and an icon set. Their licences travel with them, in the folders named below.
2. **Text adapted from another project.** One source, wshobson/agents. Its copyright line is repeated here, and the MIT licence requires that notice to stay with any copy of the adapted pages.
3. **Bundled data and verbatim copies.** Tables and text files taken from other projects, each with its licence beside it (sections 6 and 7).
4. **Ideas only.** Everything else. Each idea was restated in Tabby's own words for Python (and Rust, C, C++ and Zig behind it); no text, example, image or code was copied. The sources are listed as credit, not because a licence asks for it.

Section 5 is not a kind of material: it lists the tools used to build and check the package. None of them is a dependency of Tabby or ships in it.

## At a glance

| Kind | Source | Licence | Where it shows up |
| --- | --- | --- | --- |
| Shipped | Fredoka (font) | SIL OFL 1.1 | `assets/src/fonts/`, used to render the banner |
| Shipped | JetBrains Mono (font) | SIL OFL 1.1 | `assets/src/fonts/`, used to render the banner |
| Shipped | Tabler Icons (outline set) | MIT | `diagrams/assets/icons/` |
| Adapted text | wshobson/agents, python-development plugin | MIT | thirteen pages under `tabby/development/` |
| Data | ui-ux-pro-max tables; Hallmark theme headers; MetBrewer and lisa palettes; Wada combinations | MIT, MIT, CC0 and MIT, MIT | `frontend/assets/` (section 6) |
| Verbatim copies | taste-skill, Hallmark, impeccable, diagram-design | MIT, MIT, Apache-2.0, MIT | `frontend/reference-library/`, `diagrams/reference-library/` (section 7) |
| Ideas | many repositories, guides and talks | various | the pages named in sections 3, 4 and 8 |

## 1. Shipped with the package

- **Fredoka** (SIL Open Font License 1.1, copyright 2016 The Fredoka Project Authors, https://github.com/hafontia/Fredoka-One). File: `assets/src/fonts/Fredoka-Variable.ttf`; licence: `assets/src/fonts/OFL-Fredoka.txt`. It renders the lettering in the README banner and the animated cards, and nothing else.
- **JetBrains Mono** (SIL Open Font License 1.1, copyright 2020 The JetBrains Mono Project Authors, https://github.com/JetBrains/JetBrainsMono). File: `assets/src/fonts/JetBrainsMono-Variable.ttf`; licence: `assets/src/fonts/OFL-JetBrainsMono.txt`. It renders the terminal text in the banner and logo. The ASCII cat is original.
- **Tabler Icons** (MIT, copyright (c) 2020-2026 Pawel Kuna, https://github.com/tabler/tabler-icons). The outline set is vendored as one JSON file, `diagrams/assets/icons/tabler-outline.json`, with its licence in `diagrams/assets/icons/LICENSE.tabler`. The diagram builder draws its icon tiles from it.

An earlier version of the banner used "Pizza is my FAVORITE Font" by Kimberly Geswein (freeware). It is no longer used and the font file was never in the repository.

## 2. Text adapted from wshobson/agents

- Upstream: https://github.com/wshobson/agents, the `python-development` plugin.
- Copyright (c) 2024 Seth Hobson, MIT License. Read at commit `4bde3168b43c0655c4d00ea2726e631719908a6d`.
- `provenance/development-SOURCE.md` records the upstream URL, the pinned commit and what changed on each page. The unmodified upstream skills are not in this repository.

| Upstream skill | Adapted into |
| --- | --- |
| `python-resource-management` | `tabby/development/code/files-connections-locks.md` |
| `python-type-safety` | `tabby/development/code/type-annotations.md` |
| `uv-package-manager` | `tabby/development/dependencies/uv-workflows-ci-docker.md` |
| `async-python-patterns` | `tabby/development/application/shared/async-io-and-patterns.md` |
| `python-observability` | `tabby/development/application/shared/logging-metrics-tracing.md` |
| `python-configuration` | `tabby/development/application/shared/settings-and-secrets.md` |
| `python-resilience` | `tabby/development/application/shared/retries-timeouts-circuit-breakers.md` |
| `python-error-handling` | `tabby/development/code/errors-validation-logging.md` |
| `python-design-patterns` | `tabby/development/architecture/design-patterns-and-layers.md` (three principles) |
| `python-testing-patterns` | one section of `tabby/development/testing/test-mocking.md`; the rest was already covered |
| `python-performance-optimization` | `tabby/development/performance/performance-profiling.md`; the profiler tutorial was not copied |
| `python-packaging`, `python-project-structure` | `tabby/development/library/shared/package-layout-and-versioning.md` and `build-and-lint-tooling.md`; the rest was already covered |
| `python-code-style` | a pointer only; nothing copied |

## 3. Ideas from other skill collections and agent repositories

Each entry says what idea was taken and where it went. Licences are as the repository states them; where none is stated, only the idea was taken.

### Writing less, and reviewing what was written

- **DietrichGebert/ponytail** (MIT): ask first whether the code needs to exist; a list of what minimalism never cuts; code that is moved keeps its checks; review against the expected load; a marked shortcut is a decision, not a defect; audit order (bug, risk, load, test, speed, lean); a ledger of shortcut markers. In `tabby/development/code/minimalism-reuse-names.md`, `tabby/development/workflow/refactoring.md`, `review/changes/self-review.md`, `review/repo-audit.md` and the `debt` skill.
- **JuliusBrussee/caveman** (Apache-2.0): when short replies must become full sentences; existing comments are not yours to shorten; why-first commit messages. In `tabby/development/workflow/planning-scope-and-shipping.md`, `tabby/development/code/minimalism-reuse-names.md` and `docs/readme-changelog-commits.md`.
- **joe-bell/cva `deslop`** (Apache-2.0), **pedronauck/skills `deslop`**, **boraoztunc/skills `adversarial-review`** (the last two state no licence): the accidental-complexity list and what to keep; assume the change is broken, distrust tests and comments, end with what was not verified. In `code/minimalism-reuse-names.md` and `review/changes/self-review.md`.
- **CodeAesthetic and ArjanCodes videos**: flatten nesting with early returns and a depth ceiling; named constants and conditions instead of comments; abstraction is coupling, so abstract at the third variant; code smells and low coupling. In `tabby/development/code/code-smells.md`, the rubric in `tools/eval/judge.py` and the nesting metric in `tools/eval/quality.py`. See section 6 for how these were read.

### Security, bugs and debugging

- **cloudflare/security-audit-skill** (MIT): the boundary-and-result requirement, a source-to-sink trace, an attempt to disprove each candidate, confirmed / needs-validation / rejected buckets with severity only for confirmed findings, a fix with a regression test; CI configuration as authorisation code; the boundary table and FFI bug classes behind `review/native-boundary.md`. In `review/security-audit/`.
- **getsentry/skills** (Apache-2.0, copyright 2025 Functional Software, Inc.): confidence tiers; attacker-controlled against server-controlled data; a check in any layer counts but must hold on every path; the outsider threat model for CI; expression injection only inside `run:`; pin third-party actions only where the job is privileged. In `review/security-audit/`, `review/bug-hunt.md` and the CI pages.
- **trailofbits/skills** (the plugins state CC BY-SA 4.0 in their README; ideas only, restated): differential review, false-positive checks, variant analysis, post-patch validation, sharp edges and insecure defaults, mutation and property-based testing, constant-time and zeroisation review for native code. In `review/`, `tabby/development/testing/test-rigor-property-and-release.md`, `workflow/debugging.md` and `code/input-and-secrets-security.md`.
- **anthropics/claude-code-security-review** (MIT, copyright (c) 2025 Anthropic): report only confident, newly added problems, with an exclusion list for low-value findings.
- **stas00/the-art-of-debugging** (CC BY-SA 4.0, ideas only): a fast one-command reproduction loop with inline environment variables, confirming that the code you edited is the code that runs, bisecting, the timing effect of observing, post-mortem debugging. In `tabby/development/workflow/debugging.md`.
- **adamentwistle/fable-skills `edge-case-sweep`** (MIT, copyright 2026 Adam Entwistle): handle, reject loudly or note each foreseeable failure; "handled" needs an observed run; do not guard inputs the code cannot receive; the checklist families. In `tabby/development/code/foreseeable-failures.md`. **getsentry/warden** (Functional Source License) confirmed three high-signal Python patterns; nothing copied.
- **TigerBeetle** (Apache-2.0): pair assertions, bounds on everything, deterministic simulation and fault injection, one core with many callers. In `tabby/development/testing/test-rigor-property-and-release.md`, `architecture/design-under-real-limits.md` and `library/native/native-extension-architecture.md`.

### Native extensions

- **OoriData/Amara `python-c`** (Apache-2.0): when to go native, interface choice, a visible pure-Python fallback, modern C-API hygiene.
- **pganssle/dotfiles** (Apache-2.0): CPython C review rules (fallible calls, borrowed references, GC lifecycle slots). The persona framing is not used.
- **VincentChuWaiChow/vanguard-frontier-agentic `python-native-extension-interop`** (Apache-2.0): severity-ordered review of reference ownership, buffers and exception translation.
- **morganlinton/BeautifulRust** (MIT): rules for a PyO3-free core crate, listing observable behaviour including the quiet parts, porting the tests first, keeping and flagging the original's bugs, and a lints block (run under clippy). In `tabby/development/library/native/native-rust.md`, `native-porting-a-function.md` and `tabby/development/assets/native/Cargo.lints.toml`.
- **wjakob/nanobind** and **pybind/pybind11** (BSD-3-Clause): the C++ page was written from their documentation. In `native-cpp.md`.
- **NumPy** and **pandas** (BSD-3-Clause): C error paths, overflow-checked sizes, `Python.h` first, banned borrowed-reference calls, the sanitizer and `-Werror` CI split. In `native-c.md` and `native-ci-wheels.md`.
- **Linux kernel documentation** (GPL-2.0; only the process and dev-tools pages were read, nothing copied): goto cleanup, return conventions, no `strcpy` or VLAs, disclosure rules for generated content. In `native-c.md` and `docs/readme-changelog-commits.md`.
- **ghostty-org/ghostty** (MIT): what a large Zig codebase does (tests everywhere, `errdefer`, arenas), uniform C-API rules (result codes with out-parameters, NULL handles return an error, enum values fixed, a max-value sentinel), data layout (offsets instead of pointers, zero as a valid empty state, a generation number on handles), and a targeted-test form for the `commands:` line of project memory. In `native-zig.md`, `native-c.md` and `native-extension-architecture.md`. Its AI policy was not adopted.
- **Layouts and CI practice studied, file trees and build files only**: astral-sh/uv and ruff, pola-rs/polars, pydantic/pydantic-core, ijl/orjson, pyca/cryptography, jcrist/msgspec.

### Planning, workflow and project memory

- **addyosmani/agent-skills** (MIT): observable behaviour becomes contract; a state-dependent record as a union; when to write an ADR; details that must survive an edit; a timeout is an unknown outcome; a short spec with boundaries and success criteria; thin vertical slices; deprecation questions (advisory against compulsory, strangler, code nobody owns); interview cadence for the `interview` skill. In `tabby/development/library/shared/public-api-design.md`, `workflow/specs-and-slices.md`, `workflow/deprecation-and-migration.md`, `application/shared/retries-timeouts-circuit-breakers.md`, `docs/project-docs.md` and `docs/voice-and-style.md`.
- **pbakaus/impeccable** (Apache-2.0): context before visuals; a list of known defaults to refuse; a detector that runs in code with exit codes; critique split into judgment and detector assessments. In `frontend/interfaces/` and `review/design.md`.
- **Leonxlnx/unlazy** (MIT): acceptance gates written before the work, each with a runnable check and an expected result; gates that cannot fail are linted; the request is re-read and every claim re-measured before reporting. In `tabby/development/workflow/multi-outcome-gates.md`.
- **github/awesome-copilot** (MIT): a refactor plan with rollback and risks; both sides of a docs mismatch. In `workflow/refactoring.md` and `docs/drift.md`.
- **mukul975/Anthropic-Cybersecurity-Skills** (Apache-2.0): dependency-confusion and typosquat checks, as pointers. In `review/security-audit/supply-chain.md`.
- **Skill-authoring guidance**: Anthropic's skill authoring best practices and community guides on skill loading. The lesson: pointers written as conditions ("before the first edit, read X when the task does Y"), not a topic menu, and no hedged "if needed" wording.

### Diagrams, animation and interfaces

- **cathrynlavery/diagram-design** and **caru-ini/stack-diagram** (MIT): node treatment by role; connector rules (orthogonal elbows, a gap before labels, no overlaps, one attach point per connector); per-type node budgets; a 4 px grid; labelled group containers; a node is its tile plus its text; a pictogram for an abstract node, never emoji; mechanical geometry and accessibility checks; render in both themes and look before delivering. In `diagrams/diagrams/` and `diagrams/assets/diagram/`.
- **Leonxlnx/taste-skill** (MIT): diagrams as small specs with a few layouts (hub, lanes, fan-in, sync, timeline); every motion gets a written purpose or is cut; a finish gate that runs the checker in a real browser, with documented waivers; a copy-slop vocabulary. In `diagrams/animation/` and `frontend/interfaces/`.
- **lemomo-ai/lemo-opuscar** (docs CC BY-NC 4.0, code MIT; ideas only): each frame is a pure function of time and recorded frame by frame; one timeline drives every move; anticipation, action and follow-through; a hook early in the loop. In `tools/readme_film/`.

### Interfaces and documentation quality (ideas only, no text copied)

- **Anthropic `frontend-design`** (Apache-2.0) and **Impeccable** (Apache-2.0): a subject-first brief, a written plan reviewed before code, a list of default looks that the brief can override, a critique pass. Restated in `frontend/interfaces/design-plan.md` and `refuse.md`. Google's **DESIGN.md** (Apache-2.0): tokens with a contrast check, in `frontend/scripts/tells_check.py` (own code).
- **Vercel Web Interface Guidelines** (licence not stated): the idea of a checkable interaction floor, in `frontend/interfaces/layout-and-states.md`, in our own words.
- **Diátaxis** (CC BY-SA 4.0): the page-type test in `docs/page-types.md`, restated. **Google developer documentation style guide** (CC BY 4.0) and **Microsoft Writing Style Guide**: positive voice rules, paraphrased; no Microsoft text copied.
- **blader/humanizer** and **hardikpandya/stop-slop** (MIT), and Wikipedia's "Signs of AI writing" (CC BY-SA): the idea of a short pattern list used as an audit, with facts checked after the rewrite, in `docs/voice-and-style.md` and `docs/scripts/prose_check.py` (own code and list). **Vale** (MIT): the model for a prose linter; not a dependency. **PEP 257**: the docstring rule.
- **GitHub spec-kit `clarify`** and **obra/superpowers brainstorming** (both believed MIT, licences not re-read), **mattpocock/skills** (MIT) and **Google Stitch**: the propose-first interview (at most three questions, a recommended answer each, restate and get a yes, variants of one axis) in `tabby/references/ask.md`, `frontend/interfaces/concept.md` and `docs/brief.md`. **Google's technical-writing course** (CC BY 4.0): the audience, outcome and scope-and-non-scope checklist behind the five document questions. **GitLab docs** (CC BY-SA 4.0), **MDN** (CC BY-SA): the rules on "there is/are", directional link text, heading levels and the list of generated-docs failures, paraphrased with no text copied. **MADR** and **Keep a Changelog** (MIT): page shapes, own wording.
- The directions in `frontend/interfaces/concept.md`: numbers marked (s) are facts read from IBM Carbon, GitHub Primer, Tufte CSS (MIT) and the GOV.UK Design System (values only, not identity or its font); the rest are this package's own starting points, with no source catalogue. Font licences (OFL-1.1) were read from Fontsource pages; ET Book is MIT. **Impeccable** (Apache-2.0) `shape` and `init`, and **mattpocock/skills** `grilling` (rounds over the decisions whose prerequisites are settled, a recommended answer each): the shape of the interview in `tabby/references/ask.md`. **Orwell**, "Politics and the English Language": the consensus rules in `docs/voice-and-style.md`, paraphrased.
- **Ponytail** (MIT, DietrichGebert/ponytail): the closing "skipped or unchecked" line in the core rule on reports, and the never-cut list in "What outranks brevity"; the reuse ladder in `tabby/development/code/minimalism-reuse-names.md`.

### Process ideas used for this package's own pages

- **Proof-based testing** (`tabby/development/testing/proof-based-testing.md`): laws written as if-and-only-if before the code, from Bend 2's `LAWS.bend` and Microsoft/GitHub Next's PDD Kit.
- The pages added with the coupling, test-quality, flaky-test, dependency and migration guidance draw on well-known ideas, listed in section 4.

## 4. Ideas from books, articles and tool documentation

Written from general knowledge of these ideas and from the tools' own documentation; nothing copied. The names are credit.

| Idea | Credit | Page |
| --- | --- | --- |
| Connascence, as a vocabulary for kinds of coupling | Meilir Page-Jones; popularised by Jim Weirich | `tabby/development/architecture/coupling-and-connascence.md` |
| Architectural fitness functions | Neal Ford, Rebecca Parsons and Patrick Kua, *Building Evolutionary Architectures* | `architecture-fitness-functions.md` |
| Parse, don't validate; making illegal states unrepresentable | Alexis King; Yaron Minsky | `parse-dont-validate.md` |
| Sans-I/O protocol cores | the sans-io project; the h11, wsproto and h2 libraries as examples | `sans-io-core.md` |
| Hyrum's law | Hyrum Wright | `tabby/development/library/shared/public-api-design.md` |
| Expand and contract (parallel change) | Joshua Kerievsky; common database-migration practice | `workflow/deprecation-and-migration.md` |
| Walking skeleton and tracer bullet | Alistair Cockburn; Andrew Hunt and David Thomas | `workflow/specs-and-slices.md` |
| Chesterton's fence | G. K. Chesterton | `workflow/refactoring.md` |
| Pre-mortem | Gary Klein | `workflow/planning-scope-and-shipping.md` |
| Mutation testing as a test-quality check | the mutation-testing literature; the tools below | `testing/test-quality-scorecard.md` |

## 5. Tools used to build and check the package

Not dependencies and not shipped. They were run here to make and verify the pages and the cards, and commands quoted on the pages were run with them.

| Tool | Licence | Used for |
| --- | --- | --- |
| Claude Code and `claude plugin eval` | Anthropic's terms | running the eval cases, with and without Tabby |
| Playwright with Chromium | Apache-2.0 | rendering the animated README cards and the logo |
| FFmpeg with libwebp | LGPL-2.1+ / BSD | encoding the animated WebP files (looping forever) |
| CPython 3.13, gcc, rustc and clippy | PSF, GPL, MIT/Apache-2.0 | running the Python, C and Rust behaviours cited on the review and native pages |
| uv and pytest | MIT / Apache-2.0 | the project runner and the test runner in fixtures and checks |
| Hypothesis (6.170.15) | MPL-2.0 | the property-testing examples |
| CrossHair (crosshair-tool 0.0.113) | MIT | the solver-search example in `proof-based-testing.md` |
| hypothesis-crosshair (0.0.32) | see its repository | the Hypothesis backend that runs CrossHair, same page |
| mutmut (3.8.1) | BSD-3-Clause | the mutation audit in `proof-based-testing.md` |
| import-linter (2.16) | BSD-2-Clause | the layering contracts in `architecture-fitness-functions.md` |
| deptry (0.25.1) and vulture (2.16) | MIT | the dependency and dead-code checks in `dependency-hygiene.md` |
| griffe (2.4.1) | ISC | the public-API comparison in `public-api-design.md` |

Versions are the ones the quoted output came from. The GitHub Actions behaviour, Semgrep's file-size skipping and Python 3.14 `pdb` attach were not run and are marked as such on their pages.

## 6. Bundled data

| Data | Source and licence | What changed | Where |
| --- | --- | --- | --- |
| Fonts, palettes, products, charts, UX rules, PySide6 rules, landing patterns | nextlevelbuilder/ui-ux-pro-max-skill, MIT (Next Level Builder) | Reduced copies of its tables. Every font in the pairings was checked against the Google Fonts licence snapshot it ships (147 uses OFL, one Apache-2.0); every palette's 1,358 on-colour pairs were recomputed and reach 4.5:1. | `frontend/assets/ui-data/*.json`, licence `LICENSE-ui-ux-pro-max-MIT.txt` |
| 50 named looks (paper, ink, display face, accent, keywords) | Nutlope/hallmark theme headers, MIT | Header fields only; each display face is checked against the same Google Fonts snapshot and the ones outside it say so. | `frontend/assets/ui-data/materials.json`, licence `LICENSE-hallmark-MIT.txt` |
| 56 palettes by period | CRAN MetBrewer 0.2.0 (Blake R. Mills), CC0 1.0 | The era bucket is Tabby's own, from the work's year. Artwork, year and culture are from its README. | `frontend/assets/periods/palettes.json`, licence `LICENSE-MetBrewer-CC0.md` |
| 128 palettes by artist | CRAN lisa 0.1.2 (Tyler Littlefield), MIT; palettes from Color Lisa | Artist names only. | same file, licence `LICENSE-lisa-MIT.md` |
| 159 colour names and 348 combinations (120 of two colours, 120 of three, 108 of four) | mattdesl/dictionary-of-colour-combinations, MIT (Matt DesLauriers 2020), derived from dblodorn/sanzo-wada, MIT (Dain Blodorn 2024). The colours and groupings are Sanzo Wada's, *Haishoku Soukan* (1933 to 1934); English names follow the Seigensha reissue *A Dictionary of Color Combinations*. | Hex values are approximate conversions from print CMYK. The order of colours inside each combination was added by sampling the plates of the reissue and matching swatches (checked by eye on a sample, one swap corrected from a printed caption). Feel groups and traits are computed by `frontend/scripts/wada.py` and are Tabby's own. No text or images from the book are reproduced. | `frontend/assets/wada/combinations.json`, licence `LICENSE-MIT.md` |

Not bundled: MoMAColors, the other ui-ux-pro-max tables (styles, icons, motion presets, other stacks), icon sets, photo libraries and the sources' JavaScript tools.

## 7. Verbatim copies

Text files with a one-line source-material banner added, and with pages that only run the source's own tooling removed (see each folder's README), read on demand and never loaded by a task. Each folder holds its source's licence. Entry files are renamed `ORIGINAL-SKILL.md` so no tool mistakes them for skills of this plugin. Images, scripts and asset kits are not copied.

| Source | Licence | Where | Files |
| --- | --- | --- | --- |
| Leonxlnx/taste-skill | MIT | `frontend/reference-library/taste-skill/` | the `references/` pages |
| Nutlope/hallmark | MIT | `frontend/reference-library/hallmark/` | the `references/` pages, 50 themes and 21 page shapes, and the theme index |
| pbakaus/impeccable | Apache-2.0, with its `NOTICE.md` | `frontend/reference-library/impeccable/` | the `reference/` pages |
| cathrynlavery/diagram-design | MIT | `diagrams/reference-library/diagram-design/` | the type, primitive, style and pattern guides |

## 8. Ideas from design, writing and diagram sources

Restated in Tabby's words; no text, example or code copied unless a row says so.

| Source | Licence | What was taken | Where |
| --- | --- | --- | --- |
| pbakaus/impeccable | Apache-2.0 | critique rubric (cognitive load, five personas, Nielsen's ten heuristics), severity P0 to P3, health score, audit and polish passes, onboarding and extraction rules, reduced-motion advice | `review/design.md`, `frontend/interfaces/` |
| Nutlope/hallmark | MIT | the gate list (honesty, type, layout, motion, access), eight-state control table, form recipe, microinteraction recipes, scroll-linked motion budget, redesign depths, the 21 page shapes and the SaaS card deck | `frontend/scripts/tells_check.py`, `frontend/interfaces/` |
| Leonxlnx/taste-skill | MIT | classify the kind, copy before markup, plan in screens, deal the look, bounded fix rounds with capped waivers; per-kind page plans, grid rules, form, head and navigation details, performance budget numbers, copy-tell vocabulary | `frontend/interfaces/` |
| cathrynlavery/diagram-design and caru-ini/stack-diagram | MIT | node and connector rules, per-type budgets, semantic patterns, defect checks; guides and usual mistakes for many diagram types | `diagrams/diagrams/`, `diagrams/assets/diagram/check.py` |
| nextlevelbuilder/ui-ux-pro-max-skill | MIT | the data in section 6 and the lookup script's approach | `frontend/scripts/ui_lookup.py` |
| heygen-com/hyperframes | Apache-2.0 | motion doctrine (exit and entry vectors, one current, mirrored eases, painted stage), release-video budget | `diagrams/animation/motion.md` |
| heydamir/unslop | CC BY 4.0, Damir Sokolovsky, https://github.com/heydamir/unslop | weighted signs of AI writing, RTL and CJK notes, staged run-up, two-fragment headings; credited here as the licence requires, restated and modified | `docs/voice-and-style.md`, `docs/scripts/prose_check.py`, `frontend/interfaces/scripts-and-languages.md` |
| blader/humanizer | MIT (Siqi Chen) | marketing-copy tells, structural patterns, "when not to act", text under edit is material | `docs/voice-and-style.md` |
| greensock/gsap-skills | MIT | animation timing and easing practice | `frontend/interfaces/motion-rules.md` |
| mblode/agent-skills `ui-animation`; anthropics/skills `frontend-design` | licences not checked | idea level only: purposeful motion, subject-first design briefs | `frontend/interfaces/` |
| Matej Latin, "Recognising font styles" (betterwebtype.com) | copyright the site | the eight-style classification, paraphrased | `frontend/interfaces/fonts.md` |
| Typewolf resources (typewolf.com/resources), Jeremiah Shoaf | copyright the site | foundries, shops, tools, blogs and books as links and one-line roles | `frontend/interfaces/fonts.md` |
| Web-design canon: Butterick *Practical Typography*, Every Layout, Nielsen Norman Group, Vitsoe on Dieter Rams, Marcotte, Brad Frost, Wroblewski, MDN, web.dev, Brutalist Web Design, iA, GOV.UK, Craig Mod, Josh Comeau, Emil Kowalski, W3C WAI, Smashing Magazine, Basecamp *Getting Real*, Jeremy Keith *Resilient Web Design* (CC BY-SA 4.0), Refactoring UI, Vercel Geist | various, none quoted beyond short fragments | layout, type, motion and accessibility rules; each line on the page is marked read, second-hand or memory | `frontend/interfaces/design-canon.md`, `motion-rules.md`, `diagrams/diagrams/choosing.md` |
| Simon Brown (C4), Okabe and Ito (colour universal design), Claus Wilke *Fundamentals of Data Visualization*, Tufte, Storytelling with Data, Rougier and others *Ten Simple Rules for Better Figures* (CC0), Fowler (UML as sketch), Financial Times Visual Vocabulary, IBM Carbon palettes | various | diagram notation, colour-blind-safe palette, chart-form and clarity rules | `diagrams/diagrams/canon.md`, `tabby/references/color-and-character.md` |
| Orwell, Strunk (1918), Google developer style guide (CC BY 4.0), Microsoft Writing Style Guide, Diátaxis (CC BY-SA 4.0) | various | plain-writing rules and the page-type test | `docs/voice-and-style.md`, `docs/page-types.md` |
| Cosmic Python (CC BY-NC-ND), *Software Engineering at Google* (CC BY-NC-ND 4.0), Google eng-practices, Sandi Metz *The Wrong Abstraction*, Fowler's refactoring catalog, the Pragmatic Programmer, the Grug Brained Developer | various | review standard, small changes, abstraction and smell vocabulary | `review/changes/self-review.md`, `tabby/development/code/code-smells.md`, `testing/test-smells.md` |
| Octri engineering blog and guides (octri.dev/blog, octri.dev/learn), read December 2026 | copyright the site | what stored exceptions keep alive, ready awaits that starve the event loop, work that outlives its timeout, CPU quota against visible CPUs, JSON integers and repeated keys across languages, shadowed names, FastAPI schema URLs and operation ids; restated, and rerun on Python 3.13 (the effect of throttling on job times was not) | `tabby/development/code/`, `tabby/development/application/`, `review/bug-hunt.md` |
| Articles found through Python Weekly issues 764 to 775 (pythonweekly.com): Timofei Ivankov (blocking calls in asyncio), Tim Schilling (Django unique constraints), Johnny Metz (Django bulk operations, caching), Code With Stein (soft delete), Robert Alexander (UUIDv7), Astral (supply-chain attacks), SafeDep (a `.pth` compromise), py-code.org (removed modules), Vladimir Korobkov (autospec cost), Richard Yen (a client-bound benchmark) | copyright the authors | one or two mechanisms each, restated and rerun, except the client-bound benchmark and the cache-on-commit rule, which are taken from the articles | `tabby/development/`, `review/` |
| Blog archives read in December 2026: Tim Schilling (limits and concurrent edits), Johnny Metz (managers, date lookups, duplicates), Haki Benita (row locks with joins, get or create, foreign keys, concurrency), Arie Bovenberg (datetime pitfalls, Pydantic timestamps), Seth Larson (deprecation warnings), Itamar Turner-Trauring (multiprocessing, memory in calls, Pydantic and JSON), Octri (streaming failures) | copyright the authors | one or two mechanisms each, restated; the database ones rerun with concurrent sessions on PostgreSQL 16, the rest on Python 3.13 and 3.14; the streaming advice and the `CONCURRENTLY` advice were not rerun | `tabby/development/` |
| Memory write-ups: Mistral AI (a leak outside the heap), BetterUp (RSS growth with a flat Python heap), Sheikh Ahnaf Hasan (a Redis outage and a loop with no backoff) | copyright the authors | which tool sees which memory, reproducing the right kind of outage, backing off in consumer loops; only the `tracemalloc` limit was rerun | `tabby/development/workflow/debugging.md`, `retries-timeouts-circuit-breakers.md` |
| Sanzo Wada, *Haishoku Soukan* (1933 to 1934), Seigensha reissue | in copyright | Wada's preface and essay on composition, quality, material and quantity, restated | `tabby/references/color-and-character.md` |

Second-hand material is marked on its page (the CodeAesthetic and ArjanCodes items come from third-party summaries and an example repository, so details may differ from the videos). Where a source claim was wrong or could not be confirmed by running it, it was left out; where a source and a run disagreed, the run won. Claims that were run are marked "checked" on their pages.

## 9. Sources considered and not used

- softaworks/agent-toolkit `writing-clearly-and-concisely` (MIT) and wshobson `python-anti-patterns`: already covered by existing pages.
- vercel-labs/agent-skills (no licence file): one-rule-per-file layout not adopted.
- ComposioHQ/awesome-claude-skills, olshansk/agent-skills `cmd-pr-edgecase`: nothing new.
- Trail of Bits plugins: orchestration code, report generators, compiler-pipeline, smart-contract, CodeQL and SARIF material left out as outside scope.
- Remotion skills, Vercel `web-animation-design`, Material 3 and Apple HIG motion pages: could not be fetched; nothing taken.
- Ousterhout, *Tidy First?*, Minto, Norman, Bringhurst, Müller-Brockmann, Stephen Few, Bang Wong, Cairo, Krug (first-hand text unavailable): only common knowledge, flagged on the pages that mention it.
- MoMAColors (MIT): source unreachable; not bundled.
