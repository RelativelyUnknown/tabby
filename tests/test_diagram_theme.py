import json, pathlib, shutil, subprocess, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent / "diagrams" / "assets" / "diagram"
SPEC = {"id": "t", "title": "T", "nodes": [{"id": "a", "name": "A", "role": "r", "icon": "server", "x": 144, "y": 160},
                                           {"id": "b", "name": "B", "role": "q", "x": 420, "y": 160}],
        "edges": [{"from": "a", "to": "b", "label": "go", "kind": "main"}]}


def build(theme, **first_node):
    spec = dict(SPEC, theme=theme, nodes=[dict(SPEC["nodes"][0], **first_node), SPEC["nodes"][1]])
    with tempfile.TemporaryDirectory() as d:
        s = pathlib.Path(d) / "s.json"
        s.write_text(json.dumps(spec))
        r = subprocess.run(["node", str(ROOT / "make.mjs"), str(s)], capture_output=True, text=True)
    return r


@unittest.skipUnless(shutil.which("node"), "node not installed")
class DiagramTheme(unittest.TestCase):
    def test_shape_keys_apply(self):
        r = build({"accent": "#B7791F", "surface": "#F3EDE0", "ink": "#1E2B24", "font": "Georgia",
                   "radius": 0, "border": 2, "borderColor": "ink", "icons": False, "labels": "mono"})
        self.assertEqual(r.returncode, 0, r.stderr)
        svg = r.stdout
        self.assertNotIn('rx="14"', svg)
        self.assertNotIn('rx="24"', svg)
        self.assertIn('stroke-width="2"', svg)
        self.assertIn('stroke="var(--ink)"', svg)
        node = svg.split('data-node="a"')[1].split("</g>")[0]
        self.assertNotIn("<path", node)  # no icon glyph
        self.assertIn("serif", svg.split("</style>")[0])

    def test_default_look_unchanged(self):
        svg = build(None).stdout
        self.assertIn('rx="14"', svg)

    def test_square_look_keeps_animation_hooks(self):
        # animate.mjs reads the first two rects of a node; icons off must keep the second one
        svg = build({"radius": 0, "icons": False, "accent": "#B7791F", "surface": "#F3EDE0", "ink": "#1E2B24"}).stdout
        node = svg.split('data-node="a"')[1].split("</g>")[0]
        self.assertGreaterEqual(node.count("<rect"), 2)

    def test_change_is_readable_without_colour(self):
        for change in ("added", "removed", "changed", "moved"):
            svg = build(None, change=change).stdout
            node = svg.split('data-node="a"')[1].split('data-node="b"')[0]
            self.assertIn(f">{change.upper()}</text>", node)
            self.assertEqual("stroke-dasharray" in node, change == "removed")

    def test_unknown_change_is_refused(self):
        r = build(None, change="deleted")
        self.assertEqual(r.returncode, 1)
        self.assertIn('unknown change "deleted"', r.stderr)


if __name__ == "__main__":
    unittest.main()
