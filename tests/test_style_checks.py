import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TELLS = ROOT / "frontend/scripts/tells_check.py"
PROSE = ROOT / "docs/scripts/prose_check.py"


def run(script, *args):
    r = subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True)
    return r.returncode, r.stdout


class Tells(unittest.TestCase):
    def page(self, css):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "a.css").write_text(css)
        return str(d)

    def test_low_contrast_token_pair_fails(self):
        code, out = run(TELLS, self.page(":root{--surface:#ffffff;--ink:#aaaaaa}"))
        self.assertEqual(code, 2)
        self.assertIn("contrast: --ink on --surface", out)

    def test_good_contrast_passes(self):
        code, out = run(TELLS, self.page(":root{--surface:#ffffff;--ink:#14171f;--accent:#2f5bea;--on-accent:#ffffff}"))
        self.assertEqual(code, 0, out)

    def test_gradient_text_and_hidden_focus_fail(self):
        code, out = run(TELLS, self.page("h1{background-clip:text}a{outline:none}"))
        self.assertEqual(code, 2)
        self.assertIn("gradient text", out)
        self.assertIn("keyboard focus", out)

    def test_structure_warnings_fire_and_clean_page_is_silent(self):
        d = pathlib.Path(tempfile.mkdtemp())
        bad = d / "bad.html"
        bad.write_text('<html><body><main><h2>A</h2><h4>B</h4></main><style>p{text-align:justify}.a{position:sticky;top:0}.b{position:sticky;top:0}</style></body></html>')
        good = d / "good.html"
        good.write_text('<html lang="en"><head><title>T</title><meta name="description" content="d"></head><body><main><h1>A</h1><h2>B</h2><img src="a.png" alt="x" width="1" height="1"><style>a{transition:color .2s}@media (prefers-reduced-motion:reduce){a{transition:none}}</style></main></body></html>')
        _, out = run(TELLS, str(bad))
        for k in ("heading level is skipped", "page without lang", "without hyphens", "two position: sticky"):
            self.assertIn(k, out)
        _, out = run(TELLS, str(good))
        for k in ("heading level", "page without", "hyphens", "sticky"):
            self.assertNotIn(k, out)

    def test_tabindex_and_empty_form_action_warn(self):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "a.html").write_text('<form action="#"><input tabindex="2"></form>')
        _, out = run(TELLS, str(d / "a.html"))
        self.assertIn("tabindex above 0", out)
        self.assertIn("empty action", out)

    def test_focus_visible_rule_clears_outline_finding(self):
        code, out = run(TELLS, self.page("a{outline:none}a:focus-visible{outline:2px solid}"))
        self.assertEqual(code, 0, out)

    def test_hallmark_derived_checks_fire_and_a_clean_page_is_silent(self):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "bad.html").write_text(
            "<style>.hero{min-height:100vh;width:100vw;color:#000}@keyframes a{}</style>"
            "<div style='background:#ff5f56'></div><p>A &middot; B</p><p>Read · Write · Ship</p>"
            "<form id=f><button>Join</button></form><script>f.onsubmit=e=>e.preventDefault()</script>"
            "<svg width=2></svg><video autoplay src=a.mp4></video><button>\U0001F680 Go</button>")
        (d / "good.html").write_text(
            "<style>:root{--ink:#000}.hero{min-height:100dvh;width:100%}@media (prefers-reduced-motion:reduce){*{animation:none}}</style>"
            "<form action='/join' method=post><button>Join</button></form><svg aria-hidden=true></svg>"
            "<video autoplay muted src=a.mp4></video>")
        code, out = run(TELLS, str(d / "bad.html"))
        for text in ("100vh", "100vw", "traffic-light", "template punctuation", "no action", "pure #000", "<svg>", "reduced-motion", "autoplay video", "emoji"):
            self.assertIn(text, out)
        code, out = run(TELLS, str(d / "good.html"))
        self.assertNotIn("WARN", out)

    def test_reviewer_cases_no_false_positives(self):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "ok.html").write_text(
            "<style>.a{min-height:100vh;min-height:100dvh}.b{line-height:100vh}</style>"
            "<form hx-delete='/x'><button>Go</button></form><script>document.onkeydown=e=>e.preventDefault()</script>")
        code, out = run(TELLS, str(d / "ok.html"))
        self.assertNotIn("100vh", out)
        self.assertNotIn("no action", out)
        (d / "line.css").write_text(".b{line-height:100vh}")
        self.assertNotIn("100vh", run(TELLS, str(d / "line.css"))[1])

    def test_inter_only_and_transition_all_warn_without_failing(self):
        code, out = run(TELLS, self.page("body{font-family:Inter,sans-serif}a{transition:all .2s}"))
        self.assertEqual(code, 0)
        self.assertIn("transition: all", out)
        self.assertIn("Inter is the only family", out)


    def test_design_md_front_matter_is_checked(self):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "design.md").write_text('---\ncolors: {surface: "#ffffff", ink: "#bbbbbb"}\n---\nText\n')
        code, out = run(TELLS, str(d / "design.md"))
        self.assertEqual(code, 2)
        self.assertIn("--ink on --surface", out)
        (d / "design.md").write_text('---\ncolors: {surface: "#ffffff", ink: "#14171f"}\n---\nText\n')
        self.assertEqual(run(TELLS, str(d / "design.md"))[0], 0)

    def test_same_shape_sections_flat_page_and_mismatched_diagram_accent_warn(self):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "d.svg").write_text("<svg><style>:root{--accent:#2F5BEA}</style></svg>")
        head = "<!doctype html><html lang=en><head><title>t</title><meta name=description content=d><style>:root{--accent:#83609D}%s</style></head><body><main><h1>a</h1>%s</main></body></html>"
        sec = "<section><h2>x</h2><ul><li>a</li></ul></section>"
        bad = head % ("", sec * 3 + '<img src="d.svg" alt=x width=1 height=1>')
        (d / "bad.html").write_text(bad)
        _, out = run(TELLS, str(d / "bad.html"))
        self.assertIn("built the same way", out)
        self.assertIn("flat page", out)
        self.assertIn("uses accent #2F5BEA", out)
        ok = head % (".c{box-shadow:0 2px 8px #0003}", sec + "<section><h2>y</h2><table></table></section>" + sec + '<img src="d.svg" alt=x width=1 height=1>')
        (d / "ok.html").write_text(ok.replace("#83609D", "#2F5BEA"))
        _, out = run(TELLS, str(d / "ok.html"))
        for gone in ("built the same way", "flat page", "uses accent"):
            self.assertNotIn(gone, out)

    def test_linked_stylesheet_counts_toward_the_page(self):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "s.css").write_text(".c{box-shadow:0 2px 8px #0003;transition:opacity .2s}")
        page = '<!doctype html><html lang=en><head><title>t</title><meta name=description content=d><meta name=viewport content="width=device-width,initial-scale=1"><link rel=stylesheet href="/static/s.css"></head><body><main><h1>a</h1><svg aria-hidden=true></svg><section>x</section></main></body></html>'
        (d / "p.html").write_text(page)
        _, out = run(TELLS, str(d))
        self.assertNotIn("flat page", out)
        (d / "s.css").write_text(".c{color:red}")
        _, out = run(TELLS, str(d))
        self.assertIn("flat page", out)

    def test_accessibility_basics_ported_from_axe_and_html_validate_warn(self):
        d = pathlib.Path(tempfile.mkdtemp())
        bad = ('<!doctype html><html lang=en><head><title>t</title><meta name=description content=d><meta name=viewport content="width=device-width,user-scalable=no"></head>'
               '<body><section><h1>a</h1><h1>b</h1><input type=text placeholder=Email><div onclick="go()">Go</div><a href="/x">click here</a><button></button>'
               '<p id=x></p><p id=x></p><style>.s{font-size:10px;animation:a 1s}</style></section></body></html>')
        (d / "bad.html").write_text(bad)
        _, out = run(TELLS, str(d / "bad.html"))
        for want in ("no <main>", "<h1> elements", "blocks pinch zoom", "no <label for>", "used as a button", "click here", "empty <button>", "duplicate id", "under 12px"):
            self.assertIn(want, out)
        good = ('<!doctype html><html lang=en><head><title>t</title><meta name=description content=d><meta name=viewport content="width=device-width,initial-scale=1"></head>'
                '<body><main><h1>a</h1><label for=e>Email</label><input id=e type=email><button type=submit>Send</button></main></body></html>')
        (d / "good.html").write_text(good)
        _, out = run(TELLS, str(d / "good.html"))
        for gone in ("no <main>", "<h1> elements", "pinch zoom", "no <label for>", "used as a button", "empty <button>", "duplicate id"):
            self.assertNotIn(gone, out)


