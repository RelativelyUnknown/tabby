#!/usr/bin/env python3
"""Look up palettes taken from artworks (data in assets/periods/palettes.json).

  periods.py find --era impressionist --feel calm
  periods.py find --set MetBrewer --temp warm --limit 5
  periods.py find --near "#E8325D" --delta 20
  periods.py show met:Monet            one palette (ids come from `find`)
  periods.py groups                    eras and sets, with counts

Sets: MetBrewer (CC0; 56 palettes, each from a named work in the Metropolitan Museum, with year
and culture) and lisa (MIT; 128 palettes by artist name only, no year, so no era).
Eras are Tabby's own buckets from the work's year: ancient (before 500), medieval (to 1399),
early-modern (1400-1749), long-19th (1750-1859), impressionist (1860-1914), modern (1915 on).
Feel, temperature, lightness, energy and contrast come from wada.traits, so they match the
Wada lookup. Hex values are sampled by the package authors from images; check contrast with
palette.py before use. `--format colors` prints only hex.
"""
import argparse
import json
import sys
from pathlib import Path

import wada  # sibling script; run as a script, its folder is already on sys.path


DATA = Path(__file__).resolve().parent.parent / "assets" / "periods" / "palettes.json"
ERAS = ["ancient", "medieval", "early-modern", "long-19th", "impressionist", "modern"]


def load():
    pals = json.loads(DATA.read_text())["palettes"]
    for p in pals:
        p["traits"] = wada.traits(p["colours"])
    return pals


def line(p, only_hex):
    if only_hex:
        return " ".join(p["colours"])
    t = p["traits"]
    when = p["era"] or "no era"
    return (f'{p["id"]:<28} {" ".join(p["colours"])}  [{t["feel"]}; {t["temp"]}, {t["light"]}, '
            f'{t["energy"]}, {t["contrast"]}; {when}] {p["work"]}')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find")
    f.add_argument("--era", choices=ERAS)
    f.add_argument("--set", dest="set_", choices=["MetBrewer", "lisa"])
    f.add_argument("--feel", choices=list(wada.FEELS))
    f.add_argument("--temp", choices=["warm", "cool", "neutral", "mixed"])
    f.add_argument("--light", choices=["light", "mid", "dark"])
    f.add_argument("--energy", choices=["vivid", "moderate", "muted"])
    f.add_argument("--contrast", choices=["high", "mid", "low"])
    f.add_argument("--near")
    f.add_argument("--delta", type=float, default=15)
    f.add_argument("--limit", type=int, default=20)
    f.add_argument("--format", choices=["lines", "colors"], default="lines")
    s = sub.add_parser("show")
    s.add_argument("id")
    s.add_argument("--format", choices=["lines", "colors"], default="lines")
    sub.add_parser("groups")
    a = ap.parse_args(argv)
    pals = load()
    if a.cmd == "groups":
        for e in ERAS + [None]:
            print(f'{e or "no era (lisa)"}: {sum(1 for p in pals if p["era"] == e)}')
        for s_ in ("MetBrewer", "lisa"):
            print(f"{s_}: {sum(1 for p in pals if p['set'] == s_)}")
        return 0
    if a.cmd == "show":
        hit = [p for p in pals if p["id"].lower() == a.id.lower()]
        if not hit:
            print(f"no palette {a.id!r}; ids look like met:Monet or lisa:VincentVanGogh", file=sys.stderr)
            return 1
        print(line(hit[0], a.format == "colors"))
        return 0
    if a.limit < 1:
        ap.error("--limit must be at least 1")
    if a.delta < 0:
        ap.error("--delta must not be negative")
    near = None
    if a.near:
        h = a.near.lstrip("#")
        if len(h) != 6 or any(c not in "0123456789abcdefABCDEF" for c in h):
            ap.error("--near needs a hex colour like #E8325D")
        near = wada.lab_of_hex(h)

    def close(p):
        for c in p["colours"]:
            lab = wada.lab_of_hex(c)
            if sum((x - y) ** 2 for x, y in zip(lab, near)) ** .5 <= a.delta:
                return True
        return False

    out = []
    for p in pals:
        t = p["traits"]
        if a.era and p["era"] != a.era or a.set_ and p["set"] != a.set_:
            continue
        if a.feel and t["feel"] != a.feel or a.temp and t["temp"] != a.temp:
            continue
        if a.light and t["light"] != a.light or a.energy and t["energy"] != a.energy:
            continue
        if a.contrast and t["contrast"] != a.contrast or near and not close(p):
            continue
        out.append(p)
    if not out:
        print("no match; loosen a filter", file=sys.stderr)
        return 0
    for p in out[:a.limit]:
        print(line(p, a.format == "colors"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
