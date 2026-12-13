"""Prospective rounded sample sizes: verify existing allocation, no participant data."""
from collections import Counter
import importlib.util
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location(
    "trust_qa", Path(__file__).resolve().parents[1] / "protocol" / "qa.py"
)
qa = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(qa)


class PartialBlockTests(unittest.TestCase):
    def check_size(self, n, seed):
        self.assertEqual(n % 20, 0)
        counts = Counter()
        full, remainder = divmod(n, len(qa.PROFILES))
        self.assertEqual(remainder, {580: 4, 20: 20}[n])
        for block_start in range(0, n, len(qa.PROFILES)):
            profiles = []
            for slot in range(block_start, min(block_start + len(qa.PROFILES), n)):
                profile, plan = qa.allocation(seed, slot)
                self.assertEqual(len({t["id"] for t in plan}), 36)
                self.assertEqual(Counter((t["medium"], t["C"]) for t in plan),
                                 Counter({(m, c): 6 for m in qa.MEDIA for c in (0, 1)}))
                profiles.append(profile)
            self.assertEqual(len(profiles), len(set(profiles)))
            counts.update(profiles)
        self.assertEqual(len(counts), min(n, len(qa.PROFILES)))
        self.assertEqual(Counter(counts[p] for p in range(len(qa.PROFILES))),
                         Counter({full: len(qa.PROFILES) - remainder,
                                  full + 1: remainder}))
        for slot in range(n - remainder, n):
            self.assertEqual(qa.allocation(seed, slot), qa.allocation(seed, slot))
            self.assertEqual(qa.replay(qa.fixture(seed, slot))["trials"], 36)

    def test_main_580(self):
        self.check_size(580, 1102)

    def test_pilot_20(self):
        self.check_size(20, 1103)


if __name__ == "__main__":
    unittest.main()
