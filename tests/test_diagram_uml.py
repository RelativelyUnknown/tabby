import json, pathlib, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent / "diagrams" / "assets" / "diagram"
EX = ROOT / "examples"


def build(spec):
    with tempfile.TemporaryDirectory() as d:
        s, o = pathlib.Path(d) / "s.json", pathlib.Path(d) / "o.svg"
        s.write_text(json.dumps(spec))
        r = subprocess.run(["node", str(ROOT / "make.mjs"), str(s), str(o)], capture_output=True, text=True)
        if r.returncode:
            return r, None, None
        c = subprocess.run([sys.executable, str(ROOT / "check.py"), str(o)], capture_output=True, text=True)
        return r, o.read_text(), c


def example(name):
    return json.loads((EX / f"uml-{name}.json").read_text())


@unittest.skipUnless(shutil.which("node"), "node not installed")
class UmlExamples(unittest.TestCase):
    def test_every_example_builds_and_passes_the_checker(self):
        for name in ("state", "activity", "class", "usecase", "component", "deployment", "sequence"):
            with self.subTest(name):
                r, svg, c = build(example(name))
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(c.returncode, 0, c.stdout + c.stderr)
                self.assertIn(f'data-uml="{name}"', svg)

    def test_committed_svgs_are_current(self):
        for name in ("state", "activity", "class", "usecase", "component", "deployment", "sequence"):
            with self.subTest(name):
                _, svg, _ = build(example(name))
                self.assertEqual(svg, (EX / f"uml-{name}.svg").read_text(), "run make.mjs on the example and commit the svg")

    def test_notation_markers(self):
        _, svg, _ = build(example("class"))
        self.assertIn("-mdf)", svg)          # composition: filled diamond at the whole
        self.assertIn("-mt)", svg)           # realization: hollow triangle
        self.assertIn('stroke-dasharray="6 5"', svg)  # realization is dashed
        _, seq, _ = build(example("sequence"))
        self.assertIn("data-lifeline", seq)
        self.assertIn('data-uml="return"', seq)

    def test_square_look_keeps_uml_shapes_rounded(self):
        spec = example("state")
        spec["theme"] = {"radius": 0, "icons": False}
        _, svg, c = build(spec)
        node = svg.split('data-node="c"')[1].split("</g>")[0]
        self.assertIn('rx="12"', node)       # the notation needs a rounded state

    def test_case_is_kept(self):
        _, svg, _ = build(example("state"))
        self.assertIn("pay / charge()", svg)


@unittest.skipUnless(shutil.which("node"), "node not installed")
class UmlChecks(unittest.TestCase):
    def fails(self, spec, rule):
        r, _, c = build(spec)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(c.returncode, 2, c.stdout)
        self.assertIn(rule, c.stdout)

    def test_state_machine_without_initial_node(self):
        spec = example("state")
        spec["nodes"] = [n for n in spec["nodes"] if n["id"] != "i"]
        spec["edges"] = [e for e in spec["edges"] if e["from"] != "i"]
        self.fails(spec, "uml-initial")

    def test_final_node_with_an_exit(self):
        spec = example("state")
        spec["edges"].append({"from": "f", "to": "s", "uml": "transition", "route": "h"})
        self.fails(spec, "uml-final")

    def test_decision_without_guards(self):
        spec = example("activity")
        for e in spec["edges"]:
            if e["from"] == "d":
                e.pop("label")
        self.fails(spec, "uml-guard")

    def test_wrong_connector_for_the_type(self):
        spec = example("state")
        spec["edges"][1]["uml"] = "composition"
        self.fails(spec, "uml-edge")

    def test_wrong_shape_for_the_type(self):
        spec = example("class")
        spec["nodes"][0] = dict(spec["nodes"][0], shape="actor")
        self.fails(spec, "uml-shape")

    def test_include_without_its_stereotype(self):
        spec = example("usecase")
        for e in spec["edges"]:
            if e.get("uml") == "include":
                e["label"] = "uses"
        self.fails(spec, "uml-edge")

    def test_generalization_cycle(self):
        spec = example("class")
        spec["edges"] += [{"from": "cp", "to": "o", "uml": "generalization", "route": "hv"}, {"from": "o", "to": "cp", "uml": "generalization", "route": "hv"}]
        r, _, c = build(spec)
        self.assertIn("uml-cycle", (c.stdout if c else r.stderr))

    def test_unknown_uml_kind_and_shape_are_named(self):
        spec = example("state")
        spec["edges"][0]["uml"] = "wibble"
        r, _, _ = build(spec)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("known:", r.stderr)
        spec = example("state")
        spec["nodes"][0]["shape"] = "blob"
        r, _, _ = build(spec)
        self.assertIn("known:", r.stderr)

    def test_sequence_errors_are_named(self):
        spec = example("sequence")
        spec["messages"][0]["to"] = "nobody"
        r, _, _ = build(spec)
        self.assertIn("unknown participant", r.stderr)


if __name__ == "__main__":
    unittest.main()
