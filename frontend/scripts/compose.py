#!/usr/bin/env python3
"""compose.py: draw an abstract or geometric SVG composition in a palette, for a hero, a section or a social image. Standard library only.

    python3 compose.py bauhaus --design design.md --seed 7 --size 1200x800 > hero.svg
    python3 compose.py fields --colors "#091111,#11C2CA,#FE7E81,#131D1D" > fields.svg

Styles: bauhaus (a grid of quarter circles, half circles and squares), fields (two or three soft colour fields on the ground, after
colour-field painting), arcs (concentric rings pushed off-centre), lines (a field of parallel lines bent by one wave).
Colours: --design reads the `colors:` line of a design.md (surface, accent, second, third, panel); --colors is "surface,accent[,second,third]" and needs at least two.
The same seed gives the same picture. The SVG has a title and desc; put it in an <img> with alt text or inline with aria-hidden when decorative.
"""
import argparse
import math
import random
import re
import sys


def read_colors(a):
    if a.colors:
        names = ("surface", "accent", "second", "third")
        given = a.colors.split(",")
        if len(given) < 2:
            sys.exit("--colors needs at least a surface and an accent: surface,accent[,second,third]")
        return dict(zip(names, given))
    text = open(a.design).read()
    line = re.search(r"^colors:\s*\{(.*)\}\s*$", text, re.M)
    if not line:
        sys.exit("no `colors:` line in " + a.design)
    return dict(re.findall(r'([\w-]+):\s*"(#[0-9A-Fa-f]{6})"', line.group(1)))


def bauhaus(r, W, H, c):
    cols = max(3, W // 200)
    cell = W / cols
    rows = math.ceil(H / cell)
    palette = [c.get("accent"), c.get("second", c["accent"]), c.get("third", c["accent"]), c.get("panel", c["surface"])]
    out = []
    for y in range(rows):
        for x in range(cols):
            x0, y0, s = x * cell, y * cell, cell
            fill = r.choice(palette)
            kind = r.choice(("quarter", "half", "square", "circle", "empty"))
            rot = r.choice((0, 90, 180, 270))
            if kind == "quarter":
                shape = f'<path d="M{x0},{y0} h{s} a{s},{s} 0 0 1 -{s},{s} z" transform="rotate({rot} {x0 + s / 2} {y0 + s / 2})"/>'
            elif kind == "half":
                shape = f'<path d="M{x0},{y0 + s / 2} a{s / 2},{s / 2} 0 0 1 {s},0 z" transform="rotate({rot} {x0 + s / 2} {y0 + s / 2})"/>'
            elif kind == "square":
                shape = f'<rect x="{x0 + s * .15}" y="{y0 + s * .15}" width="{s * .7}" height="{s * .7}"/>'
            elif kind == "circle":
                shape = f'<circle cx="{x0 + s / 2}" cy="{y0 + s / 2}" r="{s * .38}"/>'
            else:
                continue
            out.append(f'<g fill="{fill}">{shape}</g>')
    return "\n".join(out)


def fields(r, W, H, c):
    names = [k for k in ("accent", "second", "third", "label", "line", "panel", "ink") if k in c and c[k] != c["surface"]]
    colors = [c[k] for k in names[:3]]
    while len(colors) < 3:
        colors.append(colors[-1])
    r.shuffle(colors)
    n = 3
    out, y = [], H * .08
    for i in range(n):
        h = H * (.84 / n) - H * .03
        inset = W * r.uniform(.08, .16)
        out.append(f'<rect x="{inset:.0f}" y="{y:.0f}" width="{W - 2 * inset:.0f}" height="{h:.0f}" rx="{W * .004:.0f}" fill="{colors[i % len(colors)]}" opacity="{r.uniform(.78, .95):.2f}"/>')
        y += h + H * .03
    return "\n".join(out)


def arcs(r, W, H, c):
    cx, cy = W * r.uniform(.3, .7), H * r.uniform(.35, .65)
    cols = [c.get("accent"), c.get("second", c["accent"]), c.get("third", c["accent"]), c.get("panel", c["surface"])]
    out = []
    n = r.randint(6, 9)
    for i in range(n, 0, -1):
        rad = (max(W, H) * .62) * i / n
        out.append(f'<circle cx="{cx + (n - i) * W * .012:.0f}" cy="{cy - (n - i) * H * .012:.0f}" r="{rad:.0f}" fill="{cols[i % len(cols)]}"/>')
    return "\n".join(out)


def lines(r, W, H, c):
    n = 48
    amp, period, phase = H * r.uniform(.07, .13), r.uniform(.8, 1.8), r.uniform(0, 6.28)
    out = []
    for i in range(n):
        y = H * .08 + (H * .84) * i / (n - 1)
        pts = " ".join(f"{x:.0f},{y + amp * math.sin(period * x / W * 6.28 + phase) * math.sin(math.pi * i / (n - 1)):.1f}" for x in range(0, int(W) + 1, 20))
        colour = c.get("accent") if i % 12 == 0 else c.get("second", c["accent"]) if i % 12 == 6 else c.get("label", c.get("ink", c["accent"]))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{2 if i % 6 == 0 else 1}" opacity="{1 if i % 6 == 0 else .4}"/>')
    return "\n".join(out)


STYLES = {"bauhaus": bauhaus, "fields": fields, "arcs": arcs, "lines": lines}


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("style", choices=sorted(STYLES))
    ap.add_argument("--design")
    ap.add_argument("--colors")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--size", default="1200x800")
    a = ap.parse_args(argv)
    if not (a.design or a.colors):
        ap.error("give --design or --colors")
    W, H = (int(v) for v in a.size.split("x"))
    c = read_colors(a)
    body = STYLES[a.style](random.Random(a.seed), W, H, c)
    print(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d" preserveAspectRatio="xMidYMid slice">'
          f'<title id="t">Abstract {a.style} composition</title><desc id="d">Decorative geometric artwork in the page palette</desc>'
          f'<rect width="{W}" height="{H}" fill="{c["surface"]}"/>\n{body}\n</svg>')
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
