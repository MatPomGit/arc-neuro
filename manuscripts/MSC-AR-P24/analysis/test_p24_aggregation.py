import unittest
from itertools import product

from p24_aggregation import CLASSES, aggregate, aggregate_week

R = frozenset({'reappraisal'})
H = frozenset({'support'})
Z = frozenset()


class TestReferenceCases(unittest.TestCase):
    def test_c01(self): self.assertEqual(aggregate([(0, [[R]])]), (0, 1))
    def test_c02(self): self.assertEqual(aggregate([(1, [[Z]])]), (1, 0))
    def test_c03(self): self.assertEqual(aggregate([(0, [[H]])]), (0, 1))
    def test_c04(self): self.assertEqual(aggregate([(0, [[R]])]), (0, 1))
    def test_c05(self): self.assertEqual(aggregate([(None, [[R, Z]])]), (None, None))
    def test_c06(self): self.assertEqual(aggregate(None), (None, None))
    def test_c07(self): self.assertEqual(aggregate([(0, [[R]]), (0, [[R]])]), (0, 1))
    def test_c08(self): self.assertEqual(aggregate([(1, [[R], [Z]])]), (1, 1))
    def test_c09(self): self.assertEqual(aggregate([]), (None, None))
    def test_invariant(self): self.assertEqual(aggregate([(1, [[R], [R, Z]])]), (1, 1))

    def test_fractional_exposure(self):
        self.assertEqual(aggregate([(0, [[R]]), (1, [[H]])]), (0.5, 2))

    def test_full_repertoire(self):
        actions = [[frozenset({name})] for name in sorted(CLASSES)]
        self.assertEqual(aggregate([(0, actions)]), (0, 6))

    def test_incomplete_week(self):
        for days in range(6):
            self.assertEqual(aggregate_week([(0, [[R]])], days), (None, None))
        self.assertEqual(aggregate_week([(0, [[R]])], 6), (0, 1))

    def test_complete_zero_events(self):
        self.assertEqual(aggregate_week([], 7), (None, None))
        self.assertEqual(aggregate_week(None, 7), (None, None))

    def test_seven_day_sensitivity(self):
        self.assertEqual(aggregate_week([(1, [[R]])], 6, minimum_confirmed=7), (None, None))
        self.assertEqual(aggregate_week([(1, [[R]])], 7, minimum_confirmed=7), (1, 1))

    def test_outcomes_independent_of_missingness_in_other_outcome(self):
        self.assertEqual(aggregate([(None, [[R]])]), (None, 1))
        self.assertEqual(aggregate([(1, [[R, Z]])]), (1, None))
        self.assertEqual(aggregate([(1, [])]), (1, 0))

    def test_ambiguous_class_can_preserve_count(self):
        self.assertEqual(aggregate([(0, [[R, H]])]), (0, 1))
        self.assertEqual(aggregate([(0, [[R], [R, H]])]), (0, None))

    def test_invalid_coded_inputs(self):
        for invalid in (
            [(2, [[R]])], [(0.5, [[R]])], [(0, [[]])],
            [(0, [[frozenset({'unknown'})]])], [(0, [[R | H]])],
            [(0, [['reappraisal']])],
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                aggregate(invalid)

    def test_invalid_completeness_inputs(self):
        for days in (-1, 8, 6.5, None):
            with self.subTest(days=days), self.assertRaises(ValueError):
                aggregate_week([], days)
        for threshold in (0, 5, 8):
            with self.subTest(threshold=threshold), self.assertRaises(ValueError):
                aggregate_week([], 7, minimum_confirmed=threshold)

    def test_exhaustive_small_fixture(self):
        # Independent Cartesian enumeration of exactly 125 option-list triples.
        options = ((R,), (H,), (Z,), (R, Z), (R, H))
        for actions in product(options, repeat=3):
            counts = {len(set.union(set(), *selected)) for selected in product(*actions)}
            expected = next(iter(counts)) if len(counts) == 1 else None
            self.assertEqual(aggregate([(0, actions)]), (0, expected))

    def test_many_repeated_actions(self):
        # Repeated unknown actions do not increase the maximum attainable repertoire.
        actions = [tuple(frozenset({c}) for c in sorted(CLASSES))] * 100
        self.assertEqual(aggregate([(1, actions)]), (1, None))


if __name__ == '__main__':
    unittest.main()
