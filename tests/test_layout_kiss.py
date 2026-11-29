from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class LayoutTests(unittest.TestCase):
    def test_layout(self):
        for name in ("pages", "areas", "portfolio", "equipment", "software", "reviews"):
            self.assertFalse((ROOT / name).exists(), name)
        self.assertTrue((ROOT / "site/index.md").is_file())
        self.assertIn("site_dir: build/site", (ROOT / "mkdocs.yml").read_text())
        self.assertTrue((ROOT / "docs/equipment.md").is_file())

if __name__ == "__main__":
    unittest.main()
