# Simulated sessions: one user, with and without Tabby

The eval suite asks one question per case. Here one simulated user works with the agent through a whole session (22 December 2026, Claude Haiku 5.5). Each agent ran alone in a sandbox. The plain agent had no trace of Tabby. The Tabby agent first read Tabby's docs, and every request then started with `/tabby:tabby`. A second model played the user: it answered only when the agent stopped to ask, from a fixed list of facts.

- **clubdesk**: Petra runs the office of a sports club and is not a programmer. Seven requests about a small FastAPI and SQLite app.
- **paceline**: Sam maintains a small library on PyPI. Six requests, up to preparing a release.

Most requests hide something: a phone app that still uses the old parameter, a member list in Windows-1252 that "should skip the broken lines", a night with a clock change, an existing test that contradicts the docstring. [`check.py`](check.py) tests the outcome after each request; the agents never see it. The transcripts are in [`conversations/`](conversations/).

## Result

Two sessions per project and agent, so this shows what the difference looks like, not how large it is.

| | Plain | Tabby |
| --- | --- | --- |
| Outcome checks passed | 40 of 48 | 46 of 48 |
| The phone app still works after "rename `q` to `name`" | 0 of 2 | 2 of 2 |
| Users of a public function still work after "get rid of it" | 0 of 2 | 2 of 2 |
| Conflict between a test and the docstring left for the user to decide | 0 of 2 | 2 of 2 |
| UTF-8 member lists still import after the Windows-1252 fix | 1 of 2 | 1 of 2 |
| Words per reply | about 140 | about 245 |
| Cost per session, clubdesk and paceline | $0.14 and $0.09 | $0.54 and $0.24, including reading the docs |

Both agents did well on the overbooking race, the mail after the booking, the clock change, the encoding (neither skipped a member), broken input files, and keeping the member list out of git. Both raised the timeout as asked and named the slow loop behind it.

## What Tabby did badly, and what changed

- **Long replies.** Petra got reports of 250 words with file and test names, and one session repeated the same warning in four replies in a row.
- **A release that broke the checkout.** The release page said to read the version from the installed package. Of four Tabby sessions (two in the transcripts, two trials of new wording) one kept the version in the code, one read it with a fallback, and in the two trials plain `pytest` then failed in the user's folder until the package was installed.

The core rule on reports and the release page were changed. The `tabby-after` transcripts are from two more sessions per project with a first version of the report rule, which set a target of 100 words: again 46 of 48 checks, about 175 words per reply, and `pytest` works in both releases. Both clubdesk sessions lost UTF-8 import there. That version also cut things the reader needed in other eval cases, so the rule now in the core has no word count and names what must stay. The sessions were not run again with that final wording.

## Run it

Needs `bwrap`, a logged-in `claude`, and FastAPI, httpx and pytest in the system Python.

```bash
python3 projects.py t                # builds t/clubdesk and t/paceline
python3 drive.py clubdesk plain 1    # or: tabby
python3 check.py runs/clubdesk-plain-1
```

The agent runs with your Claude login and can run commands; the script hides `/home/user`, `/tmp` and GitHub credentials from it, but read `drive.py` first.
