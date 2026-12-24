import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "manuscripts/MSC-CR-P06/materials"
spec = importlib.util.spec_from_file_location("overlap_review", BASE / "overlap_review.py")
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)


class OverlapReviewTests(unittest.TestCase):
    def setUp(self):
        with (BASE / "expert-overlap-review.csv").open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            self.fields = reader.fieldnames
            self.rows = list(reader)
        for row in self.rows:
            row["intervention_overlap_0_3"] = "0"
            row["control_overlap_0_3"] = "0"

    def load(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "review.csv"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=self.fields)
                writer.writeheader()
                writer.writerows(self.rows)
            return review.load_review(path)

    def test_complete(self):
        self.assertEqual(len(self.load()), 72)

    def test_missing(self):
        self.rows.pop()
        with self.assertRaises(ValueError):
            self.load()

    def test_duplicate(self):
        self.rows.append(self.rows[0])
        with self.assertRaises(ValueError):
            self.load()

    def test_modified_text(self):
        self.rows[0]["claim"] += " changed"
        with self.assertRaises(ValueError):
            self.load()

    def test_invalid_rating(self):
        self.rows[0]["control_overlap_0_3"] = "4"
        with self.assertRaises(ValueError):
            self.load()

    def test_revision_and_reference(self):
        row = self.rows[0]
        row["intervention_overlap_0_3"] = "3"
        with self.assertRaises(ValueError):
            self.load()
        row["intervention_screen_ids"] = "intervention-5"
        with self.assertRaises(ValueError):
            self.load()
        row["rationale"] = "synthetic rationale"
        with self.assertRaises(ValueError):
            self.load()
        row["proposed_revision"] = "synthetic revision"
        self.assertEqual(self.load()[row["item_id"]], (3, 0))

    def test_agreement(self):
        a = {"a": (0, 0), "b": (3, 0)}
        b = {"a": (3, 0), "b": (0, 0)}
        result = review.agreement(a, b)
        self.assertEqual(result["intervention"]["quadratic_weighted_kappa"], -1)
        self.assertEqual(result["intervention"]["exact_agreement"], 0)
        self.assertEqual(result["intervention"]["revision_required"], 2)
        self.assertIsNone(result["control"]["quadratic_weighted_kappa"])
        self.assertEqual(review.agreement(a, a)["intervention"]["quadratic_weighted_kappa"], 1)

    def test_mismatched_reviews(self):
        with self.assertRaises(ValueError):
            review.agreement({"a": (0, 0)}, {"b": (0, 0)})
