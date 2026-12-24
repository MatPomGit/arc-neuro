import json
from pathlib import Path
import unittest

from p16_h2_power import run


class PowerReplayTests(unittest.TestCase):
    def test_exact_paired_replay_and_bounds(self):
        expected = json.loads(Path(__file__).with_name('p16_h2_power.json').read_text(encoding='utf-8'))
        result = run()
        for key, value in expected.items():
            if key not in ('numpy', 'scipy'):
                self.assertEqual(result[key], value, key)
        self.assertLessEqual(result['joint_fisher'], min(result['h1'], result['fisher']))
        self.assertLessEqual(abs(result['joint_fisher_vs_welch']), result['fisher_welch_discordant'])
        self.assertLessEqual(abs(result['joint_fisher_vs_score']), result['fisher_score_discordant'])


if __name__ == '__main__':
    unittest.main()
