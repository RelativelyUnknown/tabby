# Find the document

Run this before drafting when the request is vague ("write the docs", "document this"). Skip it when the request names the file and the page type ("a docstring for `parse()`"). The asking rules are in `../tabby/references/ask.md`.

## Five questions

Propose an answer to each from the repo, then ask only what is still open (three at a time at most):

1. **Reader:** who reads it, and what do they already know? A role is not enough: "a backend developer who has used the CLI but never the API".
2. **Outcome:** what should they be able to do or understand afterwards?
3. **Page type:** are they learning or doing, acting or understanding? Tutorial, how-to, reference or explanation ([page-types.md](page-types.md)), or a named type (README, ADR, runbook, changelog).
4. **Scope:** what is in, and explicitly what is not.
5. **Source:** which files, commands or facts the page rests on, so it is checked against code.

## The brief

Restate it in five lines and wait for a yes:

```
Reader: <who, what they know>
Outcome: <what they can do after>
Type: <page type>; in scope: <...>; not: <...>
Source: <files or commands to read and run>
Length: <cap in words or sections, from the type; the page stops when the outcome is met>
```

The length line is the guard against bloat: write to the cap, and cut before adding. Put the brief in the reply, not in a file.

## Voice, lightly

If the project has docs, read three existing paragraphs and match their sentence length and formality. Otherwise ask for one sample or two do and don't pairs, show one paragraph, and ask "does this sound like you?". Do not infer a voice from one sample.

## After drafting

Run the editing pass and `scripts/prose_check.py` ([voice-and-style.md](voice-and-style.md)). A lint pass is optional with [Vale](https://vale.sh), when the project already uses it; Tabby does not require it.
