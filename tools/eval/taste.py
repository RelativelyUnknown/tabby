#!/usr/bin/env python3
"""taste.py: a repeatable look at one page's design: screenshots, the tells check, and an optional rubric judge. Stdlib only.

    python3 tools/eval/taste.py PAGE.html --out DIR [--judge] [--model claude-haiku-5-5]

Writes DIR/w390.png, w768.png, w1280.png (needs Node and Playwright Chromium), prints the `tells_check.py` result for the
page, and with --judge asks `claude -p` to score the screenshots on four questions (coherence, originality against defaults,
craft, function) as JSON. The judge is a model: its scores are a signal to compare two versions of a page on the same prompt,
not a measure of taste. The judge is told nothing about which version had which skill loaded.
"""
import argparse
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUBRIC = (
    "You are judging a web page from three screenshots (390, 768 and 1280 px wide) at {out}/w390.png, {out}/w768.png and "
    "{out}/w1280.png. Read all three. Score each question 1 to 5 (5 best) and answer with one JSON object only: "
    '{{"coherence": n, "originality": n, "craft": n, "function": n, "flaws": ["...", "...", "..."]}}. '
    "coherence: type, colour, spacing and layout read as one system. originality: it looks like this subject and not like any "
    "similar page (default SaaS blue accent, card grid, gradient hero, Inter everywhere score low). craft: alignment, spacing "
    "rhythm, type hierarchy, no overflow. function: the main job is obvious, states and labels are clear. flaws: three "
    "concrete flaws naming an element. Be strict; most pages are 2 or 3."
)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--out", required=True)
    ap.add_argument("--judge", action="store_true")
    ap.add_argument("--model", default="claude-haiku-5-5")
    a = ap.parse_args()
    out = pathlib.Path(a.out).resolve()
    shoot = subprocess.run(["node", str(ROOT / "frontend/assets/interfaces/shoot.mjs"), a.page, str(out)], capture_output=True, text=True)
    print((shoot.stdout + shoot.stderr).strip())
    if shoot.returncode:
        return 1
    tells = subprocess.run([sys.executable, str(ROOT / "frontend/scripts/tells_check.py"), a.page], capture_output=True, text=True)
    print(tells.stdout.strip())
    if a.judge:
        r = subprocess.run(["claude", "-p", RUBRIC.format(out=out), "--model", a.model, "--max-turns", "6", "--allowed-tools", "Read"],
                           capture_output=True, text=True)
        print(r.stdout.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
