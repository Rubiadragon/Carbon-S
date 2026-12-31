import re
import unittest
from pathlib import Path

from benchmark import compare

ROOT = Path(__file__).resolve().parents[1]


class Documentation(unittest.TestCase):
    def test_links(self):
        for base in (ROOT, ROOT / "docs"):
            for page in base.glob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                    if link.startswith(("http://", "https://")):
                        continue
                    path, _, anchor = link.partition("#")
                    target = page.parent / path if path else page
                    self.assertTrue(target.is_file(), (page, link))
                    if anchor:
                        headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                        self.assertIn(anchor, [s.lower().replace(" ", "-") for s in headings])

    def test_language_pairs(self):
        for base in (ROOT, ROOT / "docs"):
            for page in base.glob("*.md"):
                if not page.name.startswith("README.") and not page.name.endswith(".en.md"):
                    self.assertTrue(page.with_suffix(".en.md").is_file(), page)
        home = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(home, (ROOT / "README.en.md").read_text(encoding="utf-8"))
        self.assertIn("[简体中文](README.zh-CN.md)", home)
        self.assertIn("[English](README.md)", (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"))
        for file in ("README.md", "README.zh-CN.md"):
            text = (ROOT / file).read_text(encoding="utf-8")
            for item in ("10¹³", "10¹²", "1,048,576", "8,192", "2,048", "python3 run.py"):
                self.assertIn(item, text)

    def test_load_table(self):
        rows = list(compare())
        self.assertEqual(rows, [(0, 5, 1, "-"), (1, 6, 0, "-"), (2, 7, 0, "input.0")])
        fixture = (ROOT / "examples/pressure.csv").read_text().splitlines()[1:]
        self.assertEqual(fixture, [",".join(map(str, row)) for row in rows])
