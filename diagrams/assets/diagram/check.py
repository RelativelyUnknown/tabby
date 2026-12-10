#!/usr/bin/env python3
"""check.py: mechanical checks for a static diagram (SVG). Python standard library only.

    python3 check.py diagram.svg [more.svg] [--json]

Exit 0: no failures (warnings may print). Exit 2: at least one failure. Exit 1: a file could not be read.

It reads the structure `make.mjs` writes: <g data-node>, <rect data-box>, <path data-edge="a>b">,
<g data-pill="a>b">, <g data-zone>. A hand-drawn SVG without those still gets the accessibility,
viewBox, text-size and contrast checks; the geometry checks need the data attributes.

Rules (FAIL unless marked WARN):
  a11y-title        role="img", aria-labelledby, a first-child <title> and a <desc>, both non-empty
  viewbox           every node, zone, label and line point lies inside the viewBox
  diagonal          a straight line segment that is neither horizontal nor vertical
  node-overlap      two node boxes overlap
  edge-through-node a line crosses a node box that is not one of its two ends
  pill-clearance    a label overlaps a node, or sits closer than 16 px to its arrowhead
  pill-overlap      a label overlaps another label, or sits on a connector it does not name
  tiny-text         text below 10 px as shown in a README or docs column (at most 1040 px wide): a wider viewBox
                    shrinks every label, so a 10.5 px label in a 1220-wide picture shows at 9 px
  budget            more than 9 nodes, 12 connections or 2 focal nodes (UML pictures: 16 and 24)
  uml-*             when the <svg> has data-uml="<type>": connectors and shapes that belong to the type (uml-edge, uml-shape);
                    state and activity: one initial node with nothing entering it, a final node with nothing leaving it,
                    decisions with two or more guarded exits, every state reachable (uml-initial, uml-final, uml-guard, uml-orphan);
                    class: no generalization cycle; use case: actors reach only use cases, include and extend carry their
                    stereotype; deployment: every artifact is deployed; sequence: a lifeline per participant, dashed returns
  contrast          a token pair below its minimum, in light or in dark
  port-corner (WARN) a connector meets a node within 8 px of a corner
  port-crowd (WARN) two connectors meet one side of a node less than 12 px apart
  grid (WARN)       a node box that is off the 4 px grid
"""
import json
import re
import sys
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
ARROW = 12          # arrowhead length used by make.mjs
CLEAR = ARROW + 4   # a label keeps this far from the arrowhead
MAX_NODES, MAX_EDGES, MAX_FOCAL = 9, 12, 2
UML_MAX_NODES, UML_MAX_EDGES = 16, 24   # UML pictures carry more elements; past this, split by package or by scenario
# UML 2.5.1: which connectors and node shapes belong to which diagram type
UML_EDGES = {
    "class": {"association", "navigable", "dependency", "generalization", "realization", "aggregation", "composition"},
    "state": {"transition"},
    "activity": {"flow"},
    "usecase": {"association", "include", "extend", "generalization", "dependency"},
    "component": {"dependency", "realization", "association", "navigable"},
    "deployment": {"association", "deploy", "manifest", "dependency"},
}
UML_SHAPES = {
    "class": {"class"},
    "state": {"initial", "final", "state", "decision", "bar"},
    "activity": {"initial", "final", "flowfinal", "action", "decision", "merge", "bar"},
    "usecase": {"actor", "usecase"},
    "component": {"component", "class"},
    "deployment": {"node", "artifact", "component"},
    "sequence": {"actor", "participant"},
}
MIN_TEXT = 10
PORT_CORNER = 8     # a connector meets a node this far from a corner at least
PORT_GAP = 12       # two connectors meet one side of a node this far apart at least
SHOWN_WIDTH = 1040  # the widest common README or docs column (GitHub's is about 1000 px); wider pictures shrink to it


def tag(el):
    return el.tag.replace(SVG, "")


