"""Offline P11 QA: read-only historical checks, no full simulation."""
import hashlib
import json
from pathlib import Path
import statistics
import unittest

from h1_eligibility import CompletenessQA
import precision
import validate_benchmark as benchmark

HERE = Path(__file__).resolve().parent
CELL_HASHES = (
    "1c7b3b2f32977d487dab16759fc19faed1fcb8110ea39a6450c27384415000a4",
    "065687632972adf55b6e96e01884162af6818ea04309d901f6dfccc2caba93b3",
    "874d07cf5b747f441abcc82a5134b87a985410ac62566b47952920fe22cfebe0",
    "3b126f5d67cf8b71eddd86ef77b1a8a2e1b384785a73bc8ed5b7f0cbb2344c8d",
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class BenchmarkQA(unittest.TestCase):
    def test_fixture(self):
        path = HERE / "synthetic.json"
        raw = path.read_bytes()
        manifest = json.loads((HERE / "data-manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(sha(path), manifest["synthetic"]["sha256"])
        self.assertEqual(raw, benchmark.canonical(benchmark.fixture()).encode("utf-8"))
        self.assertEqual(benchmark.validate(json.loads(raw)), 9)
        benchmark.self_test()

    def test_empirical_rejected(self):
        data = benchmark.fixture()
        data["kind"] = "empirical"
        with self.assertRaises(ValueError):
            benchmark.validate(data)

    def test_paired_bootstrap(self):
        precision.self_test()

    def test_checkpoints(self):
        code_hash = sha(HERE / "precision.py")
        for i, expected_hash in enumerate(CELL_HASHES):
            with self.subTest(scenario=i):
                path = HERE / "precision_cells" / f"k60-s{i}.json"
                self.assertEqual(sha(path), expected_hash)
                cell = json.loads(path.read_bytes())
                self.assertEqual(cell["code_sha256"], code_hash)
                self.assertEqual(cell["kind"], "synthetic")
                self.assertEqual(cell["k"], 60)
                self.assertEqual(cell["scenario"], i)
                self.assertEqual(cell["latent_parameters"], list(precision.SCENARIOS[i]))
                self.assertEqual(cell["responses_per_cluster"], precision.M)
                self.assertEqual(cell["outer_reps"], precision.NREP)
                self.assertEqual(cell["bootstrap_reps"], precision.B)
                self.assertEqual(cell["seed"], precision.SEED)
                self.assertEqual(cell["bootstrap_seed"], precision.BOOT_SEED)
                rows = cell["reps"]
                self.assertEqual(len(rows), 12)
                self.assertEqual([row[0] for row in rows], list(range(12)))
                widths = []
                for _, rho_e, rho_s, delta, valid, ci, width in rows:
                    self.assertTrue(-1 <= rho_e <= 1 and -1 <= rho_s <= 1)
                    self.assertAlmostEqual(delta, rho_e - rho_s, places=12)
                    self.assertEqual(valid, 1.0)
                    self.assertTrue(-2 <= ci[0] <= ci[1] <= 2)
                    self.assertAlmostEqual(width, (ci[1] - ci[0]) / 2, places=12)
                    widths.append(width)
                self.assertEqual(cell["success"], sum(w <= .20 for w in widths))
                self.assertEqual(cell["success"], 12)
                self.assertAlmostEqual(cell["median_halfwidth"], statistics.median(widths), places=12)
                self.assertAlmostEqual(cell["max_halfwidth"], max(widths), places=12)


if __name__ == "__main__":
    unittest.main()
