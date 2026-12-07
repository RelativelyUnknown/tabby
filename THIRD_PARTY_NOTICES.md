# Third-party notices

Tabby's own text, code and pictures are MIT-licensed (see `LICENSE`). It was written after reading a lot of other people's work and using a lot of other people's tools, and this page says what came from where.

There are three kinds of debt, and the page is ordered by how much each one binds us:

1. **Files shipped with the package.** Two fonts and an icon set. Their licences travel with them, in the folders named below.
2. **Text adapted from another project.** One source, wshobson/agents. Its copyright line is repeated here, and the MIT licence requires that notice to stay with any copy of the adapted pages.
3. **Ideas only.** Everything else. Each idea was restated in Tabby's own words for Python (and Rust, C, C++ and Zig behind it); no text, example, image or code was copied. The sources are listed as credit, not because a licence asks for it.

A fourth section lists the tools used to build and check the package. None of them is a dependency of Tabby or ships in it.

## At a glance

| Kind | Source | Licence | Where it shows up |
| --- | --- | --- | --- |
| Shipped | Fredoka (font) | SIL OFL 1.1 | `assets/src/fonts/`, used to render the banner |
| Shipped | JetBrains Mono (font) | SIL OFL 1.1 | `assets/src/fonts/`, used to render the banner |
| Shipped | Tabler Icons (outline set) | MIT | `diagrams/assets/icons/` |
| Adapted text | wshobson/agents, python-development plugin | MIT | thirteen pages under `tabby/development/` |
| Ideas | many repositories, guides and talks | various | the pages named in sections 3 and 4 |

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
- **Ponytail** (MIT, DietrichGebert/ponytail): the closing "skipped or unchecked" line in core rule 15, and the reuse ladder and never-cut list in rules 6 and 13.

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
| Hyrum's law | Hyrum Wright | `tabby/development/library/shared/public-surface-budget.md` |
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
| griffe (2.4.1) | ISC | the public-API comparison in `public-surface-budget.md` |

Versions are the ones the quoted output came from. The GitHub Actions behaviour, Semgrep's file-size skipping and Python 3.14 `pdb` attach were not run and are marked as such on their pages.

## 6. How the sources were read

- Most repositories were cloned and the files named above were opened and read in full. Shallow clones were used for the large ones (TigerBeetle, NumPy, pandas, Linux, Ghostty); for Linux only the process and dev-tools documentation was checked out.
- Not read, and so not used: orchestration code, report generators and runners of the Trail of Bits plugins; the compiler-pipeline pages of `zeroize-audit`; smart-contract references; CodeQL and SARIF skills.
- The CodeAesthetic and ArjanCodes material was read through third-party summaries and an example repository, not by watching the videos, so details may be off. Two of those items had no usable source and nothing was taken. Five Tsoding Daily and aarthificial streams had no transcript or write-up anywhere public, so nothing was taken from them. YouTube blocks transcript requests from the build network, and no block-evasion was attempted.
- Where a source claim was wrong, or could not be confirmed by running it, it was left out. Where a source and a run disagreed, the run won (the Python bytecode table in the constant-time material is one example). Claims that were run are marked "checked" on their pages.

### Read in a later round, ideas restated

Web-design canon (`frontend/interfaces/design-canon.md`): Butterick *Practical Typography*, Every Layout, Nielsen Norman Group, Vitsoe on Dieter Rams, Marcotte (A List Apart), Brad Frost, Luke Wroblewski, MDN and web.dev, Brutalist Web Design, iA, GOV.UK, Craig Mod, Josh Comeau, Refactoring UI (a preview chapter and third-party notes), Vercel Geist, and second-hand or memory-only material on Krug, Müller-Brockmann, Lupton, Bringhurst, Tufte, Chimero, Boulton, Vinh and others. All rules are restated in Tabby's words; no page states a permissive licence, so nothing is quoted beyond short fragments. The page marks each line read, second-hand or memory.

