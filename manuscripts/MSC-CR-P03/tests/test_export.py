import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from export import canonical_json, export_result


class ExportTests(unittest.TestCase):
    def test_canonical(self):
        self.assertEqual(canonical_json({"b": 2, "a": 1}),
                         canonical_json({"a": 1, "b": 2}))

    @patch("export.version", return_value="test-version")
    def test_integrity(self, _):
        result = {"mean": .25, "n": 200}
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp)/"a.json", Path(tmp)/"b.json"
            digest = export_result(a, revision="a"*40, result=result)
            self.assertEqual(digest, hashlib.sha256(a.read_bytes()).hexdigest())
            document = json.loads(a.read_bytes())
            self.assertEqual(document["revision"], "a"*40)
            self.assertEqual(document["result"], result)
            self.assertEqual(document["result_sha256"],
                             hashlib.sha256(canonical_json(result)).hexdigest())
            self.assertEqual(digest, export_result(b, revision="a"*40, result=result))
            self.assertEqual(a.read_bytes(), b.read_bytes())
            with self.assertRaises(FileExistsError):
                export_result(a, revision="a"*40, result={})
            self.assertEqual(a.read_bytes(), b.read_bytes())

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"result.json"
            with self.assertRaises(ValueError):
                export_result(path, revision="main", result={})
            for value in (float("nan"), float("inf"), -float("inf")):
                with self.assertRaises(ValueError):
                    export_result(path, revision="a"*40, result={"mean": value})
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
