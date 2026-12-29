"""Regression tests for the generated manuscript index."""
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("manuscripts_index", ROOT / "scripts/build_manuscripts_index.py")
assert SPEC and SPEC.loader
index = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(index)


class ManuscriptIndexTests(unittest.TestCase):
    def test_programme_is_independent_of_checkout_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "manuscripts").mkdir()
            (root / "program.json").write_text('{"programme": "arc-example"}', encoding="utf-8")
            self.assertTrue(index.build_index(root).startswith("# Indeks manuskryptów — `arc-example`"))
            (root / "program.json").unlink()
            self.assertTrue(index.build_index(root).startswith(f"# Indeks manuskryptów — `{root.name}`"))

    def test_uppercase_submodule_is_not_counted_as_local(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "manuscripts/MSC-LOCAL").mkdir(parents=True)
            (root / "manuscripts/MSC-LOCAL/article.yaml").write_text("fixture")
            external = "manuscripts/MSC-EXTERNAL"
            (root / external).mkdir()
            (root / ".gitmodules").write_text(
                '[submodule "external"]\n'
                f'    path = {external}\n'
                '    url = https://github.com/example/external.git\n',
                encoding="utf-8",
            )
            with patch.object(index, "gitlink_shas", return_value={external: "abcdef0"}):
                result = index.build_index(root)
            self.assertIn("(`LOCAL`): **1**", result)
            self.assertIn("(`SUBMODULE`): **1**", result)
            self.assertIn(f"`{external}` @ `abcdef0`", result)
            self.assertNotIn("MSC-EXTERNAL/README.md", result)
            self.assertIn("MSC-LOCAL/article.yaml", result)


if __name__ == "__main__":
    unittest.main()
