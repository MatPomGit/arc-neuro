import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class PilotExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / '../extraction_schema.csv').open(encoding='utf-8', newline='') as f:
            cls.schema = next(csv.reader(f))
        with (ROOT / 'T03_PILOT_EXTRACTION.csv').open(encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f, strict=True)
            cls.header = reader.fieldnames
            cls.rows = list(reader)

    def test_schema(self):
        self.assertEqual(self.schema, self.header)
        self.assertEqual(len(self.header), 28)
        self.assertEqual(len(set(self.header)), 28)

    def test_records(self):
        expected = {'altmann2007timecourse': '10.3758/BF03193094', 'altmann2014momentary': '10.1037/a0030986', 'R01-SEED-001': '10.3389/fnhum.2014.01072', 'R01-SEED-002': '10.1186/s41235-023-00512-y'}
        self.assertEqual(len(self.rows), len(expected))
        self.assertEqual({r['study_id']: r['citation'].split('doi:')[1] for r in self.rows}, expected)

    def test_no_missing_cells(self):
        for row in self.rows:
            self.assertNotIn(None, row)
            self.assertTrue(all(isinstance(v, str) and v.strip() for v in row.values()))

    def test_unestablished_terminal_rule_codes(self):
        for row in self.rows:
            for k in ('threshold', 'stability_rule', 'censoring_rule'):
                self.assertEqual(row[k], 'NOT_ESTABLISHED')
            self.assertEqual(row['missingness_rule'], 'NOT_VERIFIED')

    def test_axis_is_not_clock_resolution(self):
        for row in self.rows:
            self.assertEqual(row['sampling_resolution'], 'NOT_VERIFIED')
        by_id = {r['study_id']: r for r in self.rows}
        self.assertEqual(by_id['altmann2007timecourse']['temporal_origin'], 'End of interruption')
        self.assertIn('previous response', by_id['altmann2007timecourse']['endpoint_formula_or_rule'])
        self.assertIn('0.25/1/2/3 s', by_id['R01-SEED-002']['endpoint_formula_or_rule'])

    def test_families(self):
        self.assertEqual({r['study_id']: r['endpoint_family'] for r in self.rows}, {'altmann2007timecourse': 'trajectory_latency', 'altmann2014momentary': 'trajectory_error', 'R01-SEED-001': 'adjustment_latency', 'R01-SEED-002': 'adjustment_error'})

    def test_provenance(self):
        for row in self.rows:
            self.assertIn('Source: T02 audit E', row['notes'])
        self.assertEqual(next(r['year'] for r in self.rows if r['study_id']=='R01-SEED-001'), '2015')

if __name__ == '__main__':
    unittest.main()
