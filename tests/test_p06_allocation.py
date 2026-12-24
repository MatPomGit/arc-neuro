"""Combinatorial checks of the prospective allocation specification."""
import itertools
import unittest
from collections import Counter


class AllocationBlockTests(unittest.TestCase):
    def test_all_blocks(self):
        for stratum, baseline in itertools.product(range(2), "ABC"):
            remaining = sorted(set("ABC") - {baseline})
            sequences = [baseline + "".join(p)
                         for p in itertools.permutations(remaining)]
            cells = list(itertools.product(range(2), sequences))
            for repeats in (1, 2):
                with self.subTest(stratum=stratum, baseline=baseline, repeats=repeats):
                    blocks = set(itertools.permutations(cells * repeats))
                    self.assertEqual(len(blocks), 24 if repeats == 1 else 2520)
                    for block in blocks:
                        self.assertEqual(Counter(block), Counter(cells * repeats))
                        self.assertEqual(Counter(a for a, _ in block),
                                         {0: 2 * repeats, 1: 2 * repeats})
                        self.assertEqual(Counter(s for _, s in block),
                                         dict.fromkeys(sequences, 2 * repeats))
                        for _, sequence in block:
                            self.assertEqual(sequence[0], baseline)
                            self.assertEqual(set(sequence), set("ABC"))


if __name__ == "__main__":
    unittest.main()
