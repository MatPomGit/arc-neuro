"""Static protocol regression, not validation of an acquisition pipeline."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PredictionCutoffContract(unittest.TestCase):
    def test_p02_cutoff(self):
        source = (ROOT / "manuscripts/MSC-ADHD-P02/sections/04_analysis.tex").read_text(encoding="utf-8")
        self.assertIn("made strictly before presentation", source)
        self.assertIn("window crossing or touching the cutoff is excluded", source)

    def test_p06_missing_labels(self):
        root = ROOT / "manuscripts/MSC-ADHD-P06"
        for name in ("main.tex", "article.yaml"):
            source = (root / name).read_text(encoding="utf-8")
            self.assertIn("brak etykiety, nie wynik ujemny", source)
            self.assertIn("kompletnej obserwacji do 30. sekundy", source)
