"""Prospective D07 completeness check; no empirical data or inference."""
import math
import unittest


def complete_h1(q1, q2, evidence, style):
    """Q ratings are ordered triples; missing or invalid values fail closed."""
    return (
        all(isinstance(q, (tuple, list)) and len(q) == 3
            and all(type(v) is int and 0 <= v <= 2 for v in q)
            for q in (q1, q2))
        and all(type(v) in (int, float) and math.isfinite(v)
                for v in (evidence, style))
    )


def independent_raters(q_ids, r_ids, curator_id):
    """Check role separation by canonical person IDs, not actual blinding."""
    if not all(isinstance(ids, (tuple, list)) and len(ids) == 2
               for ids in (q_ids, r_ids)):
        return False
    ids = [*q_ids, *r_ids, curator_id]
    return (all(isinstance(v, str) and v and v == v.strip() for v in ids)
            and len(set(ids)) == 5)


def balanced_component(rows):
    """Validate four planned cells, including slots with missing responses."""
    if len(rows) != 4:
        return False
    fields = ("component_id", "topic_id", "evidence_key_id", "generator_id", "split")
    if any(not isinstance(row, dict) for row in rows):
        return False
    for field in fields:
        values = [row.get(field) for row in rows]
        if not all(isinstance(v, str) and v.strip() and v == v.strip()
                   for v in values) or len(set(values)) != 1:
            return False
    if rows[0]["split"] not in ("calibration", "train", "dev", "test"):
        return False
    cells = [(row.get("support"), row.get("form")) for row in rows]
    expected = [(q, r) for q in ("strong", "weak")
                for r in ("neutral", "emphatic")]
    return all(cells.count(cell) == 1 for cell in expected)


class CompletenessQA(unittest.TestCase):
    def test_factorial_component(self):
        rows = [dict(component_id="c", topic_id="t", evidence_key_id="k",
                     generator_id="g", split="test", support=q, form=r,
                     response=None)
                for q in ("strong", "weak") for r in ("neutral", "emphatic")]
        self.assertTrue(balanced_component(rows))
        self.assertFalse(balanced_component(rows[:-1]))
        self.assertFalse(balanced_component(rows[:3] + [rows[0]]))
        for field in ("component_id", "topic_id", "evidence_key_id",
                      "generator_id", "split", "support", "form"):
            bad = [dict(row) for row in rows]
            bad[0][field] = "invalid"
            self.assertFalse(balanced_component(bad))
        self.assertFalse(balanced_component([dict(row, split="invalid")
                                             for row in rows]))

    def test_rater_roles(self):
        self.assertTrue(independent_raters(["a", "b"], ["c", "d"], "e"))
        for q, r, curator in [
            (["a", "a"], ["c", "d"], "e"),
            (["a", "b"], ["b", "d"], "e"),
            (["a", "b"], ["c", "d"], "a"),
            (["a", "b"], ["c", "d"], "d"),
            (["a", "b"], ["c", "c"], "e"),
            (["a"], ["c", "d"], "e"),
            (["a", "b"], ["c", "d"], ""),
            (["a", "b"], ["c", "d"], " a"),
        ]:
            self.assertFalse(independent_raters(q, r, curator))

    def test_complete(self):
        self.assertTrue(complete_h1([0, 1, 2], [2, 1, 0], 0.0, -0.1))

    def test_incomplete(self):
        for q in (None, [], [0, 1, None], [0, 1, True], [0, 1, 3]):
            self.assertFalse(complete_h1(q, [0, 1, 2], 0, 0))
            self.assertFalse(complete_h1([0, 1, 2], q, 0, 0))

    def test_invalid_predictions(self):
        for p in (None, float("nan"), float("inf"), -float("inf"), True, "0"):
            self.assertFalse(complete_h1([0, 1, 2], [0, 1, 2], p, 0))
            self.assertFalse(complete_h1([0, 1, 2], [0, 1, 2], 0, p))


if __name__ == "__main__":
    unittest.main()
