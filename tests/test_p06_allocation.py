"""Combinatorial checks of the prospective allocation specification."""
import itertools
import unittest
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('p06_allocation', Path(__file__).resolve().parents[1] / 'manuscripts/MSC-CR-P06/materials/allocation.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
Allocator = module.Allocator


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



class ReferenceAllocatorTests(unittest.TestCase):
    def test_reproducibility_and_isolation(self):
        a, b = Allocator(42), Allocator(42)
        for i in range(100):
            a.assign(f"other-{i}", 1, "B")
            self.assertEqual(a.assign(str(i), 0, "A"), b.assign(str(i), 0, "A"))

    def test_idempotence_and_conflict(self):
        a, b = Allocator(42), Allocator(42)
        first = a.assign("p", 0, "A")
        self.assertEqual(first, b.assign("p", 0, "A"))
        self.assertEqual(first, a.assign("p", 0, "A"))
        with self.assertRaises(ValueError):
            a.assign("p", 1, "A")
        self.assertEqual(a.assign("q", 0, "A"), b.assign("q", 0, "A"))

    def test_sequences_and_blocks(self):
        a = Allocator(42)
        for s, f in itertools.product(range(2), "ABC"):
            block = []
            for i in range(100):
                arm, seq = a.assign(f"{s}-{f}-{i}", s, f)
                self.assertIn(arm, (0, 1))
                self.assertEqual(seq[0], f)
                self.assertEqual(set(seq), set("ABC"))
                block.append((arm, seq))
                if not a._queues[s, f]:
                    self.assertIn(len(block), (4, 8))
                    self.assertEqual(sorted(Counter(block).values()), [len(block)//4]*4)
                    block.clear()

    def test_concurrent_retry(self):
        a, b = Allocator(42), Allocator(42)
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda _: a.assign("p", 0, "A"), range(64)))
        self.assertEqual(results, [b.assign("p", 0, "A")] * 64)
        self.assertEqual(a.assign("q", 0, "A"), b.assign("q", 0, "A"))

    def test_invalid_inputs(self):
        a = Allocator(42)
        for args in (("", 0, "A"), ("p", 2, "A"), ("p", 0, "D")):
            with self.assertRaises(ValueError):
                a.assign(*args)


if __name__ == "__main__":
    unittest.main()
