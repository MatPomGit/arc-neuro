import unittest
from itertools import product


def aggregate(events):
    if not events:
        return None, None
    exposures = [e[0] for e in events]
    x = None if None in exposures else sum(exposures) / len(events)
    possible = {frozenset()}
    for _, actions in events:
        for options in actions:
            possible = {a | b for a, b in product(possible, options)}
    counts = {len(a) for a in possible}
    return x, counts.pop() if len(counts) == 1 else None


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
        classes = ['situation', 'attention', 'reappraisal', 'acceptance', 'response', 'support']
        actions = [[frozenset({name})] for name in classes]
        self.assertEqual(aggregate([(0, actions)]), (0, 6))

    def test_incomplete_week(self):
        # Upstream completeness gate represents an excluded week as None.
        self.assertEqual(aggregate(None), (None, None))


if __name__ == '__main__':
    unittest.main()
