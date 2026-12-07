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
        code, clean = run(PROSE, str(fx / "clean.md"), "--strict")
        self.assertEqual(code, 0, clean)


if __name__ == "__main__":
    unittest.main()
