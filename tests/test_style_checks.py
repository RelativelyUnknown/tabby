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

    def test_focus_visible_rule_clears_outline_finding(self):
        code, out = run(TELLS, self.page("a{outline:none}a:focus-visible{outline:2px solid}"))
        self.assertEqual(code, 0, out)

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


if __name__ == "__main__":
    unittest.main()
