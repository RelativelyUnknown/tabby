#!/usr/bin/env python3
"""Look up Sanzo Wada's 348 colour combinations (data in assets/wada/combinations.json).

  wada.py show 122                       one combination, in plate order
  wada.py find --feel calm --size 3      by feel group (see `groups`)
  wada.py find --temp cool --light dark  by temperature, lightness, energy or contrast
  wada.py find --near "#E8325D"          combinations with a colour close to this hex
  wada.py groups                         the feel groups, with counts and rules
  wada.py list --size 4 --limit 10       first combinations of a size

Plate order: 2 and 3 colours run left to right; 4 colours are [top, middle-left, middle-right,
bottom]. `--format colors` prints only hex, for `compose.py --colors` and `palette.py`.
Feel groups are Tabby's own heuristic from the colours' lightness, chroma and hue, not Wada's
wording. Hex is converted from print ink and is approximate; check contrast with palette.py.
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "assets" / "wada" / "combinations.json"
SIZE_RANGES = {2: range(1, 121), 3: range(121, 241), 4: range(241, 349)}
FEELS = {
    "playful-vivid": "several strong colours from different hue families: bright, lively, toy-like",
    "bold-contrast": "a big lightness gap between the lightest and darkest colour: poster-like, graphic",
    "elegant-dark": "at least half the colours dark, none very strong: serious, formal, luxurious",
    "soft-pastel": "every colour light, none very strong: gentle, airy, friendly",
    "calm": "no strong colour and a small lightness gap: quiet, restful, plain",
    "warm-earthy": "three quarters warm hues, none hot: autumn, natural, handmade",
    "fresh": "mostly cool hues, no hot colour, not dark: clean, clear, watery, green-blue",
    "accent-led": "one or two strong colours among quieter ones: a clear focal accent",
    "vintage-muted": "the rest, all softened: mid tones, mixed colour, period feel",
}


def load():
    d = json.loads(DATA.read_text())
    return d["colours"], {int(k): v for k, v in d["combos"].items()}


def lab_of_hex(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in (r, g, b)]
    x = (.4124 * lin[0] + .3576 * lin[1] + .1805 * lin[2]) / .95047
    y = .2126 * lin[0] + .7152 * lin[1] + .0722 * lin[2]
    z = (.0193 * lin[0] + .1192 * lin[1] + .9505 * lin[2]) / 1.08883
    f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(x), f(y), f(z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def traits(hexes):
    """Temperature, lightness, energy, contrast and the primary feel of a set of hex colours."""
    labs = [lab_of_hex(h) for h in hexes]
    ls = [x[0] for x in labs]
    chromas = [math.hypot(x[1], x[2]) for x in labs]
    hues = [math.degrees(math.atan2(x[2], x[1])) % 360 for x in labs]
    lum = sum(ls) / len(ls)
    chroma = sum(chromas) / len(chromas)
    spread = max(ls) - min(ls)
    chromatic = [h for h, c in zip(hues, chromas) if c >= 12]
    warm = sum(1 for h in chromatic if h < 85 or h >= 330)
    cool = sum(1 for h in chromatic if 120 <= h < 290)
    temp = "neutral" if not chromatic else "warm" if warm / len(chromatic) >= .6 else "cool" if cool / len(chromatic) >= .6 else "mixed"
    light = "light" if lum >= 66 else "dark" if lum <= 49 else "mid"
    energy = "vivid" if chroma >= 47 else "muted" if chroma <= 28 else "moderate"
    contrast = "high" if spread >= 55 else "low" if spread <= 23 else "mid"
    n = len(labs)
    families = len({int(h // 60) for h, c in zip(hues, chromas) if c >= 30})
    loud = sum(1 for c in chromas if c >= 52)
    warm_share = warm / max(len(chromatic), 1)
    cool_share = cool / max(len(chromatic), 1)
    dark_n = sum(1 for v in ls if v <= 40)
    if loud >= 2 and (families >= 3 or (n == 2 and loud == 2)):
        feel = "playful-vivid"
    elif spread >= 55 and min(ls) <= 35 and max(ls) >= 75:
        feel = "bold-contrast"
    elif dark_n >= n / 2 and max(chromas) < 58 and sorted(ls)[n // 2] <= 45:
        feel = "elegant-dark"
    elif min(ls) >= 52 and max(chromas) <= 58:
        feel = "soft-pastel"
    elif max(chromas) <= 48 and spread <= 30:
        feel = "calm"
    elif cool_share >= .6 and lum >= 48 and not any(c > 52 and (h < 85 or h >= 330) for h, c in zip(hues, chromas)):
        feel = "fresh"
    elif warm_share >= .7 and max(chromas) <= 78:
        feel = "warm-earthy"
    elif loud >= 1:
        feel = "accent-led"
    else:
        feel = "vintage-muted"
    return {"temp": temp, "light": light, "energy": energy, "contrast": contrast, "feel": feel}


def line(n, ids, cols, only_hex):
    if only_hex:
        return " ".join(cols[i]["hex"] for i in ids)
    t = traits([cols[i]["hex"] for i in ids])
    parts = [f'{cols[i]["name"]} {cols[i]["hex"]} (CMYK {"/".join(map(str, cols[i]["cmyk"]))})' for i in ids]
    return f"{n:03d} [{t['feel']}; {t['temp']}, {t['light']}, {t['energy']}, {t['contrast']} contrast]  " + "; ".join(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show"); s.add_argument("number", type=int)
    g = sub.add_parser("groups"); g.add_argument("--markdown", action="store_true"); g.add_argument("--ids", action="store_true", help="also list the plate numbers in each group")
    for name in ("find", "list"):
        p = sub.add_parser(name)
        p.add_argument("--size", type=int, choices=(2, 3, 4))
        p.add_argument("--limit", type=int, default=12)
        if name == "find":
            p.add_argument("--feel", choices=sorted(FEELS))
            p.add_argument("--temp", choices=("warm", "cool", "mixed", "neutral"))
            p.add_argument("--light", choices=("light", "mid", "dark"))
            p.add_argument("--energy", choices=("vivid", "moderate", "muted"))
            p.add_argument("--contrast", choices=("high", "mid", "low"))
            p.add_argument("--near", help="hex colour; keep combinations with a colour within --delta")
            p.add_argument("--delta", type=float, default=18.0, help="CIE76 distance between hex values (default 18)")
    for p in sub.choices.values():
        if p.prog.endswith(("show", "find", "list")):
            p.add_argument("--format", choices=("text", "colors"), default="text")
    a = ap.parse_args()
    cols, combos = load()
    if a.cmd == "groups":
        members = {k: [] for k in FEELS}
        for n, ids in combos.items():
            members[traits([cols[i]["hex"] for i in ids])["feel"]].append(n)
        for k, why in FEELS.items():
            row = f"- **{k}** ({len(members[k])}): {why}" if a.markdown else f"{k:14s} {len(members[k]):3d}  {why}"
            print(row)
            if a.ids:
                print("  plates " + ", ".join(str(n) for n in members[k]) if a.markdown else "  " + " ".join(str(n) for n in members[k]))
        return
    only_hex = a.format == "colors"
    if a.cmd == "show":
        if a.number not in combos:
            sys.exit("no such combination: choose 1 to 348")
        print(line(a.number, combos[a.number], cols, only_hex))
        return
    if a.limit < 1:
        ap.error("--limit must be at least 1")
    if a.cmd == "find" and a.delta < 0:
        ap.error("--delta must not be negative")
    near = None
    if a.cmd == "find" and a.near:
        if not re.fullmatch(r"#?[0-9a-fA-F]{6}", a.near):
            ap.error("--near needs a hex colour like #E8325D")
        near = lab_of_hex(a.near)
    wanted = {k: getattr(a, k, None) for k in ("feel", "temp", "light", "energy", "contrast")}
    shown = 0
    for n in (SIZE_RANGES[a.size] if a.size else range(1, 349)):
        ids = combos[n]
        hexes = [cols[i]["hex"] for i in ids]
        if near and not any(math.dist(near, lab_of_hex(h)) <= a.delta for h in hexes):
            continue
        t = traits(hexes)
        if any(v and t[k] != v for k, v in wanted.items()):
            continue
        print(line(n, ids, cols, only_hex))
        shown += 1
        if shown >= a.limit:
            break
    if not shown:
        print("no match; loosen a filter or widen --delta", file=sys.stderr)


if __name__ == "__main__":
    main()
