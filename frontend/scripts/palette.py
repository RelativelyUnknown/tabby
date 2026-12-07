#!/usr/bin/env python3
"""palette.py: build a checked colour palette from one hue and a strategy, in OKLCH. Standard library only.

    python3 palette.py --hue 200 --strategy complementary --mode dark --chroma bold [--format json|design|diagram]

--hue         0 to 360 (OKLCH hue: 30 red, 70 orange, 100 yellow, 145 green, 200 teal, 250 blue, 300 violet, 350 pink)
--strategy    achromatic (neutrals + one accent) | mono | analogous | complementary | split | triad
--mode        dark | light
--chroma      quiet | calm | bold (how saturated the accent is; the neutrals stay almost grey, tinted toward the hue)

Prints tokens (surface, panel, ink, label, line, accent, accent-text, on-accent, second, third) as hex. Lightness carries the structure and one
accent carries the colour, so a page reads in greyscale first. Every pair is checked: ink on surface 7:1, label on surface 4.5:1,
accent-text on surface 4.5:1, on-accent on accent 4.5:1, and exit code 2 if one fails. Formats: json (default), design (a design.md
`colors:` line) and diagram (the `theme` object of a diagrams spec).
"""
import argparse
import json
import math
import sys

CHROMA = {"quiet": 0.05, "calm": 0.10, "bold": 0.19}
OFFSETS = {"achromatic": (), "mono": (), "analogous": (30, -30), "complementary": (180,), "split": (150, 210), "triad": (120, 240)}


def oklch_to_rgb(L, C, h):
    a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    l_, m_, s_ = L + 0.3963377774 * a + 0.2158037573 * b, L - 0.1055613458 * a - 0.0638541728 * b, L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)


def in_gamut(rgb):
    return all(-1e-4 <= c <= 1 + 1e-4 for c in rgb)


def to_hex(L, C, h):
    """Linear sRGB to hex, lowering chroma until the colour fits the sRGB gamut."""
    while C > 0 and not in_gamut(oklch_to_rgb(L, C, h)):
        C -= 0.002
    lin = [min(1.0, max(0.0, c)) for c in oklch_to_rgb(L, max(C, 0), h)]
    enc = [12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055 for c in lin]
    return "#" + "".join(f"{round(c * 255):02X}" for c in enc)


def lum(hexv):
    r, g, b = (int(hexv[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def lift(L, hue, C, surface, need, dark):
    """Move lightness away from the surface until the colour reaches `need`:1 against it."""
    step = 0.01 if dark else -0.01
    for _ in range(60):
        hexv = to_hex(L, C, hue)
        if ratio(hexv, surface) >= need:
            return hexv
        L = min(0.98, max(0.1, L + step))
    return to_hex(L, C, hue)


def build(hue, strategy, mode, chroma):
    dark = mode == "dark"
    tint = 0.012 if strategy != "achromatic" else 0.004
    surface = to_hex(0.17 if dark else 0.985, tint, hue)
    panel = to_hex(0.22 if dark else 0.955, tint * 1.2, hue)
    line = to_hex(0.34 if dark else 0.86, tint * 1.5, hue)
    ink = lift(0.95 if dark else 0.2, hue, tint, surface, 7.0, not dark)
    label = lift(0.72 if dark else 0.45, hue, tint * 1.5, surface, 4.5, dark)
    c = CHROMA[chroma] * (0.85 if dark else 1.0)  # a dark ground makes the same chroma glare
    accent = to_hex(0.74 if dark else 0.55, c, hue)
    accent_text = lift(0.74 if dark else 0.5, hue, c, surface, 4.5, dark)
    on_accent = "#0B0B0B" if ratio("#0B0B0B", accent) >= ratio("#FFFFFF", accent) else "#FFFFFF"
    out = {"surface": surface, "panel": panel, "line": line, "ink": ink, "label": label, "accent": accent, "accent-text": accent_text, "on-accent": on_accent}
    for name, off in zip(("second", "third"), OFFSETS[strategy]):
        # the other hues stay subordinate: less chroma and a step away in lightness, so one accent leads
        out[name] = to_hex(0.62 if dark else 0.66, c * 0.55, (hue + off) % 360)
    if strategy == "mono":
        out["second"] = to_hex(0.58 if dark else 0.72, c * 0.8, hue)
    return out


def checks(p):
    pairs = (("ink", "surface", 7.0), ("label", "surface", 4.5), ("accent-text", "surface", 4.5), ("on-accent", "accent", 4.5))
    return [(a, b, round(ratio(p[a], p[b]), 1), need) for a, b, need in pairs]


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hue", type=float, required=True)
    ap.add_argument("--strategy", choices=sorted(OFFSETS), default="achromatic")
    ap.add_argument("--mode", choices=("dark", "light"), default="dark")
    ap.add_argument("--chroma", choices=sorted(CHROMA), default="calm")
    ap.add_argument("--format", choices=("json", "design", "diagram"), default="json")
    a = ap.parse_args(argv)
    p = build(a.hue % 360, a.strategy, a.mode, a.chroma)
    failed = [(x, y, r, n) for x, y, r, n in checks(p) if r < n]
    for x, y, r, n in checks(p):
        print(f"{'FAIL' if r < n else 'ok  '} {x} on {y}: {r}:1 (needs {n}:1)", file=sys.stderr)
    if a.format == "design":
        print("colors: {" + ", ".join(f'{k}: "{v}"' for k, v in p.items()) + "}")
    elif a.format == "diagram":
        print(json.dumps({"accent": p["accent"], "surface": p["surface"], "ink": p["ink"]}))
    else:
        print(json.dumps(p, indent=2))
    return 2 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
