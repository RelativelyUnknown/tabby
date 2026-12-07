#!/usr/bin/env python3
"""Look up starting points by product type, font mood, chart data or UX topic (data in assets/ui-data/).

  ui_lookup.py product "legal services"     style, landing pattern, palette and font pairings for a kind of product
  ui_lookup.py fonts "calm medical"         font pairings by mood or use (every font is OFL or Apache, free to self-host)
  ui_lookup.py palette "fintech"            the palette for a product type, with on-colour pairs
  ui_lookup.py chart "share of total"       which chart form fits the data, when not to use it
  ui_lookup.py ux "form validation"         web UX rules with do and don't (--severity High)
  ui_lookup.py qss "theme"                  PySide6 and Qt style rules
  ui_lookup.py material "bakery warm"       a whole look (paper, ink, display face, accent) from 50 named materials

Matching counts query words found in each row; the best rows print first. These are starting points
from a third-party catalogue (MIT; materials are from Hallmark, MIT), not rules: the project's own design system wins, and the palette
still goes through palette.py. Run `--json` for machine output.
"""
import argparse
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "assets" / "ui-data"
KINDS = {"material": "materials", "product": "products", "fonts": "fonts", "palette": "palettes", "chart": "charts", "ux": "ux", "qss": "qss"}


def load(name):
    return json.loads((DATA / f"{name}.json").read_text())


def words(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 2]


def rank(rows, query, limit):
    q = words(query)
    scored = []
    for r in rows:
        hay = set(words(" ".join(str(v) for v in r.values())))
        score = sum(1 for w in q if w in hay)
        if score:
            scored.append((score, r))
    scored.sort(key=lambda t: -t[0])
    return [r for _, r in scored[:limit]]


def show(kind, r):
    if kind == "products":
        return (f'{r["product"]}: style {r["style"]} (also {r["secondary"]}); landing {r["landing"]}; '
                f'dashboard {r["dashboard"]}; colour {r["colour_focus"]}; {r["considerations"]}')
    if kind == "fonts":
        return (f'{r["name"]} [{r["category"]}]: {r["heading"]} + {r["body"]} ({"/".join(r["licence"])}); '
                f'{r["mood"]}; best for {r["best_for"]}')
    if kind == "palettes":
        keys = ("primary", "secondary", "accent", "background", "foreground", "muted", "border", "destructive")
        return f'{r["product"]}: ' + " ".join(f"{k} {r[k]}" for k in keys) + f' ({r["notes"]})'
    if kind == "charts":
        return (f'{r["Data Type"]}: {r["Best Chart Type"]} (or {r["Secondary Options"]}); not when: {r["When NOT to Use"]}; '
                f'colour: {r["Color Guidance"]}; fallback: {r["A11y Fallback"]}')
    if kind == "materials":
        lic = ", ".join(f"{k}: {v}" for k, v in r["display_licence"].items())
        return (f'{r["slug"]} [{r["genre"]}, {r["posture"]}]: {r["material"]}. Paper {r["paper"]}; display {r["display_class"]} '
                f'({lic}); accent {r["accent"]}')
    if kind == "ux":
        return f'[{r["severity"]}] {r["category"]}, {r["issue"]}: do {r["do"]}; don\'t {r["dont"]}'
    return f'[{r["severity"]}] {r["category"]}, {r["guideline"]}: do {r["do"]}; don\'t {r["dont"]}'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=list(KINDS))
    ap.add_argument("query")
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--severity", choices=["Critical", "High", "Medium", "Low"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.limit < 1:
        ap.error("--limit must be at least 1")
    name = KINDS[a.kind]
    rows = load(name)
    if a.severity:
        rows = [r for r in rows if r.get("severity") == a.severity]
    hits = rank(rows, a.query, a.limit)
    if not hits:
        print("no match; try fewer or different words", file=sys.stderr)
        return 0
    if a.json:
        print(json.dumps(hits, ensure_ascii=False, indent=1))
        return 0
    for r in hits:
        print(show(name, r))
    if name == "products":
        extra = rank(load("fonts"), hits[0]["product"] + " " + hits[0]["keywords"], 2)
        pal = rank(load("palettes"), hits[0]["product"], 1)
        print("\nPalette:", show("palettes", pal[0]) if pal else "none")
        for f in extra:
            print("Fonts:", show("fonts", f))
    return 0


if __name__ == "__main__":
    sys.exit(main())
