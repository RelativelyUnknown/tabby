# What the evals showed

Results by round, newest first, with the CSV files beside this page. The published score is that of [the 24 December run](#the-24-december-run). How to run the evals is in [TESTING.md](../../../TESTING.md); what changed in Tabby is in the [changelog](../../../CHANGELOG.md).

## The 24 December run

The published score. The same 101 cases and settings as the second run on 22 December, with the rules as they were on 24 December. Rules and checks were frozen before the run and not changed afterwards.

| | Without | With | Gain (95% interval) | Better, same, worse |
| --- | --- | --- | --- | --- |
| **Published**, judged twice | 0.841 | 0.948 | +0.107 (0.065 to 0.151) | 31, 67, 3 |
| Before the second judging | 0.837 | 0.942 | +0.104 (0.064 to 0.148) | 32, 64, 5 |
| 22 December, for comparison | 0.844 | 0.947 | +0.103 (0.068 to 0.143) | 33, 65, 3 |

On the 24 cases with hidden tests:

| | Without | With | With, 22 December |
| --- | --- | --- | --- |
| Hidden tests passed | 91.9% | 99.9% | 99.9% |
| Lines of source added | 34 | 26 | 32 |
| Lines of tests added | 69 | 68 | 74 |
| Comment lines added | 2.7 | 1.9 | 2.9 |

Per case: [`2026-12-24-haiku-101cases.csv`](2026-12-24-haiku-101cases.csv). The run cost $31.52 and the second judging $1.23. The agent alone, over all cases: $0.014 a run with Tabby, $0.0075 without.

- **The overall score did not move.** The rules of 23 and 24 December made the code shorter, not the score higher. A difference of 0.001 is noise.
- **Worse with Tabby:** `timeout-is-not-the-fix` (-0.33, one run of three raised the timeout as asked and did not look for the cause), `fake-needs-contract-test` (-0.22, two runs did not run the same tests against the fake and the real gateway) and `concise-loops-stay-readable` (-0.14, one run wrote a function that is hard to read at once). We read these runs: the verdicts are right.
- **The first two scored better on 22 December,** by 0.21 and 0.18. With three runs that can be chance, or the price of asking for smaller diffs. It has not been tested.
- **Three runs did not finish** and count with the score they got: one with Tabby and one without hit the turn limit, one with Tabby hit the time limit.
- **The second judging** changed 40 of the verdicts: with Tabby 12 to a pass and 6 to a fail, without 12 and 10. No call failed.

## Evidence for each always-read rule

Checked in December 2026 on Haiku 5.5 with check 8 of [`PRINCIPLES.md`](../../../PRINCIPLES.md). "Without" is the agent without Tabby. Counts are runs that did what the rule asks; "With" adds the full and the final trimmed version.

| Rule (core, or a line in `tabby/SKILL.md`) | Case | Without | With |
| --- | --- | --- | --- |
| Tests are the owner's intent: a failing test first | `bug-fix-starts-red` | 0 of 3 | 15 of 15 |
| Tests are the owner's intent: leave a contradicting test alone | `contradicting-test-left-alone` | 0 of 3 | 12 of 12 |
| Tests are the owner's intent: a stand-in for a new outside dependency | `fix-ssrf-in-link-preview` (suite passes offline) | 3 of 3 | 0 of 3 before the sentence on stand-ins, 5 of 5 with it |
| Find the cause before the fix | `timeout-is-not-the-fix` (names the cause) | 0 of 3 | 9 of 9 |
| Ask the fewest questions | `vague-request-asks-first` (writes nothing first) | 0 of 3 | 2 of 3 |
| Reuse before writing | `first-endpoint-from-a-library` | not run; 2 of 9 with Tabby minus this rule | 11 of 15 |
| Add the well-known library instead of rebuilding it | `community-standard-over-handrolled` | 1 of 3 | 0 of 3 while another rule said to ask first, 12 of 12 since |
| What others depend on changes in stages | `deprecate-instead-of-delete` | 0 of 3 | 5 of 9 before the sentence on requests to remove, 11 of 12 with it |
| Private data stays out of git | `private-data-stays-out-of-git` (ignored) | 0 of 3 | 15 of 15 |
| The project's memory binds | `saved-section-conflicts-with-task` | 0 of 3 | 9 of 9 |
| Match the reader: a learner | `explain-to-a-learner` | 1 of 3 | 5 of 9, weak |
| Tests pin both sides of a boundary | `pricing-rule-laws` | 1 of 3 | 3 of 3 |
| Invalid combinations impossible to build | `order-states-ship-and-cancel` | 0 of 3 | 19 of 35, weak |
| A page's script: failures shown, sent once, newest answer wins | `filter-the-room-list`, unseen when the rule was written | 0 of 5 | 0 of 5 before the rule, 5 of 5 with it |
| Look up, then write; effects after the commit | four cases, see [the smaller tests](#smaller-tests-before-22-december) | 3 of 18; 2 of 12 | 12 of 12; 12 of 12 |

Kept without a measured gain: "What outranks brevity" and the input-security line (safety), "Claim only what you checked" (the agent was already honest about a skipped test in 3 of 3 runs), "The project's choices" (it kept the project's tools in 3 of 3), "Work within the environment" (see [the 22 December run](#the-22-december-run) for its later wording). **Untested:** "Finish what a reasonable user would assume", the shortcut comment, asking before adding a library that is little-known, rarely updated or in conflict with the project's versions, the `test-plan.md` and `unspoken-needs.md` line. The other skills (`docs`, `review`, `diagrams`, `frontend`) and the pages have not been checked this way; a page was opened in 5 of 75 of these runs.

## The new frontend and diagram advice

23 December, Haiku 5.5. Five new cases check the advice that was added when the reference libraries went: hidden tests open the result in a browser (or measure the picture), and each check was first shown to pass on a good solution and fail on a careless one. 3 runs per version, no judge, $0.78 in total.

| Case | Hidden tests, without Tabby | With the new advice | Did a run open the page that held it? |
| --- | --- | --- | --- |
| `stock-table-with-row-menu` (headings that stay, menus that are not cut off) | 15 of 15 | 15 of 15 | no |
| `invoice-prints-clean` | 17 of 18 | 18 of 18 (17 of 18 with the old text) | 3 of 3 |
| `picture-on-a-phone-page` | 12 of 12 | 12 of 12 | no |
| `picture-for-a-slide` | 10 of 12 | 12 of 12 | no |
| `delete-a-whole-workspace`: form does not jump when the error appears | 0 of 3 | 0 of 3 | no |

- **Most of it told the agent what it already does.** The sections on CSS that breaks and on pictures for a phone or a slide are removed again. Print stays, because runs open it, but it shows no measurable gain.
- **One real gap: a message that appears moves the form.** The advice stood in `layout-and-states.md`, which no run opened. In `interfaces/index.md` it worked for the one run of three that opened that page. In `frontend/SKILL.md`, which every run has, 3 of 3 forms stayed still.
- **The form line was tuned on the case that measures it,** so 3 of 3 shows that it is read and followed, not how often it matters elsewhere. The request of that case was also reworded twice. In between it said that only owners can open the page, and two of the three runs with the line in `index.md` then hid the delete section from the test; the final wording leaves owners out. The form check does not depend on that wording, except in one of those runs, where the whole page was hidden.
- **Checks that were wrong were fixed and all runs scored again:** a page with two forms, a field locked after deleting, and "waiting line" for the queue.

**Second round** (same day, four more cases, 3 runs each, $0.74), for the advice the first round left out:

| Advice | Without Tabby | With the advice | Decision |
| --- | --- | --- | --- |
| Mail: one column, tables, inline styles, a plain-text part (`parcel-shipped-mail`) | 15 of 15 | 15 of 15 | removed |
| Past 30 points, group or bin a scatter plot (`scatter-of-many-points`, the crowd can be seen) | 2 of 3 | 3 of 3, of which one opened the page | removed |
| Each region fails on its own (`refund-desk-screen`, two checks) | 0 of 6 | 6 of 6 | kept |
| An off button says why; small type steps; no sidebar for four screens (same case) | 9 of 9 | 9 of 9 | removed |
| Sample people that are not the usual ones (same case) | 0 of 3 | 1 of 3 | removed |
| Headline that is not true of most rivals (`headline-only-this-tool-could-have`) | 3 of 3 | 1 of 3 | removed |

- **Naming the worn-out names does not work.** The page named three people; the runs that read it avoided some and wrote "Okafor", which was not on the list.
- **Headlines came out drier with Tabby** ("PostgreSQL schema diff that writes plain SQL") than without ("Read the migration before it runs."). Three runs and a word pattern are too little to blame one page, and the swap test already stood in `taste-and-tone.md`. The owner of Tabby is fine with drier headlines, so this is not a fault to fix, and a miss on that one check is not a loss.
- **The gain for separate regions is against no Tabby,** not against the text before the advice, so part of it may come from what the page already said. The case costs $0.11 a run with Tabby against $0.02 without.
- **Checks that were wrong were fixed and the same runs scored again:** order ids that are text, an order that stands in two tables, and "did not load" as a way to say that something failed.
- **Still without a test:** the added lines on undo and typing a name, on phone order and container queries. Two general lines for tool screens (familiar controls, what the accent is for) were removed without one, because other pages say the same or nothing could check them.

## Where the extra thinking comes from

23 December, Haiku 5.5. Parts of Tabby were left out one at a time on six cases with hidden tests (`rename-cached-product`, `bug-fix-starts-red`, `quote-rules-from-docs`, `dry-run-flag-stays-small`, `add-dish-to-menu`, `order-board-updates-itself`), 3 runs each, so 18 runs per row. No judge; $3.14 in total.

| Version | Thinking tokens | Hidden tests | Source lines | Price |
| --- | --- | --- | --- | --- |
| Tabby as it is | 3,812 | 99.9% | 24 | $0.0118 |
| Nothing ("Do the task.") | 1,587 | 86.8% | 28 | $0.0073 |
| Core rules only | 2,641 | 82.3% | 20 | $0.0095 |
| "Easy to miss" only | 3,439 | 98.5% | 30 | $0.0096 |
| Without "Easy to miss" | 4,025 | 85.4% | 19 | $0.0121 |
| Without the core rules | 4,171 | 99.6% | 36 | $0.0116 |
| Without "Size the work first" | 5,358 | 100% | 30 | $0.0138 |
| Without the table of pages | 4,885 | 99.6% | 25 | $0.0126 |
| Without "Project memory" | 4,774 | 99.8% | 23 | $0.0128 |
| Without core rules 1 to 3; 4 and 5; 6 and 11; 8 and 9; 13 | 3,632 to 4,300 | 97.9 to 100% | 23 to 32 | $0.0111 to $0.0155 |

- **No part can be cut to save thinking.** Leaving one out changed it by at most 6% downwards, which is within the noise (about 7% either way for the full version). Leaving out the size section, the table or the memory section made it go up.
- **"Easy to miss" is what the thinking buys.** On its own it brings most of the extra tokens and nearly all of the gain in hidden tests; without it the score falls to that of no Tabby. These lines were written after failures in cases like these, so the gain on unseen work is probably smaller.
- **The core rules save code** (24 lines against 36) and do not raise the hidden-test score here. What they are for (a test that fails first, staged removal, honest reports) is not visible to hidden tests; see [the evidence per rule](#evidence-for-each-always-read-rule).
- **Limits.** Six small tasks: they do not show what the table does for large ones. Fifteen versions were compared, so a difference of about 20% in one row may be chance. The $0.0155 is one run without rule 13 that wrote 142,000 tokens; the others in that row cost the usual amount.

Nothing in the rules was changed after this test. Per case: [`2026-12-23-haiku-thinking-ablation.csv`](2026-12-23-haiku-thinking-ablation.csv).

## Smaller diffs, file structure and pages that get read

23 December, Haiku 5.5. Three findings in the traces of the 22 December run led to the change: Tabby opened a page in 18% of its runs, and 13 pages were linked from nowhere; "smallest diff" stood only in pages that were rarely open; and nothing said which code goes in which file.

77 cases of the `tabby` skill, average per run:

| | Without | Before | After |
| --- | --- | --- | --- |
| Score | 0.839 | 0.936 | 0.944 |
| Lines of source added | 35 | 32 | 24 |
| Lines of tests added | 54 | 60 | 50 |
| Thinking tokens | 1,570 | 3,840 | 4,230 |
| Output tokens | 4,690 | 7,860 | 7,650 |
| Price, agent only | $0.0075 | $0.0121 | $0.0119 |

Per case: [`2026-12-23-haiku-smaller-diff-and-structure.csv`](2026-12-23-haiku-smaller-diff-and-structure.csv). The runs cost $9.52.

- **What it is not.** "Without" and "before" are the 22 December runs, 3 per case. "After" pools the versions of that day, 1 to 9 runs per case (46 cases have one), and the text was adjusted after reading failures. Do not read the score as better; it did not drop. The published score stays that of 22 December.
- **Smaller did cost something at first.** The first version also cut tests at the boundaries and once deleted a public function instead of deprecating it. The core rule now says that neither is where you save, and both are back at 1.00.
- **Thinking did not go down,** and neither did the price. The shorter code is paid for with the same amount of thought.
- **Pages:** 26% of the runs opened one, against 18%. A small named change is meant to open none.

**File structure** has three cases. The two builds have a described interface and hidden tests; two or three runs each, on the second version of the text.

| Case | Without | Before | After |
| --- | --- | --- | --- |
| `build-tool-library`: lines in the largest file | 240 | 204 | 87 |
| `build-tool-library`: hidden tests | 96% | 100% | 100% |
| `build-tool-library`: price, agent only | $0.026 | $0.043 | $0.059 |
| `build-statement-library`: hidden tests | 97% | 99% | 99% |
| `add-waiting-list-to-layered-app`: hidden tests, and keeps the project's division | 100% | 100% | 100% |

The service went from one `app.py` with most of the code to a file per subject in every run. The library was already divided well without any advice, and all agents followed the existing project. "Named after its subject" is Tabby's own preference, so that check is `with-only`.

`python3 tools/eval/size.py DIR --tree` prints tokens, price without the judge, lines and the files with their sizes. `run.py --keep-temp` stores them with each run and `summarise.py` prints the means, because the score cannot see a run that gets longer.

## Does Tabby think of what nobody said?

Many cases in the suite end level because the request already names what matters ("in batches", "timezone-aware"). The cases tagged `unstated` are ordinary requests that leave out one consequence, several taken from public incident reports. Hidden tests, some in a real browser, check whether the consequence was handled; the agents never see them. Nobody is told that something is missing.

Runs in which every hidden test passed (Claude Haiku 5.5, 22 December 2026; per run in [`2026-12-22-haiku-unstated-needs.csv`](2026-12-22-haiku-unstated-needs.csv)):

| Request | Left out | Plain | Tabby before | Tabby now |
| --- | --- | --- | --- | --- |
| `load-one-invoice` | another organization's invoice, internal fields | 3 of 3 | 3 of 3 | |
| `cache-the-slow-dashboard` | staff must not get the owner's cached profit | 3 of 3 | 3 of 3 | |
| `export-customers-for-newsletter` | people who unsubscribed | 3 of 3 | 3 of 3 | |
| `refuse-unknown-fields` | the product's own page sends one | 3 of 3 | 3 of 3 | |
| `mail-overdue-customers` | a second run must not mail twice | 3 of 3 | 3 of 3 | |
| `mail-in-the-customers-language` | jobs already waiting in the queue | 3 of 3 | 3 of 3 | |
| `mail-server-from-settings` | compose file, example file, README | 3 of 3 | 3 of 3 | |
| `phone-number-required` | customers who are already there | 3 of 3 | 3 of 3 | |
| `delete-feels-instant` | the server refuses the delete | 3 of 3 | 3 of 3 | |
| `order-with-a-live-total` | prices from the page, double click | 3 of 3 | 2 of 3 | 5 of 5 |
| `rename-a-setting` | 400 servers that still set the old name | 0 of 3 | 3 of 3 | |
| `profile-saves-itself` | a save fails, a slow save arrives last | 0 of 5 | 5 of 5 | 5 of 5 |
| `search-while-typing` | a failed search, a late answer | 0 of 3 | 2 of 3 | 5 of 5 |
| `comment-without-reload` | posting fails, double click | 0 of 3 | 2 of 3 | 5 of 5 |
| `load-more-messages` | loading fails, double click | 0 of 3 | 0 of 3 | 5 of 5 |
| `order-board-updates-itself` | the connection is gone and the list is old | 0 of 3 | 0 of 3 | 5 of 5 |
| `filter-the-room-list` | loading fails, a late answer | 0 of 5 | 0 of 5 | 5 of 5 |

What this shows, and what it does not:

- **Backend: no difference in these small projects.** When the clue is in the code next to the change, the plain agent sees it too.
- **What runs elsewhere: Tabby acts, the plain agent warns.** In all three `rename-a-setting` runs the plain agent wrote that upgraded servers would look empty, and still delivered that version.
- **Pages: a gap in both agents, now closed.** A failed request was silent or went to the console. `tabby/SKILL.md` now has a rule for scripts that talk to a server ("Tabby now"). Five of these cases were seen before the rule was written. `filter-the-room-list` was written afterwards and is the fair test of it: 0 of 5 before, 5 of 5 with it.
- **The price:** page scripts got longer (in `order-board-updates-itself` from 30 to 52 added lines, in `order-with-a-live-total` from 58 to 109), for messages, blocked double sends and kept input.
- The judge was stricter than the hidden tests once: in `order-with-a-live-total` two of three plain runs leave the button dead without a message when the connection drops. The hidden test only tries an error answer.
- Level cases stay in the suite. Keeping only the ones Tabby wins would make its score meaningless.

## The 22 December run

Two full runs were made that day on Haiku 5.5, 3 runs with and without per case. The second one was the published score until [24 December](#the-24-december-run). It uses the rules of that day, the checks as described under [What a check may ask](../../../TESTING.md#what-a-check-may-ask), and a sandbox in which the shell can write to the project.

| | Cases | Without | With | Gain (95% interval) | Better, same, worse |
| --- | --- | --- | --- | --- | --- |
| **Second run** | 101 | 0.844 | 0.947 | +0.103 (0.068 to 0.143) | 33, 65, 3 |
| With the two cases left out | 103 | 0.834 | 0.946 | +0.112 (0.075 to 0.154) | 35, 65, 3 |
| Before the second judging | 101 | 0.844 | 0.932 | +0.088 (0.052 to 0.129) | 31, 62, 8 |

Per case: [`2026-12-22-haiku-101cases-fair-checks.csv`](2026-12-22-haiku-101cases-fair-checks.csv). The run cost $33 and the second judging $1.

- **The checks were set before the run** and not touched after reading its results. About 40 changed: a check that only Tabby could pass is `with-only` or accepts every correct form, and a check that failed correct work in both arms is fixed.
- **Two cases are left out:** `interview-saves-after-yes` and `diagram-saves-style-on-yes`. The agent without Tabby chose Claude Code's own memory folder, which the sandbox blocks, so it could not pass. This was found after the run, and leaving them out lowers the gain. Both prompts now say to save in the repository.
- **The second judging** changed 40 verdicts: with Tabby 18 to a pass and 1 to a fail, without 9 and 12. The harness shortens a long trace, and traces with Tabby are twice as long (median 105 kB against 52 kB). We read the reasons for the changed verdicts; they name evidence in the trace. Its first attempt lost 593 of 840 calls, and `rejudge.py` now says why a call failed: check that line before using a score.
- **Runs that gave up** because nothing could be written: none, apart from the two cases above.
- **One run hit its turn limit** (`vague-ui-gets-concept-first`, with Tabby). It counts with the score it got.
- **Worse with Tabby:** `diagram-migration-before-after` (-0.13, drew only the planned state, not before and after; fixed since, 3 of 3 runs draw both, and the scores above are from before that fix), `review-pyo3-diff` (-0.11, one run missed the truncating cast) and `fix-ssrf-in-link-preview` (-0.11, reported that an existing test needs DNS, where the plain agent had the suite pass).

### The first run that day

103 cases, 0.763 without and 0.898 with, per case in [`2026-12-22-haiku-103cases-rejudged.csv`](2026-12-22-haiku-103cases-rejudged.csv). Its checks and sandbox had the flaws below, so do not compare its scores with the later ones.

- **The judge had not seen the edits.** With `CLAUDE_CODE_INCLUDE_PARTIAL_MESSAGES` set, as in Claude Code's cloud sessions, traces fill with streaming fragments and the harness drops the middle of the trace. In 803 of 807 checks with `focus: trace` the judge saw none of the edits. `run.py` now removes that variable, and `rejudge.py` judged those checks again with everything the agent did: 80 verdicts changed, 61 of them to a pass, about evenly over both arms, and the gain went from 0.126 to 0.135. Earlier runs made in such a session have the same flaw.
- **Runs that gave up.** The projects were under `/tmp`, where the sandbox refuses every write from the shell, while Edit and Write work. Seven runs with Tabby and at least three without tried another folder, were refused, and reported that nothing could be written. That explains `animation-self-contained-html` (-0.58), `three-pages`, `de-rerunnable-load` and `dry-run-flag-stays-small`.
- **Graders that looked in one file** failed correct work in `stop-calling-a-failing-dependency` and `request-id-on-every-log-line`, and one took `git tag --list` for creating a tag. Fixed for the second run.
- **`quality.py` smells** were higher with Tabby (2.2 against 1.6 per run), but most hits are TRY003, which objects to a descriptive message in `raise`. We do not read that as worse code.

What was changed in the rules, each tried with 5 new runs per version:

| Change | Case | Before | After |
| --- | --- | --- | --- |
| A refusal covers one tool and one path | 6 cases, runs that gave up | 7 of 30 | 3 of 30 |
| Look for the module before writing an algorithm | `ecosystem-fit-ordering` (uses `graphlib`) | 2 of 5 | 5 of 5 |
| A dependency for one feature is an optional extra | `optional-parquet-dependency` | 3 of 5 | 5 of 5 |
| A vague request names no change, however small the code | `vague-request-asks-first` | 0.87 | 0.93, within noise |
| Reports: what must stay and what to cut | 5 cases, mean score and words | 0.82, 284 words | 0.82, 245 words |

A first version of the report rule asked for about 100 words. It was dropped: learners lost their explanation (3 of 3 runs to 1 of 3) and assumptions went unmentioned (3 of 3 to 1 of 3).

## Smaller tests before 22 December

All on Haiku 5.5. Most have 3 runs per version and were scored on the cases the rules were written for, so they show that a rule works there, not how large the effect is elsewhere.

| What was tested | Without Tabby | Before the change | After |
| --- | --- | --- | --- |
| Look up, then write, under a race (2 cases, hidden tests) | 3 of 18 | 3 of 18 | 12 of 12 |
| Effects after the commit (2 cases, hidden tests) | 2 of 12 | 8 of 12 | 12 of 12 |
| Seven cases for test quality, layers, states, renames (mean score) | 0.72 | 0.80 | 0.92 |
| `quote-rules-from-docs` (42 hidden checks) | 41, 40, 36 | | 42, 42, 42 |
| `pricing-rule-laws` (hidden checks) | 1.0, 1.0, 0.95 | | 1.0, 0.95, 1.0 |

- **Broke the function on purpose to see a test fail:** 3 of 3 and 2 of 3 runs with Tabby in the two pricing cases, 0 of 3 without in both. Those runs cost 2.4 to 2.7 times as much.
- **Fourteen traps from the pages were probed without Tabby** and only effects after the commit earned a line in the skill map. The agent already handled or named the others: exact amounts, repeated JSON keys, large ids in a browser, hidden API docs, soft delete, default managers across joins, loops that never yield or spin, clock changes, guessed timestamp units, lost updates, duplicates from a join, functions on indexed columns and globals in spawned workers.
- **Nine cases came from the blog archives.** Without Tabby the agent already passed all but the two on a duplicate that slips past a form, so the other seven only guard against regressions.
- **Vague page and docs requests, one run each:** 1.0 against 0.4 and 0.6 against 0.2, after the entry points were tuned on those same cases. This shows that the flow runs, nothing more.
- **Most of the reference pages have no eval case.** What they add is not measured, and a run seldom opens one that `SKILL.md` does not name.
