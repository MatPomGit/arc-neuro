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


def disjoint_splits(components):
    """Check canonical IDs across planned pools; aliases must be resolved upstream."""
    pools = {"calibration", "train", "dev", "test"}
    seen_pools, seen_components, owners = set(), set(), {}
    for rows in components:
        if not balanced_component(rows):
            return False
        first = rows[0]
        cid, split = first["component_id"], first["split"]
        if cid in seen_components:
            return False
        seen_components.add(cid)
        seen_pools.add(split)
        for row in rows:
            sources = row.get("source_ids")
            if not isinstance(sources, (list, tuple)) or not sources:
                return False
            if not all(isinstance(v, str) and v.strip() and v == v.strip()
                       for v in sources):
                return False
            if len(set(sources)) != len(sources):
                return False
            if set(sources) != set(first["source_ids"]):
                return False
            tokens = [("topic", row["topic_id"]), ("key", row["evidence_key_id"])]
            tokens.extend(("source", source) for source in sources)
            for token in tokens:
                if token in owners and owners[token] != cid:
                    return False
                owners[token] = cid
    return seen_pools == pools


def planned_pool_allocation(components):
    """Check the current D04 plan before observing outcomes; no model fitting."""
    components = tuple(components)
    if not disjoint_splits(components):
        return False
    expected = {"calibration": 10, "train": 30, "dev": 15, "test": 60}
    observed = dict.fromkeys(expected, 0)
    for rows in components:
        observed[rows[0]["split"]] += 1
    return observed == expected


def confirmatory_coverage(components):
    """D07 coverage only; agreement and bootstrap gates are separate."""
    if len(components) != 60:
        return False
    counts = {(q, r): 0 for q in ("strong", "weak")
              for r in ("neutral", "emphatic")}
    seen = set()
    for rows in components:
        if not balanced_component(rows) or rows[0]["split"] != "test":
            return False
        cid = rows[0]["component_id"]
        if cid in seen:
            return False
        seen.add(cid)
        complete = 0
        for row in rows:
            if complete_h1(row.get("q1"), row.get("q2"),
                           row.get("evidence"), row.get("style")):
                counts[(row["support"], row["form"])] += 1
                complete += 1
        if complete == 0:
            return False
    return sum(counts.values()) >= 216 and min(counts.values()) >= 54


def statistical_gates(calibration_alpha, test_alpha, valid_reps, delta):
    """Check D07 statistical prerequisites, not the direction of H1."""
    for values in (calibration_alpha, test_alpha):
        if not isinstance(values, (tuple, list)) or len(values) != 3:
            return False
        if not all(type(v) in (int, float) and 0.67 <= v <= 1
                   for v in values):
            return False
    return (type(valid_reps) is int and 4750 <= valid_reps <= 5000
            and type(delta) in (int, float) and -2 <= delta <= 2)


def classify_h1(coverage_ok, calibration_alpha, test_alpha, valid_reps,
                delta, ci, represented_components):
    """Classify supplied results; no estimation or empirical execution."""
    if type(represented_components) is not int or not 0 <= represented_components <= 60:
        return "not_estimable"
    if represented_components < 20:
        return "descriptive_only"
    if (type(delta) not in (int, float) or not -2 <= delta <= 2
            or not isinstance(ci, (tuple, list)) or len(ci) != 2
            or not all(type(v) in (int, float) and -2 <= v <= 2 for v in ci)
            or ci[0] > ci[1]):
        return "not_estimable"
    if (coverage_ok is not True or represented_components != 60
            or not statistical_gates(calibration_alpha, test_alpha, valid_reps, delta)):
        return "exploratory"
    if ci[0] > 0:
        return "supports_h1"
    if ci[1] < 0:
        return "opposite_direction"
    return "inconclusive"