def num(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def rect_of(g):
    for el in g.iter():
        if tag(el) == "rect":
            return (num(el.get("x")), num(el.get("y")), num(el.get("width")), num(el.get("height")))
    return None


def overlap(a, b, shrink=0.0):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return ax + shrink < bx + bw and bx + shrink < ax + aw and ay + shrink < by + bh and by + shrink < ay + ah


def dist_point_rect(px, py, r):
    x, y, w, h = r
    dx = max(x - px, 0, px - (x + w))
    dy = max(y - py, 0, py - (y + h))
    return (dx * dx + dy * dy) ** 0.5


def parse_path(d):
    """Return (segments, end). A segment is (x1, y1, x2, y2, cmd). Supports M H V L Q (absolute)."""
    toks = re.findall(r"[MHVLQ]|-?\d*\.?\d+", d)
    i, cx, cy, segs, cmd = 0, 0.0, 0.0, [], None
    while i < len(toks):
        if toks[i] in "MHVLQ":
            cmd = toks[i]
            i += 1
        if cmd == "M":
            cx, cy = float(toks[i]), float(toks[i + 1]); i += 2; cmd = "L"; first = True
            segs.append((cx, cy, cx, cy, "M"))
        elif cmd == "H":
            x = float(toks[i]); i += 1; segs.append((cx, cy, x, cy, "H")); cx = x
        elif cmd == "V":
            y = float(toks[i]); i += 1; segs.append((cx, cy, cx, y, "V")); cy = y
        elif cmd == "L":
            x, y = float(toks[i]), float(toks[i + 1]); i += 2; segs.append((cx, cy, x, y, "L")); cx, cy = x, y
        elif cmd == "Q":
            x, y = float(toks[i + 2]), float(toks[i + 3]); i += 4; segs.append((cx, cy, x, y, "Q")); cx, cy = x, y
        else:
            break
    return [s for s in segs if s[4] != "M"], (cx, cy), segs[0][:2] if segs else (0, 0)


def seg_hits_rect(s, r, shrink=1.0):
    x1, y1, x2, y2, _ = s
    x, y, w, h = r
    x += shrink; y += shrink; w -= 2 * shrink; h -= 2 * shrink
    if w <= 0 or h <= 0:
        return False
    return min(x1, x2) < x + w and max(x1, x2) > x and min(y1, y2) < y + h and max(y1, y2) > y


def lum(hexv):
    h = hexv.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


PAIRS = [  # (foreground, background, minimum, what)
    ("ink", "surface", 7.0, "title and names"), ("ink", "node", 7.0, "names on a node"),
    ("ink", "accent-tint", 7.0, "names on the focal node"), ("label", "surface", 4.5, "subtitle and labels"),
    ("label", "zone", 4.5, "zone label"), ("label", "node", 4.5, "role text"), ("accent-text", "surface", 4.5, "accent label text"), ("accent", "surface", 3.0, "the main flow line"),
    ("tile-ink", "tile", 3.0, "icon on a tile"), ("on-accent", "accent", 3.0, "icon on the focal tile"),
    ("line", "surface", 3.0, "connector lines"), ("line", "zone", 3.0, "connector lines on a zone"),
]


def css_vars(style):
    light = re.search(r":root\{([^}]*)\}", style)
    dark = re.search(r"prefers-color-scheme:\s*dark\)\s*\{\s*:root\{([^}]*)\}", style)
    def vars_of(m):
        return dict(re.findall(r"--([a-z-]+):\s*(#[0-9A-Fa-f]{3,6})", m.group(1))) if m else {}
    lv = vars_of(light)
    dv = dict(lv)
    dv.update(vars_of(dark))
    return lv, (dv if dark else None)


def check_uml(root, uml, nodes, edges, edge_uml, shapes, pill_text, add):
    ends = [(k.split(">", 1), edge_uml.get(k)) for k, _ in edges]
    for k, s in shapes.items():
        if uml in UML_SHAPES and s not in UML_SHAPES[uml]:
            add("FAIL", "uml-shape", f"node {k}: shape \"{s}\" does not belong in a {uml} diagram (allowed: {', '.join(sorted(UML_SHAPES[uml]))})")
    for (a, b), u in ends:
        if uml in UML_EDGES and u and u not in UML_EDGES[uml]:
            add("FAIL", "uml-edge", f"{a}>{b}: \"{u}\" is not a {uml} relationship (allowed: {', '.join(sorted(UML_EDGES[uml]))})")
    out_of = lambda n: [(a, b, u) for (a, b), u in ends if a == n]
    into = lambda n: [(a, b, u) for (a, b), u in ends if b == n]
    if uml in ("state", "activity"):
        inits = [k for k, s in shapes.items() if s == "initial"]
        if len(inits) != 1:
            add("FAIL", "uml-initial", f"{len(inits)} initial nodes; a {uml} diagram has exactly one (the filled circle)")
        for k in inits:
            if into(k):
                add("FAIL", "uml-initial", f"initial node {k} has an incoming connector")
            if not out_of(k):
                add("FAIL", "uml-initial", f"initial node {k} has no outgoing connector")
        finals = [k for k, s in shapes.items() if s in ("final", "flowfinal")]
        for k in finals:
            if out_of(k):
                add("FAIL", "uml-final", f"final node {k} has an outgoing connector")
        if not finals:
            add("WARN", "uml-final", "no final node; say whether the flow ends or runs forever")
        for k, s in shapes.items():
            if s == "decision":
                outs = out_of(k)
                if len(outs) < 2:
                    add("FAIL", "uml-guard", f"decision {k} has {len(outs)} exits; a decision needs two or more")
                for a, b, _ in outs:
                    lab = pill_text.get(f"{a}>{b}", "")
                    if not re.fullmatch(r"\[.+\]|else", lab):
                        add("FAIL", "uml-guard", f"exit {a}>{b} of a decision needs a [guard] label (or else)")
        seen, todo = set(inits), list(inits)
        while todo:
            for _, b, _ in out_of(todo.pop()):
                if b not in seen:
                    seen.add(b); todo.append(b)
        for k in shapes:
            if inits and k not in seen:
                add("WARN", "uml-orphan", f"{k} cannot be reached from the initial node")
    if uml == "class":
        gen = {}
        for (a, b), u in ends:
            if u == "generalization":
                gen.setdefault(a, []).append(b)
        def cyc(n, path):
            if n in path:
                return True
            return any(cyc(m, path | {n}) for m in gen.get(n, []))
        for n in gen:
            if cyc(n, frozenset()):
                add("FAIL", "uml-cycle", f"generalization cycle through {n}")
                break
    if uml == "usecase":
        for (a, b), u in ends:
            sa, sb = shapes.get(a), shapes.get(b)
            if u in ("include", "extend"):
                if sa != "usecase" or sb != "usecase":
                    add("FAIL", "uml-edge", f"{a}>{b}: {u} joins two use cases")
                if pill_text.get(f"{a}>{b}", "").strip("«»<> ").lower() != u:
                    add("FAIL", "uml-edge", f"{a}>{b}: label the {u} connector «{u}»")
            if u == "association" and "actor" in (sa, sb) and not ({sa, sb} == {"actor", "usecase"}):
                add("FAIL", "uml-edge", f"{a}>{b}: an actor is associated with a use case, not with another {sb if sa == 'actor' else sa}")
    if uml == "deployment":
        for k, s in shapes.items():
            if s == "artifact" and not any(u in ("deploy", "manifest") for _, _, u in into(k) + out_of(k)):
                add("WARN", "uml-orphan", f"artifact {k} is not deployed on any node")
    if uml == "sequence":
        lifelines = {el.get("data-lifeline") for el in root.iter() if el.get("data-lifeline")}
        for k in nodes:
            if k not in lifelines:
                add("FAIL", "uml-lifeline", f"participant {k} has no lifeline")
        for el in root.iter():
            u = el.get("data-uml")
            if tag(el) == "g" and u in ("return", "create"):
                if not any(tag(x) == "path" and x.get("stroke-dasharray") for x in el):
                    add("FAIL", "uml-message", f"a {u} message is drawn dashed")


def check(path):
    findings = []  # (level, rule, detail)
    add = lambda lvl, rule, det: findings.append((lvl, rule, det))
    root = ET.parse(path).getroot()
    if tag(root) != "svg":
        raise ValueError("not an SVG")

    # accessibility
    labelled = (root.get("aria-labelledby") or "").split()
    kids = [k for k in root if tag(k) != "style"]
    first = kids[0] if kids else None
    ids = {el.get("id"): el for el in root.iter() if el.get("id")}
    if root.get("role") != "img":
        add("FAIL", "a11y-title", 'the <svg> needs role="img"')
    if not labelled or any(i not in ids for i in labelled):
        add("FAIL", "a11y-title", "aria-labelledby must name the ids of a <title> and a <desc>")
    else:
        for i in labelled:
            if not "".join(ids[i].itertext()).strip():
                add("FAIL", "a11y-title", f"#{i} is empty")
    if first is None or tag(first) != "title":
        add("FAIL", "a11y-title", "<title> must be the first child of <svg>")
    if not any(tag(el) == "desc" for el in root.iter()):
        add("FAIL", "a11y-title", "missing <desc>")

    vb = [num(v) for v in (root.get("viewBox") or "0 0 0 0").split()]
    vbox = (vb[0], vb[1], vb[2], vb[3]) if len(vb) == 4 else (0, 0, 0, 0)

    nodes, zones, pills, edges = {}, [], {}, []
    edge_uml, shapes, pill_text = {}, {}, {}
    uml = root.get("data-uml")
    for g in root.iter():
        t = tag(g)
        if g.get("data-ghost"):
            continue
        if t == "g" and g.get("data-node"):
            r = rect_of(g)
            if r:
                nodes[g.get("data-node")] = (r, g.get("data-focal") == "1")
        elif t == "g" and g.get("data-zone"):
            r = rect_of(g)
            if r:
                zones.append(r)
        elif t == "g" and g.get("data-pill"):
            r = rect_of(g)
            if r:
                pills[g.get("data-pill")] = r
        elif t == "path" and g.get("data-edge"):
            edges.append((g.get("data-edge"), g.get("d") or ""))
            if g.get("data-uml"):
                edge_uml[g.get("data-edge")] = g.get("data-uml")
        if t == "g" and g.get("data-node") and g.get("data-shape"):
            shapes[g.get("data-node")] = g.get("data-shape")
        if t == "g" and g.get("data-pill"):
            pill_text[g.get("data-pill")] = "".join("".join(x.itertext()) for x in g if tag(x) == "text").strip()

    # viewBox containment
    def inside(r, what):
        x, y, w, h = r
        if x < vbox[0] or y < vbox[1] or x + w > vbox[0] + vbox[2] or y + h > vbox[1] + vbox[3]:
            add("FAIL", "viewbox", f"{what} leaves the viewBox")
    for k, (r, _) in nodes.items():
        inside(r, f"node {k}")
    for r in zones:
        inside(r, "a zone")
    for k, r in pills.items():
        inside(r, f"label {k}")

    parsed = {}
    for key, d in edges:
        segs, end, start = parse_path(d)
        parsed[key] = (segs, end, start)
        for s in segs:
            for (px, py) in ((s[0], s[1]), (s[2], s[3])):
                if px < vbox[0] or py < vbox[1] or px > vbox[0] + vbox[2] or py > vbox[1] + vbox[3]:
                    add("FAIL", "viewbox", f"connector {key} leaves the viewBox")
                    break
            if s[4] == "L" and abs(s[0] - s[2]) > 0.5 and abs(s[1] - s[3]) > 0.5:
                add("FAIL", "diagonal", f"connector {key} has a diagonal segment; use right angles")

    # node overlap
    names = list(nodes)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if overlap(nodes[names[i]][0], nodes[names[j]][0]):
                add("FAIL", "node-overlap", f"{names[i]} and {names[j]} overlap")

    # connectors against nodes
    for key, (segs, end, start) in parsed.items():
        ends = set(key.split(">"))
        for name, (r, _) in nodes.items():
            if name in ends:
                continue
            if any(s[4] in "HVL" and seg_hits_rect(s, r) for s in segs):
                add("FAIL", "edge-through-node", f"connector {key} passes behind {name}")

    # ports: where a connector meets its node
    ports = {}
    for key, (segs, end, start) in parsed.items():
        src, _, dst = key.partition(">")
        for name, pt in ((src, start), (dst, end)):
            if name not in nodes:
                continue
            x, y, w, h = nodes[name][0]
            d = {"left": abs(pt[0] - x), "right": abs(pt[0] - (x + w)), "top": abs(pt[1] - y), "bottom": abs(pt[1] - (y + h))}
            side = min(d, key=d.get)
            if d[side] > 6:
                continue  # not on the border: leave it to the other checks
            along = pt[1] if side in ("left", "right") else pt[0]
            lo, hi = (y, y + h) if side in ("left", "right") else (x, x + w)
            if min(along - lo, hi - along) < PORT_CORNER:
                add("WARN", "port-corner", f"connector {key} meets {name} within {PORT_CORNER} px of a corner; use the middle of the side")
            ports.setdefault((name, side), []).append((along, key))
    for (name, side), pts in ports.items():
        pts.sort()
        for (a, ka), (b, kb) in zip(pts, pts[1:]):
            if b - a < PORT_GAP and ka != kb:
                add("WARN", "port-crowd", f"connectors {ka} and {kb} meet the {side} of {name} only {b - a:.0f} px apart (needs {PORT_GAP}); spread them or merge the routes")

    # labels
    for key, r in pills.items():
        for name, (nr, _) in nodes.items():
            if overlap(r, nr):
                add("FAIL", "pill-clearance", f"label {key} overlaps node {name}")
        if key in parsed:
            ex, ey = parsed[key][1]
            if dist_point_rect(ex, ey, r) < CLEAR:
                add("FAIL", "pill-clearance", f"label {key} is within {CLEAR} px of its arrowhead; widen the gap or shorten the label")

    # a label must not cover another label or another connector (it masks the line it sits on)
    keys = list(pills)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            if overlap(pills[keys[i]], pills[keys[j]]):
                add("FAIL", "pill-overlap", f"labels {keys[i]} and {keys[j]} overlap")
    for key, r in pills.items():
        for other, (segs, _, _) in parsed.items():
            if other != key and any(s[4] in "HVL" and seg_hits_rect(s, r, shrink=0.0) for s in segs):
                add("FAIL", "pill-overlap", f"label {key} sits on connector {other}")

    # text, at the size it is shown
    scale = min(1.0, SHOWN_WIDTH / vbox[2]) if vbox[2] > 0 else 1.0
    for el in root.iter():
        if tag(el) == "text":
            fs = num(el.get("font-size"), 99)
            if fs * scale < MIN_TEXT:
                shown = f" ({fs * scale:.1f} px when the {vbox[2]:g}-wide picture is shown {SHOWN_WIDTH} px wide; stack it or split it)" if scale < 1 else ""
                add("FAIL", "tiny-text", f"text \"{''.join(el.itertext())[:20]}\" is {fs:g} px{shown}")

    # budget
    max_nodes, max_edges = (UML_MAX_NODES, UML_MAX_EDGES) if uml else (MAX_NODES, MAX_EDGES)
    if len(nodes) > max_nodes:
        add("FAIL", "budget", f"{len(nodes)} nodes (max {max_nodes}); split into an overview and a detail picture")
    if len(edges) > max_edges:
        add("FAIL", "budget", f"{len(edges)} connections (max {max_edges})")
    focal = sum(1 for _, f in nodes.values() if f)
    if focal > MAX_FOCAL:
        add("FAIL", "budget", f"{focal} focal nodes (max {MAX_FOCAL}); accent only what the reader must see first")

    if uml:
        check_uml(root, uml, nodes, edges, edge_uml, shapes, pill_text, add)

    # grid
    for k, (r, _) in nodes.items():
        if any(abs(v / 4 - round(v / 4)) > 1e-6 for v in r):
            add("WARN", "grid", f"node {k} is off the 4 px grid")

    # contrast
    style = " ".join("".join(el.itertext()) for el in root.iter() if tag(el) == "style")
    lv, dv = css_vars(style)
    for theme, v in (("light" if dv else "theme", lv), ("dark", dv)):
        if not v:
            continue
        for fg, bg, mn, what in PAIRS:
            if fg in v and bg in v:
                c = ratio(v[fg], v[bg])
                if c < mn:
                    add("FAIL", "contrast", f"{theme}: --{fg} on --{bg} is {c:.1f}:1, needs {mn:g}:1 ({what})")
    return findings


def main(argv):
    as_json = "--json" in argv
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 1
    code, report = 0, {}
    for f in files:
        try:
            found = check(f)
        except (OSError, ET.ParseError, ValueError) as err:
            print(f"ERROR {f}: {err}")
            code = max(code, 1) if code != 2 else 2
            continue
        report[f] = found
        fails = [x for x in found if x[0] == "FAIL"]
        if not as_json:
            for lvl, rule, det in found:
                print(f"{lvl} {rule} {f}: {det}")
            if not found:
                print(f"OK {f}")
        if fails:
            code = 2
    if as_json:
        print(json.dumps({f: [dict(level=a, rule=b, detail=c) for a, b, c in v] for f, v in report.items()}, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
