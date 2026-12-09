#!/usr/bin/env python3
"""prose_check.py: report filler and generated-text tells in Markdown or text, with line numbers and density. Stdlib only.

    python3 prose_check.py <file> [...] [--budget WORDS] [--strict] [--copy] [--reference]

It strips fenced and inline code, then reports: filler and hedge words, "not X but Y" and "it's not just" turns, bold-lead bullets,
title-case headings, "there is/are", "click here" and "see below" link text, skipped heading levels, sentences over 30 words, table overuse (three or more tables on a page, one- or two-row tables, tables over 40% of a page; a single table is never reported), marketing copy tells ("so you stop X" benefit stacks, "everything" and "always" claims, lists of three beside them or two to a line), and words against a budget. The marketing-copy rules run on an .html, .jinja, .jsx or .vue file (read as its visible text) or with --copy; --reference skips the mostly-table check for a reference page. One signal alone is weak: the summary line counts
signals per 1,000 words, and a passage with two or more signals on nearby lines is listed as a cluster. It reports; it does not
rewrite. Every signal is a tripwire for prose that often reads as generated, not a banned word: clear one by changing the sentence (say the concrete thing), never by swapping the flagged word for a neighbour, and a page with no signals is not thereby good. Exit 1 only with --strict and findings. Thresholds are unvalidated; tune them on the project's own pages.
"""
import re
import sys

FILLER = re.compile(r"\b(simply|just|easily|easy|powerful|seamless(?:ly)?|robust|blazing[- ]fast|in order to|please note|note that|it is worth noting|it's worth noting|let's|delve|leverage|utilize|cutting-edge)\b", re.I)
HEDGE = re.compile(r"\b(might|perhaps|arguably|generally|typically|basically|essentially|various|numerous)\b", re.I)
TURN = re.compile(r"\b(?:it'?s|this is|that'?s) not (?:just|only|merely) |\bnot (?:just|only) [^.]{3,40}, but\b|\bnot a? ?\w+[^.]{0,30}\bbut (?:a|an|the)\b", re.I)
COPULA = re.compile(r"\b(?:serves as|stands as|boasts)\b", re.I)
THERE_IS = re.compile(r"\bthere (?:is|are|was|were)\b", re.I)
DIRECTIONAL = re.compile(r"\b(?:click here|the (?:above|below) (?:example|section|table)|see (?:above|below)|as (?:mentioned|described) (?:above|below))\b", re.I)
BOLD_LEAD = re.compile(r"^\s*(?:[-*]|\d+\.)\s+\*\*[^*]+\*\*")
ITEM = r"[A-Za-z][\w'-]*(?: [A-Za-z][\w'-]*){0,2}"
TRIPLET = re.compile(rf"\b{ITEM}, {ITEM},? (?:and|or) {ITEM}\b")
BENEFIT = re.compile(r"\bso (?:you|your|that you|users|teams) (?:can |never |always |stop |don'?t |won'?t |no longer )?\w+", re.I)
UNIVERSAL = re.compile(r"\b(?:everything|always|never (?:miss|forget|lose|worry)|all (?:your|of your)|effortless(?:ly)?|at your fingertips|take control|peace of mind|whatever you need)\b", re.I)
VIRTUE = re.compile(r"\b(?:honest(?:ly)?|genuine(?:ly)?|truly|thoughtful(?:ly)?|intentional(?:ly)?|dependable)\b", re.I)
NEG_RUN = re.compile(r"\bno [a-z][\w' -]{1,25}, no [a-z][\w' -]{1,25}", re.I)
ING_RIDER = re.compile(r", (?:ensuring|allowing|enabling|providing|giving|making) (?:a|an|the|you|your|it|that)\b", re.I)
STOCK = re.compile(r"\b(?:in today'?s (?:fast-paced|digital)|look no further|say goodbye to|whether you'?re (?:a|an) |one-stop shop|join thousands of|unlock the power|imagine a world)\b", re.I)
TWO_FRAGMENT = re.compile(r"^[A-Z][^.!?]{2,40}\.\s+[A-Z][^.!?]{2,40}\.?$")
RUN_UP = re.compile(r"\b(?:let'?s (?:dive in|dive into|break (?:this|it) down|explore)|here'?s what you need to know|without further ado|here'?s the thing|let that sink in)\b", re.I)
TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")
MARKUP = re.compile(r"<(script|style)\b.*?</\1>|<[^>]+>|\{\{.*?\}\}|\{%.*?%\}", re.S | re.I)
SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "of", "on", "or", "the", "to", "with", "vs"}