class Prose(unittest.TestCase):
    def doc(self, text):
        f = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False)
        f.write(text)
        f.close()
        return f.name

    def test_flags_filler_with_line_numbers(self):
        code, out = run(PROSE, self.doc("# Setup\n\nJust run the tool. It is simply powerful.\n"))
        self.assertEqual(code, 0)
        self.assertIn(":3: filler: Just", out)
        self.assertIn("cluster of signals", out)

    def test_ignores_code(self):
        code, out = run(PROSE, self.doc("# Setup\n\n```\njust simply run\n```\nUse `just` here.\n"))
        self.assertNotIn("filler", out)

    def test_strict_exits_one_and_budget_reports(self):
        f = self.doc("# Title Case Heading Here\n\nWord " * 30)
        code, out = run(PROSE, f, "--strict", "--budget", "10")
        self.assertEqual(code, 1)
        self.assertIn("over budget", out)
        self.assertIn("title-case heading", out)

    def test_not_x_but_y_and_bold_lead(self):
        code, out = run(PROSE, self.doc("# Notes\n\nIt's not just a tool, it helps.\n\n- **Fast:** really\n- **Small:** tiny\n- **Free:** yes\n"))
        self.assertIn("not-x-but-y", out)
        self.assertIn("bold-lead bullet", out)

    def test_wider_rules_fire_and_clean_rewrite_is_silent(self):
        code, out = run(PROSE, self.doc("# Setup\n\n#### Deep\n\nThere are three steps. Click here to continue; see below.\n"))
        self.assertIn("there is/are", out)
        self.assertIn("directional link text", out)
        self.assertIn("skipped heading level", out)
        code, out = run(PROSE, self.doc("# Setup\n\n## Install\n\nRun three steps. Continue with [the next page](next.md).\n"))
        self.assertNotIn(": there is/are", out)
        self.assertNotIn("directional", out)
        self.assertNotIn("skipped", out)

    def test_copy_mode_flags_second_generation_tells_and_clean_copy_is_silent(self):
        bad = "# Twelve rooms. Three ways to stay.\n\nWe are honest about prices. No forms, no back-and-forth. We book it, ensuring a smooth start. Look no further.\n"
        code, out = run(PROSE, self.doc(bad), "--copy")
        for rule in ("two-fragment heading", "virtue word", "negation run", "-ing rider", "stock line"):
            self.assertIn(rule, out)
        code, out = run(PROSE, self.doc(bad))
        self.assertNotIn("virtue word", out)
        code, out = run(PROSE, self.doc("# Rooms and prices\n\nA double room costs 90 euros a night. Breakfast is 12 euros.\n"), "--copy")
        for rule in ("two-fragment", "virtue", "negation", "rider", "stock"):
            self.assertNotIn(rule, out)

    def test_two_fragment_heading_fires_in_html_copy(self):
        f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False)
        f.write("<h1>Twelve rooms. Three ways to stay.</h1><p>A room costs 90 euros.</p>")
        f.close()
        self.assertIn("two-fragment heading", run(PROSE, f.name)[1])

    def test_staged_run_up_is_flagged_everywhere(self):
        code, out = run(PROSE, self.doc("# Caching\n\nLet's dive in. Here's what you need to know.\n"))
        self.assertIn("staged run-up", out)
        code, out = run(PROSE, self.doc("# Caching\n\nResponses are cached for 60 seconds.\n"))
        self.assertNotIn("run-up", out)

    def test_bold_lead_run_survives_blank_lines_and_reports_first_line(self):
        code, out = run(PROSE, self.doc("# Notes\n\nIntro.\n\n- **A:** one\n\n- **B:** two\n\n- **C:** three\n"))
        self.assertIn(":5: bold-lead bullet", out)

    def test_every_rule_fires_on_bad_fixture_and_none_on_clean(self):
        fx = ROOT / "docs/scripts/fixtures"
        _, bad = run(PROSE, str(fx / "bad.md"))
        for rule in ("filler", "hedge", "not-x-but-y", "there is/are", "directional link text", "bold-lead bullet",
                     "title-case heading", "long sentence", "skipped heading level"):
            self.assertIn(f": {rule}:", bad, rule)
        _, copy = run(PROSE, str(fx / "bad-copy.html"))
        for rule in ("benefit stack", "universal claim", "three-item list"):
            self.assertIn(f": {rule}:", copy, rule)
        code, clean = run(PROSE, str(fx / "clean.md"), "--strict")
        self.assertEqual(code, 0, clean)


    def test_bare_page_warns_about_no_visuals_and_no_motion(self):
        with tempfile.TemporaryDirectory() as d:
            page = pathlib.Path(d, "p.html")
            page.write_text("<!doctype html><html><body><main><h1>Pantry</h1></main></body></html>")
            code, out = run(TELLS, str(page))
            self.assertEqual(code, 0, out)
            self.assertIn("no image, SVG, icon or logo", out)
            self.assertIn("no transition or animation", out)
            page.write_text("<html><body><main><svg></svg><style>a{transition:color .2s}</style></main></body></html>")
            _, out = run(TELLS, str(page))
            self.assertNotIn("no image", out)
            self.assertNotIn("no transition", out)


    def test_markup_is_stripped_before_copy_rules(self):
        with tempfile.TemporaryDirectory() as d:
            page = pathlib.Path(d, "p.html")
            page.write_text("<p>Notes <b>so</b> <i>you</i> stop</p><p>x</p>")  # a rule matches only once tags are gone
            _, out = run(PROSE, str(page))
            self.assertIn("benefit stack", out)
            md = pathlib.Path(d, "a.md")
            md.write_text("Notes so you stop worrying. It serves as a hub and always works.\n")
            _, out = run(PROSE, str(md))
            self.assertIn("copula avoidance", out)
            self.assertNotIn("benefit stack", out)  # copy rules are for pages unless --copy
            _, out = run(PROSE, str(md), "--copy")
            self.assertIn("benefit stack", out)

    def test_page_with_linked_stylesheet_is_not_flagged_for_motion(self):
        with tempfile.TemporaryDirectory() as d:
            page = pathlib.Path(d, "p.html")
            page.write_text('<html><head><link rel="stylesheet" href="a.css"></head><body><main><img src="a.png" alt=""></main></body></html>')
            _, out = run(TELLS, str(page))
            self.assertNotIn("no transition", out)
            page.write_text("<html><body><main><style>@font-face{src:url(a.woff)}</style></main></body></html>")
            _, out = run(TELLS, str(page))
            self.assertIn("no image, SVG", out)  # a font url() is not an image

    def test_table_overuse_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            md = pathlib.Path(d, "a.md")
            md.write_text("# Page\n\n| Name | What |\n| --- | --- |\n| a | b |\n| c | d |\n\nText.\n\n| A | B | C |\n| --- | --- | --- |\n| 1 | 2 | 3 |\n| 4 | 5 | 6 |\n| 7 | 8 | 9 |\n\nMore.\n\n| A | B | C |\n| --- | --- | --- |\n| 1 | 2 | 3 |\n| 4 | 5 | 6 |\n| 7 | 8 | 9 |\n")
            _, out = run(PROSE, str(md))
            for rule in ("many tables", "tiny table"):
                self.assertIn(f": {rule}:", out, rule)
            md.write_text("# Page\n\nText.\n\n| A | B | C |\n| --- | --- | --- |\n| 1 | 2 | 3 |\n| 4 | 5 | 6 |\n| 7 | 8 | 9 |\n" + "\nA short plain line of text.\n" * 12)
            _, out = run(PROSE, str(md))
            self.assertNotIn("table", out.split("words,")[0])
            page = pathlib.Path(d, "p.html")
            page.write_text("<table></table>" * 3)
            _, out = run(TELLS, str(page))
            self.assertIn("three or more <table>s", out)


    def test_fetch_image_licence_filter_and_credit(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("fetch_image", ROOT / "frontend/scripts/fetch_image.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for ok in ("CC BY 2.0", "CC BY-SA 4.0", "CC0", "Public domain"):
            self.assertTrue(mod.licence_ok(ok), ok)
        for bad in ("CC BY-NC 2.0", "CC BY-ND 4.0", "All rights reserved", ""):
            self.assertFalse(mod.licence_ok(bad), bad)
        credit, link = mod.unsplash_credit("Ada L", "https://unsplash.com/@ada")
        self.assertEqual(credit, "Photo by Ada L on Unsplash")
        self.assertIn("utm_source=tabby", link)

    def test_keep_moves_one_file_writes_the_credit_and_deletes_only_candidates(self):
        import json
        with tempfile.TemporaryDirectory() as d:
            c = pathlib.Path(d, "img/candidates")
            c.mkdir(parents=True)
            for n in ("a.jpg", "b.jpg"):
                (c / n).write_bytes(b"x")
                (c / (n + ".json")).write_text(json.dumps({"author": "A", "licence": "CC0", "credit": "A, CC0", "link": "u", "alt": ""}))
            (c / "notes.txt").write_text("keep me")
            r = subprocess.run([sys.executable, str(ROOT / "frontend/scripts/fetch_image.py"), "keep", str(c / "a.jpg"), "--as", str(pathlib.Path(d, "img/hero.jpg")), "--alt", "A jar"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(pathlib.Path(d, "img/hero.jpg").exists())
            self.assertFalse((c / "b.jpg").exists())
            self.assertTrue((c / "notes.txt").exists())  # not a file the script wrote
            self.assertEqual(json.loads(pathlib.Path(d, "img/credits.json").read_text())[0]["alt"], "A jar")
            r = subprocess.run([sys.executable, str(ROOT / "frontend/scripts/fetch_image.py"), "keep", str(c / "notes.txt"), "--as", str(c / "x.jpg")], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)  # a destination inside the candidates folder is refused

    def test_img_without_alt_or_size_warns(self):
        with tempfile.TemporaryDirectory() as d:
            page = pathlib.Path(d, "p.html")
            page.write_text('<img src="a.jpg"><img src="b.jpg" alt="x" width="2" height="1"><img src="c.jpg" alt="x" data-width="2" height="1">')
            _, out = run(TELLS, str(page))
            self.assertIn("2 <img> without alt", out)  # a data-width is not a width


    def test_palette_passes_its_own_contrast_checks_in_every_strategy(self):
        pal = ROOT / "frontend/scripts/palette.py"
        for strategy in ("achromatic", "mono", "analogous", "complementary", "split", "triad"):
            for mode in ("dark", "light"):
                for chroma in ("quiet", "calm", "bold"):
                    for hue in (30, 100, 200, 300):
                        r = subprocess.run([sys.executable, str(pal), "--hue", str(hue), "--strategy", strategy, "--mode", mode, "--chroma", chroma], capture_output=True, text=True)
                        self.assertEqual(r.returncode, 0, f"{strategy} {mode} {chroma} {hue}: {r.stderr}")
        r = subprocess.run([sys.executable, str(pal), "--hue", "250", "--format", "design"], capture_output=True, text=True)
        self.assertRegex(r.stdout, r'^colors: \{surface: "#[0-9A-F]{6}"')
        a = subprocess.run([sys.executable, str(pal), "--hue", "250", "--strategy", "triad"], capture_output=True, text=True).stdout
        b = subprocess.run([sys.executable, str(pal), "--hue", "250", "--strategy", "triad"], capture_output=True, text=True).stdout
        self.assertEqual(a, b)

    def test_compose_is_deterministic_and_has_a_title(self):
        comp = ROOT / "frontend/scripts/compose.py"
        out = [subprocess.run([sys.executable, str(comp), "bauhaus", "--colors", "#101418,#E07A5F,#3D9970,#1B2128", "--seed", "3"], capture_output=True, text=True).stdout for _ in range(2)]
        self.assertEqual(out[0], out[1])
        self.assertIn("<title", out[0])
        other = subprocess.run([sys.executable, str(comp), "bauhaus", "--colors", "#101418,#E07A5F,#3D9970,#1B2128", "--seed", "4"], capture_output=True, text=True).stdout
        self.assertNotEqual(out[0], other)
        one = subprocess.run([sys.executable, str(comp), "fields", "--colors", "#000000"], capture_output=True, text=True)
        self.assertEqual(one.returncode, 1)  # one colour is refused with a message, not a KeyError
        self.assertIn("at least a surface and an accent", one.stderr)
        import xml.dom.minidom
        for style in ("bauhaus", "fields", "arcs", "lines"):
            xml.dom.minidom.parseString(subprocess.run([sys.executable, str(comp), style, "--colors", "#101418,#E07A5F,#3D9970,#1B2128"], capture_output=True, text=True).stdout)
        for style in ("fields", "arcs", "lines"):
            r = subprocess.run([sys.executable, str(comp), style, "--colors", "#101418,#E07A5F"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)


    def test_deal_is_repeatable_respects_kind_and_avoids_recent_picks(self):
        import json
        deal = ROOT / "frontend/scripts/deal.py"
        run_deal = lambda *a: json.loads(subprocess.run([sys.executable, str(deal), *a], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(run_deal("--kind", "software", "--seed", "5", "--no-history"), run_deal("--kind", "software", "--seed", "5", "--no-history"))
        for seed in range(30):
            d = run_deal("--kind", "place", "--seed", str(seed), "--no-history")
            self.assertEqual(d["effects_allowed"], 0)
            self.assertIn(d["hero"], ("place", "photo", "collage", "triptych"))
            self.assertIn(d["character"], ("calm", "refined", "bold"))
        self.assertEqual(run_deal("--kind", "place", "--character", "playful", "--seed", "1", "--no-history")["character"], "playful")
        with tempfile.TemporaryDirectory() as t:
            hist = str(pathlib.Path(t, "h.json"))
            heroes = [run_deal("--kind", "studio", "--history", hist)["hero"] for _ in range(3)]  # no seed: the history applies
            self.assertEqual(len(set(heroes)), 3, heroes)  # the last three heroes are not repeated while others remain
            pathlib.Path(hist).write_text("")  # an empty history is the same as none
            run_deal("--kind", "studio", "--history", hist)
            a = run_deal("--kind", "place", "--seed", "3", "--history", hist)
            self.assertEqual(a, run_deal("--kind", "place", "--seed", "3", "--history", hist))  # a seed repeats the deal
        for seed in range(40):
            d = run_deal("--kind", "service", "--seed", str(seed), "--no-history")
            self.assertNotEqual(d["hero"], "film")
            self.assertIn(d["moments"][0], ("a headline that draws in once, word by word", "one number that counts up when it arrives", "type whose weight changes on hover", "an image revealed by a sliding mask, once"))


class UiLookup(unittest.TestCase):
    U = ROOT / "frontend/scripts/ui_lookup.py"

    def test_data_is_complete_licensed_and_contrast_safe(self):
        import json
        d = ROOT / "frontend/assets/ui-data"
        pal = json.loads((d / "palettes.json").read_text())
        fonts = json.loads((d / "fonts.json").read_text())
        self.assertEqual((len(pal), len(fonts)), (194, 74))
        def rel(h):
            c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
            return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
        ratio = lambda a, b: (max(rel(a), rel(b)) + .05) / (min(rel(a), rel(b)) + .05)
        pairs = (("on_primary", "primary"), ("on_accent", "accent"), ("on_secondary", "secondary"), ("foreground", "background"),
                 ("muted_foreground", "muted"), ("card_foreground", "card"), ("on_destructive", "destructive"))
        count = 0
        for p in pal:
            for a, b in pairs:
                count += 1
                self.assertGreaterEqual(ratio(p[a], p[b]), 4.5, f'{p["product"]} {a} on {b}')
        self.assertEqual(count, 1358)
        for f in fonts:
            self.assertTrue(set(f["licence"]) <= {"OFL", "APACHE2"}, f["name"])
        self.assertTrue((d / "LICENSE-ui-ux-pro-max-MIT.txt").read_text().startswith("MIT License"))

    def test_material_lookup_names_the_look_and_the_display_licence(self):
        code, out = run(self.U, "material", "terminal phosphor", "--limit", "1")
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("terminal ["), out)
        self.assertIn("Martian Mono", out)
        import json
        rows = json.loads((ROOT / "frontend/assets/ui-data/materials.json").read_text())
        self.assertEqual(len(rows), 50)
        self.assertTrue((ROOT / "frontend/assets/ui-data/LICENSE-hallmark-MIT.txt").read_text().startswith("MIT License"))

    def test_product_lookup_finds_the_matching_row_and_adds_palette_and_fonts(self):
        code, out = run(self.U, "product", "legal services", "--limit", "1")
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("Legal Services:"), out)
        self.assertIn("Palette: Legal Services", out)
        self.assertIn("Fonts:", out)

    def test_each_kind_answers_and_nonsense_matches_nothing(self):
        for kind, q in (("fonts", "legal"), ("palette", "fintech"), ("chart", "trend"), ("ux", "form"), ("qss", "theme")):
            code, out = run(self.U, kind, q, "--limit", "1")
            self.assertEqual((code, bool(out.strip())), (0, True), kind)
        code, out = run(self.U, "ux", "zzzzqq")
        self.assertEqual((code, out.strip()), (0, ""))

    def test_bad_limit_is_a_clean_argument_error(self):
        code, out = run(self.U, "ux", "form", "--limit", "0")
        self.assertEqual(code, 2)
        self.assertNotIn("Traceback", out)


class Periods(unittest.TestCase):
    P = ROOT / "frontend/scripts/periods.py"

    def test_data_counts_licences_and_hex(self):
        import json
        d = json.loads((ROOT / "frontend/assets/periods/palettes.json").read_text())["palettes"]
        sets = {s: [p for p in d if p["set"] == s] for s in ("MetBrewer", "lisa")}
        self.assertEqual((len(sets["MetBrewer"]), len(sets["lisa"])), (56, 128))
        for p in d:
            self.assertGreaterEqual(len(p["colours"]), 2)
            for c in p["colours"]:
                self.assertRegex(c, r"^#[0-9a-f]{6}$")
        self.assertTrue(all(p["era"] for p in sets["MetBrewer"]))
        self.assertTrue(all(p["era"] is None for p in sets["lisa"]))
        for f in ("LICENSE-MetBrewer-CC0.md", "LICENSE-lisa-MIT.md"):
            self.assertTrue((ROOT / "frontend/assets/periods" / f).read_text().strip())

    def test_era_matches_the_work_year(self):
        code, out = run(self.P, "show", "met:Monet")
        self.assertEqual(code, 0)
        self.assertIn("impressionist", out)
        self.assertIn("1899", out)
        self.assertIn("ancient", run(self.P, "show", "met:Greek")[1])

    def test_find_filters_exactly_by_era(self):
        code, out = run(self.P, "find", "--era", "ancient", "--limit", "50")
        self.assertEqual(code, 0)
        ids = {l.split()[0] for l in out.strip().splitlines()}
        self.assertEqual(ids, {"met:Greek", "met:Peru1"})

    def test_unknown_id_and_bad_arguments_fail_cleanly(self):
        self.assertEqual(run(self.P, "show", "met:Nope")[0], 1)
        for args in (("find", "--near", "zz"), ("find", "--limit", "0"), ("find", "--delta", "-1")):
            code, out = run(self.P, *args)
            self.assertEqual(code, 2)
            self.assertNotIn("Traceback", out)


class Wada(unittest.TestCase):
    W = ROOT / "frontend/scripts/wada.py"

    def test_data_matches_the_book_counts(self):
        import json
        d = json.loads((ROOT / "frontend/assets/wada/combinations.json").read_text())
        self.assertEqual(len(d["colours"]), 159)
        sizes = [len(v) for v in d["combos"].values()]
        self.assertEqual((sizes.count(2), sizes.count(3), sizes.count(4)), (120, 120, 108))
        for c in d["colours"]:
            self.assertRegex(c["hex"], r"^#[0-9a-f]{6}$")

    def test_show_matches_plate_122_and_rejects_unknown(self):
        code, out = run(self.W, "show", "122")
        self.assertEqual(code, 0)
        for name in ("Carmine", "Cream Yellow", "Benzol Green"):
            self.assertIn(name, out)
        self.assertEqual(run(self.W, "show", "999")[0], 1)

    def test_find_near_keeps_only_close_colours_and_drops_far_ones(self):
        w = self.load_wada()
        query = "#CC1236"
        code, out = run(self.W, "find", "--size", "2", "--near", query, "--limit", "5", "--format", "colors")
        self.assertEqual(code, 0)
        lines = out.strip().splitlines()
        self.assertTrue(lines)
        for line in lines:
            self.assertTrue(any(w.math.dist(w.lab_of_hex(query), w.lab_of_hex(h)) <= 18 for h in line.split()), line)
        # a colour is always within range of itself
        code, out = run(self.W, "find", "--near", "#CC1236", "--delta", "0.5", "--format", "colors")
        self.assertIn("#cc1236", out)
        # a tiny radius around a colour no plate has matches nothing
        r = subprocess.run([sys.executable, str(self.W), "find", "--near", "#00FF00", "--delta", "1"], capture_output=True, text=True)
        self.assertEqual((r.returncode, r.stdout.strip()), (0, ""))
        self.assertIn("no match", r.stderr)

    def load_wada(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("wada", self.W)
        w = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(w)
        return w

    def test_plate_order_follows_the_book(self):
        # checked against the printed plates: 2 and 3 colours left to right, 4 as top, left, right, bottom
        w = self.load_wada()
        cols, combos = w.load()
        name = lambda n: [cols[i]["name"] for i in combos[n]]
        self.assertEqual(name(1), ["English Red", "Cerulian Blue"])
        self.assertEqual(name(122), ["Benzol Green", "Cream Yellow", "Carmine"])
        self.assertEqual(name(241), ["Red Orange", "Dark Medici Blue", "Pale Lemon Yellow", "Isabella Color"])
        self.assertEqual(name(337), ["Vistoris Lake", "Violet Carmine", "Black", "Laelia Pink"])
        # more plates read by eye from the book (a spot check: the other plates rest on a colour match)
        self.assertEqual(name(5), ["Cossack Green", "Vandar Poel's Blue"])
        self.assertEqual(name(19), ["Night Green", "Mars Brown Tobacco"])
        self.assertEqual(name(139), ["Neutral Gray", "Deep Indigo", "Salvia Blue"])
        self.assertEqual(name(208), ["Green Blue", "Sulpher Yellow", "Antwarp Blue"])
        self.assertEqual(name(277), ["Spinel Red", "Dull Violet Black", "Olive", "Rosolanc Purple"])
        self.assertEqual(name(309), ["Golden Yellow", "Apricot Orange", "Vandar Poel's Blue", "Violet Blue"])

    def test_every_feel_group_is_used_and_find_returns_only_that_feel(self):
        w = self.load_wada()
        cols, combos = w.load()
        feels = {w.traits([cols[i]["hex"] for i in ids])["feel"] for ids in combos.values()}
        self.assertEqual(feels, set(w.FEELS))
        for feel in w.FEELS:
            code, out = run(self.W, "find", "--feel", feel, "--limit", "500", "--format", "colors")
            self.assertEqual(code, 0)
            lines = out.strip().splitlines()
            expected = sum(1 for ids in combos.values() if w.traits([cols[i]["hex"] for i in ids])["feel"] == feel)
            self.assertEqual(len(lines), expected, feel)  # the filter drops none that belong
            for line in lines:
                self.assertEqual(w.traits(line.split())["feel"], feel, line)

    def test_light_filter_keeps_only_dark_combinations(self):
        w = self.load_wada()
        cols, combos = w.load()
        code, out = run(self.W, "find", "--light", "dark", "--limit", "500", "--format", "colors")
        self.assertEqual(code, 0)
        expected = sum(1 for ids in combos.values() if w.traits([cols[i]["hex"] for i in ids])["light"] == "dark")
        self.assertEqual(len(out.strip().splitlines()), expected)
        self.assertGreater(expected, 0)

    def test_bad_arguments_exit_cleanly(self):
        for args in (("find", "--near", "red"), ("find", "--near", "#abc"), ("list", "--limit", "0"), ("find", "--delta", "-5")):
            r = subprocess.run([sys.executable, str(self.W), *args], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2, args)
            self.assertNotIn("Traceback", r.stderr)


if __name__ == "__main__":
    unittest.main()