Leonxlnx/taste-skill (MIT, tasteskill.dev; its homepage, docs, guide and main `SKILL.md` were read, its `references/` files and scripts were not): classify the business into a kind that sets what leads and which effects are allowed, write the copy before markup, plan the page as screens, deal palette, type, hero layout and moments from lists with a history so consecutive pages differ, a bounded number of fix rounds with capped waivers, credits in one footer line. Restated in Tabby's words; the lists, scripts and thresholds are Tabby's own and were not copied.

pbakaus/impeccable (Apache-2.0), cathrynlavery/diagram-design (MIT), Leonxlnx/taste-skill (MIT), Nutlope/hallmark (MIT), nextlevelbuilder/ui-ux-pro-max-skill (MIT), heygen-com/hyperframes (Apache-2.0), blader/humanizer (MIT) and heydamir/unslop (CC BY 4.0). From their repositories (a subagent read each main `SKILL.md` or README; impeccable's `SKILL.md` returned 404 so only its README was read, and the `references/` files of hallmark and unslop, the CSV data of ui-ux-pro-max and the scripts were not): equal-width card grids read as a template, no nested cards, a page word budget and a "mirror test", the remove test and a defect check before a diagram ships, audit then direction then passes for a redesign, stagger and hold timings for motion, weighting AI-writing signs by strength. Restated in Tabby's words; nothing copied. unslop's licence requires credit if adapted: credited here to Damir Sokolovsky, https://github.com/heydamir/unslop.

### Read, nothing taken

softaworks/agent-toolkit `writing-clearly-and-concisely` (MIT), vercel-labs/agent-skills (no licence file; its one-rule-per-file layout was weighed against Tabby's smells lists and not adopted), ComposioHQ/awesome-claude-skills, olshansk/agent-skills `cmd-pr-edgecase`, and wshobson `python-anti-patterns` (already covered by `code-smells.md`). Earlier unmodified copies of humanizer, writing-clearly-and-concisely and the wshobson Python skills were removed from the repository.

### Read in a third round: animation, diagram and design pages

greensock/gsap-skills (MIT, Copyright 2026 GreenSock; two `SKILL.md` files read), mblode/agent-skills `ui-animation` (licence not checked; the `SKILL.md` and two references read; ideas only), anthropics/skills `frontend-design` (licence not verified; ideas only), cathrynlavery/diagram-design (MIT; README read, `SKILL.md` returned 404), Josh Comeau, Emil Kowalski, web.dev, MDN, W3C WAI, Chris Coyier, Nielsen Norman Group, A List Apart (Allsopp, Marcotte), Smashing Magazine, Basecamp *Getting Real*, resilientwebdesign.com, rsms.me/inter. Restated in Tabby's words in `frontend/interfaces/motion-rules.md`, `design-canon.md` and `diagrams/diagrams/choosing.md`; none copied.

Not read: the Remotion skills (`remotion-dev/skills`; the pages listed the skills but the rule files could not be fetched, so no video rules were taken), the Vercel `web-animation-design` page (403), Material 3 and Apple HIG motion pages (JavaScript only), the Excalidraw skill's own `SKILL.md` (its docs page returned 410; a third-party blog post was used for the visual-argument idea, second-hand). One fetched page (adactio.com) contained text addressed to AI readers; it was ignored.

### Read in a fourth round: free books, catalogs and notation guides

Read: Simon Brown's C4 model pages (diagrams, notation), Okabe and Ito's Color Universal Design, Claus Wilke's *Fundamentals of Data Visualization* (four chapters), Tufte's notebook index and sparklines essay, one Storytelling with Data post, Harley (NN/g, Gestalt proximity), Willenskomer's UX in Motion manifesto (UX Magazine), Jeremy Keith's *Resilient Web Design* chapters 2 to 4 (CC BY-SA 4.0), Butterick's *Practical Typography* (summary, line spacing, margins), Every Layout (composition, stack), Brad Frost's *Atomic Design* chapters 2 and 3, Orwell's essay, Strunk's 1918 text (rules 8 to 13 verbatim), Fowler's refactoring catalog, Yagni and Code Smell, the Pragmatic Programmer tip list, the Grug Brained Developer, the Google developer style highlights. Restated in Tabby's words in `diagrams/diagrams/canon.md`, `tabby/development/code/code-smells.md`, `frontend/interfaces/design-canon.md`, `motion-rules.md` and `docs/voice-and-style.md`.

Second-hand only: Laws of UX (definitions page), Zinsser and Pinker (encyclopedia summaries, nothing used). Not read: Ousterhout (landing page only; the talk had no transcript), Tidy First? (403), Minto (404), Norman (a table of contents), Bringhurst, Müller-Brockmann, Stephen Few (unreadable PDF), Bang Wong (login wall), Cairo, Krug, Refactoring UI beyond earlier notes. The Okabe and Ito hex values are from Wilke's table, not the original page.

### Read in a fifth round: coding books, review guides and diagram sources

Read: Cosmic Python (*Architecture Patterns with Python*, preface, chapters 1 and 3; CC BY-NC-ND), *Software Engineering at Google* chapters 9 to 11 (CC BY-NC-ND 4.0; the chapters were cut off and part of each was a model summary), Google eng-practices (reviewer standard, small changes), Sandi Metz's *The Wrong Abstraction*, the Hitchhiker's Guide to Python style page, Rougier, Droettboom and Bourne's *Ten Simple Rules for Better Figures* (CC0), Fowler's UML as sketch and UML modes, the Financial Times Visual Vocabulary README (all rights reserved; ideas only), IBM Carbon colour palettes, the Wada dataset README (MIT) and Wikipedia's Wada entry. Sanzo Wada, *Haishoku Soukan* (1933 to 1934), through the Seigensha reissue *A Dictionary of Color Combinations* (a copy supplied by the user): the editor's note, Wada's preface and essay on composition, quality, material and quantity, and a few plates were read in Japanese and restated in Tabby's words; no plates, names or colour values are reproduced. Restated in Tabby's words in `review/changes/self-review.md`, `tabby/development/testing/test-smells.md`, `tabby/development/code/code-smells.md`, `diagrams/diagrams/canon.md`, `docs/voice-and-style.md` and `tabby/references/color-and-character.md`.

Not read: the Wada site (429), most of the 348 plates and the book's printed CMYK index (the CMYK values bundled later come from the dataset), Hohpe's architecture-diagram essays, NN/g and Ilograph diagram pages (404), Few's colour paper. (At that point no Wada data was bundled; see the next section.)

### Second pass over the shared skills

The eight repositories you shared were cloned and their distinct skill content read: impeccable (Apache-2.0; `SKILL.md` and the `reference/` pages audit, harden, typeset, craft-floor, clarify, onboard, optimize, polish, colorize, critique-rubric and shape), hallmark (MIT; `SKILL.md` and the references gates, craft, anatomy, fonts, data-viz, dark-mode, responsive, interaction-and-states, microinteractions, brand-truth), taste-skill (MIT; `copy-tells`, `copy-registers`, `copy-moves`, `perf`, `system`, `diagrams`), unslop (CC BY 4.0, Damir Sokolovsky, github.com/heydamir/unslop; `SKILL.md`, `signs`, `rtl`, `cjk`), humanizer (MIT, Siqi Chen; `SKILL.md`), diagram-design (MIT, Cathryn Lavery; `SKILL.md`, `semantic-patterns`, the class, data-flow, medallion and git-graph types, and the geometry verifier), hyperframes (Apache-2.0; `motion.md` and `review.md`), and ui-ux-pro-max (MIT, Next Level Builder; its CSV data and scripts). Everything is restated in Tabby's words, with two exceptions that are data: `frontend/assets/ui-data/*.json` is a reduced copy of the ui-ux-pro-max tables (fonts, palettes, products, charts, UX rules, PySide6 rules, landing patterns), keeping its MIT notice in `LICENSE-ui-ux-pro-max-MIT.txt`; every font in its pairings was checked against the Google Fonts licence snapshot it ships (147 uses OFL, one Apache-2.0) and every palette pair was recomputed (all 1,358 on-colour pairs reach 4.5:1). Not copied: the other CSV tables (styles, icons, motion presets, stack guides other than PySide6), icon sets, photo libraries and the JavaScript tools. Not read: most of the 70 diagram types beyond the four above, hyperframes' other references and the live-editing, native (iOS, Android) and theme files of impeccable and hallmark, the hallmark and taste-skill theme and section libraries, and the Chinese, Arabic and other translated READMEs. The repositories hold tens of thousands of files, mostly duplicated per agent folder, images and tests; "every file" was not literally read.

Used in: `frontend/interfaces/` (`scripts-and-languages.md`, `fonts.md`, `dark-and-responsive.md`, `copy-registers.md`, `layout-and-states.md`, `tokens-and-type.md`, `data-apps.md`, `refuse.md`, `server-rendered.md`, `motion-rules.md`, `design-plan.md`), `frontend/scripts/ui_lookup.py` and `tells_check.py`, `docs/voice-and-style.md` and `docs/scripts/prose_check.py`, `diagrams/diagrams/types.md` and `choosing.md`, `diagrams/assets/diagram/check.py` (two port rules), `diagrams/assets/animation/check-motion.mjs` (a dead-stretch rule) and `review/design.md`.

### Font pages

`frontend/interfaces/fonts.md` also restates the font-style classification from Matej Latin's article "Recognising font styles" (betterwebtype.com, an excerpt of his book; copyright the site, ideas paraphrased, nothing copied; the author's claims were not checked elsewhere) and lists resources from Typewolf's resources page (typewolf.com/resources, read; links and one-line roles only). The Google Fonts examples in the style table were checked against the licence snapshot in the ui-ux-pro-max data (OFL, and Roboto Slab under Apache-2.0).

### Bundled data: palettes from artworks

`frontend/assets/periods/palettes.json` holds 56 palettes from the CRAN package MetBrewer 0.2.0 (Blake R. Mills; CC0 1.0, text in `LICENSE-MetBrewer-CC0.md`; artwork, year and culture from its README) and 128 from CRAN lisa 0.1.2 (Tyler Littlefield; MIT, `LICENSE-lisa-MIT.md`; palettes from Color Lisa, artist names only). Both were read from the package sources. The era bucket for each MetBrewer palette is Tabby's own, from the work's year; feel groups come from `frontend/scripts/wada.py`. Not bundled: MoMAColors (MIT, but its source was unreachable), and other period sets not read. No images are reproduced.

### Bundled data: Wada colour combinations

`frontend/assets/wada/combinations.json` holds 159 colour names with approximate hex, CMYK and L*a*b* values and the 348 combinations (120 of two colours, 120 of three, 108 of four), taken from `mattdesl/dictionary-of-colour-combinations` (MIT, Copyright (c) 2020 Matt DesLauriers; licence text in `frontend/assets/wada/LICENSE-MIT.md`), which derives from `dblodorn/sanzo-wada` (MIT, Copyright (c) 2024 Dain Blodorn; both licence texts are in that file). The colours and groupings are Sanzo Wada's, from *Haishoku Soukan* (1933 to 1934); the English names follow the Seigensha reissue *A Dictionary of Color Combinations*. The counts were checked against the reissue. Hex values are conversions from print CMYK and are approximate; the order of colours inside each combination (plate order) was added by sampling the scanned plates of the user-supplied reissue and matching each swatch to the combination's colours, then checked by eye on plates 1 to 40, nine four-colour plates and the 21 least certain; one swap (plate 337) was corrected from its printed caption. The feel groups and traits are computed by `frontend/scripts/wada.py` and are Tabby's own. No text or images from the book are reproduced.


### Third pass: the parts left unread (this session)

Read in full or in the parts that matter: hallmark `gates.md` (every gate row, the judged clauses and the review rules), `interaction-and-states.md`, `microinteractions.md`, `responsive.md`, `scroll-choreography.md`, `redesign.md`; taste-skill `gate.md`, `perf.md`, `icons.md`, `photos.md`, `system.md` and the opening of `cards.md`; diagram-design's guides for fishbone, loop, event modelling, quadrant, and the best-for and anti-pattern sections of sankey, tree, journey, gantt, packet structure, waterfall, heatmap, kanban, requirement traceability, service blueprint, pyramid, Venn, org chart, layers, nested, bar, line and scatter; impeccable's critique rubric, extract, clarify and onboard references; HyperFrames' motion-doctrine, cut-the-curve, seam-craft and changelog-video skills (the first two in part).
Added from them (all MIT or Apache-2.0, restated in Tabby's words): seven more `tells_check.py` warnings (skipped heading level, missing lang, title or meta description, justified text without hyphens, two sticky top-0 elements, tabindex above 0, empty form action); "Pages that pretend", "Scroll-linked motion", "Motion character" and "Forms, head and navigation details" in the frontend pages; "More types, and when each is the right one" in `diagrams/diagrams/types.md`; five personas and Nielsen's heuristics in `review/design.md`; "Between scenes, and release videos" in `diagrams/animation/motion.md`.
Still not read: taste-skill's `sections.md`, `sections-library.md`, `layout-v4.md`, `effects-*.md`, `moments.md`, `scenes.md`, `backgrounds.md` and the copy pages beyond what was used before; hallmark's 60 theme files and 21 macrostructure files; diagram-design's remaining ~50 type guides and its import/export references; impeccable's other references (live, native, hooks, doctor, audit, optimize, adapt, harden); HyperFrames' registry of about 2,000 blocks and its other skills. Their tooling (Node checkers, a photo library, an icon resolver, a video renderer) was not ported: Tabby stays Python and stdlib.

### Fourth pass: ideas from the remaining unread files (this session)

Read: taste-skill `layout-v4.md`, the plans and the place and product sections of `sections.md`, the headings and the software and product recipes of `sections-library.md`; hallmark's `macrostructures.md` index and SaaS deck, `themes/README.md` and the header of all 50 theme files (through `themes/index.json`); diagram-design's guides for architecture delta, access matrix, story map, schedule network, Wardley and unit grid, and the best-for lines of the other types; impeccable's critique rubric personas.
Added: `frontend/interfaces/page-plans.md` (shapes, a software page's cards, plans by kind, grid and edges); `frontend/assets/ui-data/materials.json` (50 named looks from Hallmark's theme headers, MIT, licence in `LICENSE-hallmark-MIT.txt`; each display face is checked against the Google Fonts licence snapshot and the ones outside it say so) with `ui_lookup.py material`; four more diagram types in `types.md`.
Not ported: the theme files' bodies and build hints, the 21 macrostructure files beyond the index, the section recipes' pixel specifications, effects, moments and scenes (shader and WebGL libraries), taste-skill's photo library and icon resolver (Node tooling and third-party image sets), and the remaining ~40 diagram types.
Also read in this pass: impeccable's audit and optimize references (their five audit dimensions were already in `review/design.md`; added the point that a global 0.01 ms reduced-motion kill destroys feedback, and WCAG 2.5.8 and `touch-action`), and HyperFrames' style-sampling, figma, slideshow and CLI skills, which are tied to its paid templates, sign-in and renderer and gave no portable idea beyond one: never copy a creator's face, voice, footage, logo or show name when working in a style.
