#!/usr/bin/env python3
"""tells_check.py: grep a project's HTML, templates and CSS for the known AI-default tells and check token contrast. Stdlib only.

    python3 tells_check.py <file or folder> [...]      a design.md in the list has its `colors:` front matter checked too

FAIL (exit 2): text pairs under 4.5:1 in a `:root` token block, gradient text, `outline: none` with no `:focus-visible` rule.
WARN: 100vh heights or 100vw widths, drawn window dots, middle-dot or arrow template punctuation, a form with no action stopped in JavaScript, pure #000 or #fff outside the tokens, an <svg> with no aria-hidden or label, animation with no reduced-motion rule, autoplay video without muted, an emoji as an icon, a skipped heading level, a page with no lang, title or meta description, justified text without hyphens, two sticky top-0 elements, tabindex above 0, an empty form action, an <img> without alt, width or height, three or more tables, three sections built the same way, a flat page with no depth, an embedded diagram whose accent differs from the page's, repeated equal three-column grids, a whole page with no image, SVG or icon, or with no transition or animation, `transition: all`, Inter as the only family, caps tracked eyebrows, one radius on everything, 01/02/03 numbering.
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
    kinds = [tuple(dict.fromkeys(re.findall(r"<(ul|ol|dl|table|figure|form|pre|blockquote)\b", sec))) for sec in text.split("<section")[1:]]
    for i in range(len(kinds) - 2):
        if kinds[i] and kinds[i] == kinds[i + 1] == kinds[i + 2]:
            f.append(("WARN", str(path), f"three sections in a row are built the same way ({', '.join(kinds[i])}): vary the layout and presentation, tables included (refuse.md, Sameness of structure)"))
            break
    if re.search(r"<body\b", text) and re.search(r"<(main|section)\b", text) and not re.search(r"box-shadow|(?:linear|radial|conic)-gradient|transform\s*:", text):
        f.append(("WARN", str(path), "flat page: no shadow, gradient or transform anywhere; add the depth, scale or motion the subject earns (interfaces/eye-candy.md)"))
    for src in re.findall(r"<img\b[^>]*\bsrc=[\"']([^\"':]+\.svg)[\"']", text):
        svg = path.parent / src
        a, b = (re.search(r"--accent\s*:\s*(#[0-9a-fA-F]{6})", t) for t in (text, svg.read_text(errors="ignore") if svg.is_file() else ""))
        if a and b and a.group(1).lower() != b.group(1).lower():
            f.append(("WARN", str(path), f"{src} uses accent {b.group(1)} but the page uses {a.group(1)}: build the diagram with the page's theme (diagrams/style.md, Where the look comes from)"))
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
    if re.search(r"(?<![\w-])(?:min-)?height\s*:\s*100vh\b", text) and not re.search(r"100[ds]vh", text):
        f.append(("WARN", str(path), "height 100vh: a phone's toolbar covers the bottom; use 100dvh or 100svh"))
    if re.search(r"width\s*:\s*100vw\b", text):
        f.append(("WARN", str(path), "width 100vw adds a horizontal scrollbar; use 100% and overflow-x: clip on html and body"))
    if re.search(r"#ff5f56|#ffbd2e|#27c93f|#ff5f57|#28c840", text, re.I):
        f.append(("WARN", str(path), "traffic-light dots: a drawn window frame; use a real screenshot or no frame"))
    if re.search(r">[^<>]*\S\s·\s\S[^<>]*\s·\s\S[^<>]*<", text) or re.search(r"<a\b[^>]*>[^<]*\s?[→›»]\s*</a>", text):
        f.append(("WARN", str(path), "template punctuation: meta strings joined with middle dots or an arrow glued to link text"))
    for form in re.findall(r"<form\b[^>]*>", text, re.I):
        if re.search(r"\b(?:action|hx-post|hx-get|hx-put|hx-delete|hx-patch|data-action|method)\s*=", form, re.I):
            continue
        fid = re.search(r"\bid\s*=\s*[\"']?([\w-]+)", form, re.I)
        if fid and re.search(rf"{re.escape(fid.group(1))}[^;]{{0,160}}(?:preventDefault|return false)|(?:preventDefault|return false)[^;]{{0,160}}{re.escape(fid.group(1))}", text):
            f.append(("WARN", str(path), "a form with no action that is stopped in JavaScript: if it prints success with no request behind it, it lies; wire it or label it a sample"))
            break
    outside = re.sub(r":root\s*\{[^}]*\}|\[data-theme[^\]]*\]\s*\{[^}]*\}", "", text)
    if re.search(r"(?:color|background(?:-color)?|border(?:-color)?)\s*:\s*(?:#000(?:000)?|#fff(?:fff)?)\s*[;}\"']", outside, re.I):
        f.append(("WARN", str(path), "pure #000 or #fff outside the tokens: tint toward the page's hue"))
    svgs = re.findall(r"<svg\b[^>]*>(?!\s*<title)", text, re.I)
    if [t for t in svgs if not re.search(r"aria-hidden|aria-label|role\s*=", t, re.I)]:
        f.append(("WARN", str(path), "an <svg> with no aria-hidden, aria-label or role: hide decoration, name meaning"))
    if re.search(r"@keyframes|animation\s*:", text) and "prefers-reduced-motion" not in text and "<link" not in text:
        f.append(("WARN", str(path), "animation with no prefers-reduced-motion fallback"))
    if [v for v in re.findall(r"<video\b[^>]*>", text, re.I) if re.search(r"\bautoplay\b", v, re.I) and not re.search(r"\bmuted\b", v, re.I)]:
        f.append(("WARN", str(path), "autoplay video without muted: browsers block it and it surprises users"))
    if re.search(r"<(?:button|a|li|h[1-4])\b[^>]*>\s*[\U0001F300-\U0001FAFF\u2600-\u27BF]", text):
        f.append(("WARN", str(path), "an emoji standing in for an icon: use one icon set or none"))
    levels = [int(n) for n in re.findall(r"<h([1-6])\b", text, re.I)]
    if any(b - a_ > 1 for a_, b in zip(levels, levels[1:])):
        f.append(("WARN", str(path), "a heading level is skipped (h2 to h4): screen readers navigate by level"))
    if re.search(r"<body\b", text) and re.search(r"<(main|section|header)\b", text):
        miss = [n for n, ok in (("lang on <html>", re.search(r"<html\b[^>]*\blang\s*=", text, re.I)), ("<title>", re.search(r"<title\b", text, re.I)), ("a meta description", re.search(r"<meta\b[^>]*name\s*=\s*[\"']description", text, re.I))) if not ok]
        if miss:
            f.append(("WARN", str(path), "page without " + ", ".join(miss)))
    if re.search(r"text-align\s*:\s*justify", text) and "hyphens" not in text:
        f.append(("WARN", str(path), "justified text without hyphens: auto: it leaves rivers of white space"))
    if len(re.findall(r"position\s*:\s*sticky\s*;\s*top\s*:\s*0\b", text)) >= 2:
        f.append(("WARN", str(path), "two position: sticky; top: 0 elements: the second slides under the first; offset it by the first's height"))
    if re.search(r"tabindex\s*=\s*[\"']?[1-9]", text):
        f.append(("WARN", str(path), "tabindex above 0: tab order should be reading order"))
    if re.search(r"<form\b[^>]*\baction\s*=\s*[\"'](?:#)?[\"']", text, re.I):
        f.append(("WARN", str(path), "a form with action=\"#\" or an empty action sends nowhere"))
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
