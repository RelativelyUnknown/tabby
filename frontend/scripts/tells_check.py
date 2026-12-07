#!/usr/bin/env python3
"""tells_check.py: grep a project's HTML, templates and CSS for the known AI-default tells and check token contrast. Stdlib only.

    python3 tells_check.py <file or folder> [...]      a design.md in the list has its `colors:` front matter checked too

FAIL (exit 2): text pairs under 4.5:1 in a `:root` token block, gradient text, `outline: none` with no `:focus-visible` rule.
WARN: an <img> without alt, width or height, three or more tables, repeated equal three-column grids, a whole page with no image, SVG or icon, or with no transition or animation, `transition: all`, Inter as the only family, caps tracked eyebrows, one radius on everything, 01/02/03 numbering.
A warning is a decision to defend in the brief, not a ban. Judgment (hierarchy, fit, voice) is not here; look at the page.
"""
import pathlib
import re
import sys

EXT = {".html", ".htm", ".css", ".j2", ".jinja", ".jinja2", ".svelte", ".vue", ".md"}
TEXT = ("ink", "text", "fg", "label", "muted")
SURFACE = ("surface", "bg", "background", "zone", "paper")


def lum(hexcolor):
    h = hexcolor.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def token_blocks(css):
    """Each `:root{...}` block as {name: hex}."""
    out = []
    for body in re.findall(r":root\s*\{([^}]*)\}", css):
        out.append({m[0]: m[1] for m in re.findall(r"--([\w-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b", body)})
    return out


def design_md_tokens(text):
    """The `colors: {name: "#hex", ...}` line in the front matter of a design.md."""
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    line = re.search(r"^colors:\s*\{([^}]*)\}", m.group(1), re.M) if m else None
    return {k: v for k, v in re.findall(r"([\w-]+)\s*:\s*[\"']?(#[0-9a-fA-F]{3,6})\b", line.group(1))} if line else {}


def contrast_findings(tokens, where):
    found = []
    for name, fg in tokens.items():
        if name.startswith("on-"):
            bg = tokens.get(name[3:])
            pairs = [(name, name[3:], fg, bg)] if bg else []
        elif any(name.startswith(t) for t in TEXT):
            pairs = [(name, s, fg, tokens[s]) for s in tokens if any(s.startswith(k) for k in SURFACE)]
        else:
            pairs = []
        for a, b, x, y in pairs:
            r = ratio(x, y)
            if r < 4.5:
                found.append(("FAIL", where, f"contrast: --{a} on --{b} is {r:.1f}:1, under 4.5:1"))
    return found


def check(path):
    text = path.read_text(errors="ignore")
    f = []
    if path.suffix == ".md":
        if path.name.lower() == "design.md":
            f += contrast_findings(design_md_tokens(text), str(path))
        return f
    if path.suffix == ".css" or "<style" in text:
        for block in token_blocks(text):
            f += contrast_findings(block, f"{path}")
    if re.search(r"background-clip\s*:\s*text", text):
        f.append(("FAIL", str(path), "gradient text (background-clip: text): emphasis is weight or size"))
    if re.search(r"outline\s*:\s*(none|0)\b", text) and ":focus-visible" not in text:
        f.append(("FAIL", str(path), "outline removed and no :focus-visible rule: keyboard focus is invisible"))
    if re.search(r"<body\b", text) and re.search(r"<(main|section|header)\b", text):  # a whole page, not a fragment
        if not re.search(r"<(img|svg|picture|video|canvas)\b|<use\b|background(?:-image)?\s*:[^;}]*url\(", text, re.I):
            f.append(("WARN", str(path), "no image, SVG, icon or logo: add a mark and one visual that belongs to the subject (interfaces/visuals-and-motion.md)"))
        if not re.search(r"\btransition\s*:|\banimation\s*:|@keyframes|\btransition-", text) and not re.search(r"<link[^>]+\.css", text):
            f.append(("WARN", str(path), "no transition or animation: add hover, focus and entrance motion that honours prefers-reduced-motion"))
    if len(re.findall(r"<table\b", text)) >= 3:
        f.append(("WARN", str(path), "three or more <table>s: keep the lookups, give the rest another shape (refuse.md, Sameness of structure)"))
    if len(re.findall(r"grid-template-columns\s*:\s*(?:repeat\(\s*3\s*,\s*(?:1fr|minmax)|1fr\s+1fr\s+1fr)", text)) >= 2:
        f.append(("WARN", str(path), "two or more equal three-column grids: vary the layout between sections"))
    bare = [t for t in re.findall(r"<img\b[^>]*>", text, re.I) if not re.search(r"(?<![\w-])alt\s*=", t, re.I) or not re.search(r"(?<![\w-])width\s*=", t, re.I) or not re.search(r"(?<![\w-])height\s*=", t, re.I)]
    if bare:
        f.append(("WARN", str(path), f"{len(bare)} <img> without alt, width or height: the page jumps while it loads and a screen reader skips it"))
    if re.search(r"transition\s*:\s*all\b", text):
        f.append(("WARN", str(path), "transition: all; name the properties that animate"))
    if re.search(r"text-transform\s*:\s*uppercase", text) and re.search(r"letter-spacing\s*:\s*0?\.(1|15|2)\d*em", text):
        f.append(("WARN", str(path), "caps tracked label (eyebrow): the heading carries its own weight"))
    radii = re.findall(r"border-radius\s*:\s*([\d.]+(?:px|rem))", text)
    if len(radii) >= 6 and len(set(radii)) == 1:
        f.append(("WARN", str(path), f"one radius ({radii[0]}) on {len(radii)} elements: vary it by role"))
    if len(re.findall(r">\s*0[1-9]\s*<", text)) >= 3:
        f.append(("WARN", str(path), "01/02/03 numbering where order carries no meaning"))
    return f


def main(argv):
    files = []
    for a in argv or ["."]:
        p = pathlib.Path(a)
        files += [q for q in ([p] if p.is_file() else p.rglob("*")) if q.suffix in EXT and "node_modules" not in q.parts and ".git" not in q.parts]
    findings = [x for p in sorted(files) for x in check(p)]
    families = set()
    for p in files:
        for m in re.findall(r"font-family\s*:\s*([^;}]+)", p.read_text(errors="ignore")):
            first = m.split(",")[0].strip().strip("'\"").lower()
            if first and not first.startswith(("var(", "inherit", "system-ui", "-apple", "ui-")) and first not in ("monospace", "ui-monospace", "sfmono-regular", "menlo", "consolas"):
                families.add(first)
    if families == {"inter"}:
        findings.append(("WARN", ".", "Inter is the only family: say in the brief why, or pair a display face with a text face"))
    for level, where, msg in findings:
        print(f"{level} {where}: {msg}")
    print(f"{len(files)} file(s), {sum(1 for f in findings if f[0] == 'FAIL')} fail, {sum(1 for f in findings if f[0] == 'WARN')} warn")
    return 2 if any(f[0] == "FAIL" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
