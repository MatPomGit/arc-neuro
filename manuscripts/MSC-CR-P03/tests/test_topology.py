import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from topology import generate


class TopologyTests(unittest.TestCase):
    def test_invariants(self):
        for kind in ("ER", "WS", "SBM"):
            with self.subTest(kind=kind):
                g, x = generate(kind, 42)
                self.assertEqual(len(g), 200)
                self.assertEqual(sum(x), 100)
                self.assertEqual((g, x), generate(kind, 42))
                for i, adj in enumerate(g):
                    self.assertNotIn(i, adj)
                    self.assertEqual(adj, tuple(sorted(set(adj))))
                    for j in adj:
                        self.assertIn(i, g[j])

    def test_ws_edge_count(self):
        for seed in range(5):
            g, _ = generate("WS", seed)
            self.assertEqual(sum(map(len, g)), 1600)

    def test_ws_ring(self):
        g, _ = generate("WS", 42, rewire=0)
        self.assertEqual(g[0], (1, 2, 3, 4, 196, 197, 198, 199))

    def test_mean_degree(self):
        for kind in ("ER", "SBM"):
            degrees = [sum(map(len, generate(kind, seed)[0])) / 200
                       for seed in range(20)]
            self.assertAlmostEqual(sum(degrees)/len(degrees), 8, delta=.5)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            generate("unknown", 42)


if __name__ == "__main__":
    unittest.main()