def prose_lines(text):
    """(line number, text) for lines outside fenced code, with inline code removed."""
    fenced = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if not fenced:
            yield n, re.sub(r"\"[^\"]{1,40}\"|\u201c[^\u201d]{1,40}\u201d", "", re.sub(r"`[^`]*`", "", line))


def title_case(heading):
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", heading)
    return len(words) >= 3 and all(w[0].isupper() for w in words[1:] if w.lower() not in SMALL)


def check(path, budget, copy=False, reference=False):
    text = open(path, errors="ignore").read()
    if path.lower().endswith((".html", ".htm", ".jinja", ".j2", ".jsx", ".tsx", ".vue")):
        copy = True  # a page or template is marketing copy
        text = re.sub(r"<h([1-6])\b[^>]*>(.*?)</h\1>", lambda m: "\n" + "#" * int(m.group(1)) + " " + re.sub(r"<[^>]+>", "", m.group(2)) + "\n", text, flags=re.S | re.I)
        text = MARKUP.sub(lambda m: "\n" if "\n" in m.group(0) else " ", text)  # visible words only
        text = re.sub(r"[ \t]+", " ", text)
    hits = []
    words = 0
    run = []
    for n, line in prose_lines(text):
        words += len(line.split())
        if line.startswith("#"):
            if title_case(line.lstrip("# ")):
                hits.append((n, "title-case heading", line.strip()))
            if copy and TWO_FRAGMENT.match(line.lstrip("# ").strip()):
                hits.append((n, "two-fragment heading", line.strip()))
            continue
        for rule, rx in (("filler", FILLER), ("hedge", HEDGE), ("not-x-but-y", TURN), ("there is/are", THERE_IS), ("copula avoidance", COPULA), ("directional link text", DIRECTIONAL), ("staged run-up", RUN_UP)):
            for m in rx.finditer(line):
                hits.append((n, rule, m.group(0)))
        for rule, rx in ((("benefit stack", BENEFIT), ("universal claim", UNIVERSAL), ("virtue word", VIRTUE), ("negation run", NEG_RUN), ("-ing rider", ING_RIDER), ("stock line", STOCK)) if copy else ()):
            for m in rx.finditer(line):
                hits.append((n, rule, m.group(0)))
        trips = [m.group(0) for m in TRIPLET.finditer(line)]
        copy_tell = any(h[0] == n and h[1] in ("benefit stack", "universal claim") for h in hits)
        if copy and trips and (len(trips) > 1 or copy_tell):  # a list of three is normal; it is a tell beside a benefit claim or another list of three
            hits.append((n, "three-item list", "; ".join(trips)))
        if BOLD_LEAD.match(line):
            run.append(n)
            if len(run) == 3:
                hits.append((run[0], "bold-lead bullet", "three or more bullets in a row start with a bold phrase"))
        elif line.strip():
            run = []
        for s in re.split(r"(?<=[.!?])\s+", line):
            if len(s.split()) > 30:
                hits.append((n, "long sentence", f"{len(s.split())} words"))
    # tables: the count and shape matter more than any one table
    lines = text.splitlines()
    tables, in_code = [], False
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
        if not in_code and i and "|" in lines[i - 1] and TABLE_SEP.match(ln) and "|" in ln:
            j = i + 1
            while j < len(lines) and "|" in lines[j]:
                j += 1
            cols = lines[i - 1].strip().strip("|").count("|") + 1
            tables.append((i, cols, j - i - 1))
    for k, (i, cols, rows) in enumerate(tables):
        if k == 2:
            hits.append((i, "many tables", f"{len(tables)} tables on one page: a table is fine for a lookup, the amount is the tell; write some of them as prose or lists"))
        if rows <= 2:
            hits.append((i, "tiny table", f"{rows} rows: a sentence"))
    if tables and not reference and sum(r + 2 for _, _, r in tables) > 0.4 * max(1, len([x for x in lines if x.strip()])):
        hits.append((0, "table-heavy", "tables are more than 40% of the lines"))
    levels = [len(re.match(r"#+", ln).group(0)) for _, ln in prose_lines(text) if ln.startswith("#")]
    for i in range(1, len(levels)):
        if levels[i] > levels[i - 1] + 1:
            hits.append((0, "skipped heading level", f"h{levels[i - 1]} to h{levels[i]}"))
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
    copy, reference = "--copy" in argv, "--reference" in argv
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
        words, hits = check(f, budget, copy, reference)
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