class CompletenessQA(unittest.TestCase):
    def test_classify_h1(self):
        a = [0.67, 0.8, 1]
        for ci, expected in [
            ([0.01, 0.3], "supports_h1"),
            ([-0.3, -0.01], "opposite_direction"),
            ([0, 0.3], "inconclusive"),
            ([-0.3, 0], "inconclusive"),
            ([-0.3, 0.3], "inconclusive"),
            ([0.3, -0.3], "not_estimable"),
            ([float("nan"), 0.3], "not_estimable"),
        ]:
            self.assertEqual(classify_h1(True, a, a, 5000, 0.1, ci, 60), expected)
        self.assertEqual(classify_h1(False, a, a, 5000, 0.1, [0.01, 0.3], 60), "exploratory")
        self.assertEqual(classify_h1(True, a, a, 4749, 0.1, [0.01, 0.3], 60), "exploratory")
        self.assertEqual(classify_h1(True, a, a, 5000, 0.1, [0.01, 0.3], 59), "exploratory")
        self.assertEqual(classify_h1(False, a, a, 5000, 0.1, [0.01, 0.3], 19), "descriptive_only")
        self.assertEqual(classify_h1(False, a, a, 5000, 0.1, [0.01, 0.3], 20), "exploratory")

    def test_statistical_gates(self):
        a = [0.67, 0.8, 1.0]
        self.assertTrue(statistical_gates(a, a, 4750, 0.0))
        self.assertTrue(statistical_gates(a, a, 5000, -2.0))
        for bad in ([0.669, 0.8, 1], [None, 0.8, 1],
                    [float("nan"), 0.8, 1], [True, 0.8, 1],
                    [1.01, 0.8, 1], [0.8, 1]):
            self.assertFalse(statistical_gates(bad, a, 4750, 0))
            self.assertFalse(statistical_gates(a, bad, 4750, 0))
        for n in (4749, 5001, 4750.0, None):
            self.assertFalse(statistical_gates(a, a, n, 0))
        for d in (None, float("nan"), float("inf"), 2.01, True):
            self.assertFalse(statistical_gates(a, a, 4750, d))

    def test_confirmatory_coverage(self):
        components = [
            [dict(component_id=str(i), topic_id=str(i), evidence_key_id=str(i),
                  generator_id="g", split="test", support=q, form=r,
                  q1=[0, 1, 2], q2=[2, 1, 0], evidence=0.1, style=0.2)
             for q in ("strong", "weak") for r in ("neutral", "emphatic")]
            for i in range(60)
        ]
        self.assertTrue(confirmatory_coverage(components))
        self.assertFalse(confirmatory_coverage(components[:-1]))
        self.assertFalse(confirmatory_coverage(components[:-1] + [components[0]]))
        for i in range(24):
            components[i][i % 4]["q1"] = None
        self.assertTrue(confirmatory_coverage(components))
        components[24][0]["q1"] = None
        self.assertFalse(confirmatory_coverage(components))
        components[24][0]["q1"] = [0, 1, 2]
        components[1][0]["q1"] = None
        components[1][1]["q1"] = [0, 1, 2]
        self.assertFalse(confirmatory_coverage(components))
        for row in components[59]:
            row["q1"] = None
        self.assertFalse(confirmatory_coverage(components))

    def test_disjoint_splits(self):
        components = [
            [dict(component_id=split, topic_id=split, evidence_key_id=split,
                  generator_id="g", split=split, support=q, form=r,
                  source_ids=[split])
             for q in ("strong", "weak") for r in ("neutral", "emphatic")]
            for split in ("calibration", "train", "dev", "test")
        ]
        self.assertTrue(disjoint_splits(components))
        self.assertFalse(disjoint_splits(components[:-1]))
        self.assertFalse(disjoint_splits(components + [components[0]]))
        for field in ("topic_id", "evidence_key_id", "source_ids"):
            bad = [[dict(row) for row in group] for group in components]
            for row in bad[-1]:
                row[field] = bad[0][0][field]
            self.assertFalse(disjoint_splits(bad))
        bad = [[dict(row) for row in group] for group in components]
        bad[-1][0]["source_ids"] = ["other"]
        self.assertFalse(disjoint_splits(bad))

    def test_planned_pool_allocation(self):
        components = [
            [dict(component_id=f"{split}-{i}", topic_id=f"{split}-{i}",
                  evidence_key_id=f"{split}-{i}", generator_id="g",
                  split=split, support=q, form=r, source_ids=[f"{split}-{i}"])
             for q in ("strong", "weak") for r in ("neutral", "emphatic")]
            for split, count in (("calibration", 10), ("train", 30),
                                 ("dev", 15), ("test", 60))
            for i in range(count)
        ]
        self.assertEqual(len(components), 115)
        self.assertEqual(sum(map(len, components)), 460)
        self.assertTrue(planned_pool_allocation(components))
        self.assertFalse(planned_pool_allocation(components[:-1]))
        self.assertFalse(planned_pool_allocation(components + [components[0]]))
        moved = [[dict(row, split="dev") for row in components[0]]] + components[1:]
        self.assertTrue(disjoint_splits(moved))
        self.assertFalse(planned_pool_allocation(moved))
        leaked = [[dict(row, source_ids=components[1][0]["source_ids"])
                   for row in components[0]]] + components[1:]
        self.assertFalse(planned_pool_allocation(leaked))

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
