import pathlib
import re
import unittest

EVALS = pathlib.Path(__file__).resolve().parents[1] / "evals"
BAD = re.compile(r"\(\?[a-zA-Z]+[:)]|\(\?P[<=]|\\[AZz]|\[\[:\w+:\]\]")


class GraderRegexes(unittest.TestCase):
    def test_patterns_use_javascript_syntax(self):
        """The eval runner is JavaScript: inline flags, \\A, \\Z and POSIX classes throw or never match. Use `flags:` and ^ $ instead."""
        bad = []
        for p in sorted(EVALS.glob("*/graders/*.md")):
            for line in p.read_text().split("---")[1].splitlines():
                if line.startswith("pattern:") and BAD.search(line.replace("(?:", "")):
                    bad.append(f"{p.parent.parent.name}/{p.name}")
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
