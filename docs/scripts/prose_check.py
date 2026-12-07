#!/usr/bin/env python3
"""prose_check.py: report filler and generated-text tells in Markdown or text, with line numbers and density. Stdlib only.

    python3 prose_check.py <file> [...] [--budget WORDS] [--strict]

It strips fenced and inline code, then reports: filler and hedge words, "not X but Y" and "it's not just" turns, bold-lead bullets,
title-case headings, sentences over 30 words, and words against a budget. One signal alone is weak: the summary line counts
signals per 1,000 words, and a passage with two or more signals on nearby lines is listed as a cluster. It reports; it does not
rewrite. Exit 1 only with --strict and findings. Thresholds are unvalidated; tune them on the project's own pages.
"""
import re
import sys

FILLER = re.compile(r"\b(simply|just|easily|easy|powerful|seamless(?:ly)?|robust|blazing[- ]fast|in order to|please note|note that|it is worth noting|it's worth noting|let's|delve|leverage|utilize|cutting-edge)\b", re.I)
HEDGE = re.compile(r"\b(might|perhaps|arguably|generally|typically|basically|essentially|various|numerous)\b", re.I)
TURN = re.compile(r"\b(?:it'?s|this is|that'?s) not (?:just|only|merely) |\bnot (?:just|only) [^.]{3,40}, but\b|\bnot a? ?\w+[^.]{0,30}\bbut (?:a|an|the)\b", re.I)
BOLD_LEAD = re.compile(r"^\s*(?:[-*]|\d+\.)\s+\*\*[^*]+\*\*")
SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "of", "on", "or", "the", "to", "with", "vs"}


def prose_lines(text):
    """(line number, text) for lines outside fenced code, with inline code removed."""
    fenced = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if not fenced:
            yield n, re.sub(r"`[^`]*`", "", line)


def title_case(heading):
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", heading)
    return len(words) >= 3 and all(w[0].isupper() for w in words[1:] if w.lower() not in SMALL)


def check(path, budget):
    text = open(path, errors="ignore").read()
    hits = []
    words = 0
    for n, line in prose_lines(text):
        words += len(line.split())
        if line.startswith("#"):
            if title_case(line.lstrip("# ")):
                hits.append((n, "title-case heading", line.strip()))
            continue
        for rule, rx in (("filler", FILLER), ("hedge", HEDGE), ("not-x-but-y", TURN)):
            for m in rx.finditer(line):
                hits.append((n, rule, m.group(0)))
        if BOLD_LEAD.match(line):
            hits.append((n, "bold-lead bullet", line.strip()[:50]))
        for s in re.split(r"(?<=[.!?])\s+", line):
            if len(s.split()) > 30:
                hits.append((n, "long sentence", f"{len(s.split())} words"))
    if budget and words > budget:
        hits.append((0, "over budget", f"{words} words, budget {budget}"))
    return words, hits


def clusters(hits):
    lines = sorted({n for n, rule, _ in hits if n and rule != "over budget"})
    out, cur = [], []
    for n in lines:
        if cur and n - cur[-1] > 3:
            out.append(cur)
            cur = []
        cur.append(n)
    out.append(cur)
    near = lambda c: sum(1 for n, r, _ in hits if c[0] <= n <= c[-1] and r != "over budget")
    return [(c[0], c[-1]) for c in out if c and near(c) >= 2]


def main(argv):
    strict = "--strict" in argv
    budget = 0
    if "--budget" in argv:
        i = argv.index("--budget")
        budget = int(argv[i + 1])
        del argv[i:i + 2]
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 1
    total = 0
    for f in files:
        words, hits = check(f, budget)
        total += len(hits)
        for n, rule, what in sorted(hits):
            print(f"{f}:{n}: {rule}: {what}")
        for a, b in clusters(hits):
            print(f"{f}:{a}-{b}: cluster of signals; rewrite the claim, not the words")
        density = 1000 * len(hits) / words if words else 0
        print(f"{f}: {words} words, {len(hits)} signals, {density:.1f} per 1,000 words")
    return 1 if strict and total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
