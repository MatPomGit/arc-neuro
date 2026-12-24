import unittest
from collections import Counter, defaultdict
from generate_stimuli import INSTRUCTION, generate


class TestStimuli(unittest.TestCase):
    def test_bank(self):
        rows = generate()
        self.assertEqual(len(rows), 192)
        families = defaultdict(list)
        for row in rows:
            families[row['family']].append(row)
        self.assertEqual(len(families), 48)
        truth = Counter()
        by_domain = defaultdict(list)
        for group in families.values():
            self.assertEqual(Counter((r['diagnosticity'], r['rhetoric']) for r in group),
                             Counter({(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): 1}))
            self.assertEqual(len({r['synthetic_truth'] for r in group}), 1)
            self.assertEqual(len({r['conclusion'] for r in group}), 1)
            truth[group[0]['synthetic_truth']] += 1
            self.assertEqual(len({r['domain'] for r in group}), 1)
            by_domain[group[0]['domain']].append(group[0]['synthetic_truth'])
            for d in (0, 1):
                pair = [r for r in group if r['diagnosticity'] == d]
                for field in ('premise', 'conclusion', 'probability', 'threshold', 'key'):
                    self.assertEqual(pair[0][field], pair[1][field])
                self.assertNotEqual(pair[0]['text'], pair[1]['text'])
                for r in pair:
                    self.assertTrue(r['text'].startswith(INSTRUCTION))
                    self.assertTrue(r['text'].endswith(r['premise'] + ' ' + r['conclusion']))
                    self.assertNotIn('przekonującemu', r['text'])
            for r in group:
                self.assertEqual(r['key'], int(r['probability'] >= r['threshold']))
                self.assertEqual(r['key'], r['diagnosticity'])
                self.assertEqual(r['status'], 'candidate_unvalidated')
        self.assertEqual(truth, Counter({True: 24, False: 24}))
        self.assertEqual(len(by_domain), 8)
        for domain_truth in by_domain.values():
            self.assertEqual(Counter(domain_truth), Counter({True: 3, False: 3}))
        self.assertEqual(len({r['conclusion'] for r in rows}), 48)

    def test_determinism(self):
        self.assertEqual(generate(), generate())


if __name__ == '__main__':
    unittest.main()
