import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools/eval"))
import size  # noqa: E402


class Size(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = pathlib.Path(self.tmp.name)
        self.cwd = root / "home/cwd"
        self.trace = root / "trace/t.jsonl"
        self.trace.parent.mkdir()
        self.write("app/main.py", "a = 1\n")
        for cmd in (["init", "-q"], ["add", "-A"], ["-c", "user.email=e@example.com", "-c", "user.name=e", "commit", "-qm", "base"]):
            subprocess.run(["git", *cmd], cwd=self.cwd, check=True)

    def write(self, path, text):
        p = self.cwd / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def run_with(self, usage):
        self.trace.write_text(json.dumps({"type": "result", "usage": usage}, separators=(",", ":")) + "\n")
        return size.measure({"tracePath": str(self.trace), "costUsd": 0.03, "judgeCostUsd": 0.01})

    def test_counts_source_and_tests_apart_and_leaves_the_judge_out(self):
        self.write("app/loans.py", "x = 1\n\ny = 2\n")
        self.write("app/services.py", "z = 1\n")
        self.write("tests/test_loans.py", "def test():\n    pass\n")
        self.write("uv.lock", "noise\n" * 50)
        got = self.run_with({"output_tokens": 90, "output_tokens_details": {"thinking_tokens": 40}})
        self.assertEqual((got["source"], got["tests"], got["output"], got["thinking"], got["agentUsd"]), (4, 2, 90, 40, 0.02))
        self.assertEqual((got["files"], got["kind"], got["largest"]), (3, 1, 2))

    def test_a_missing_folder_still_gives_the_cost(self):
        self.assertEqual(size.measure({"tracePath": "/nowhere/trace/t", "costUsd": 0.03}), {"agentUsd": 0.03})


if __name__ == "__main__":
    unittest.main()
