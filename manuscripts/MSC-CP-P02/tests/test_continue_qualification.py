"""Checkpoint and ranking controls for bounded WFPT continuation."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
import continue_qualification as q


class TestContinuation(unittest.TestCase):
    def test_planned_keys(self):
        prior = json.loads(q.PRIOR_PATH.read_text())['rows']
        self.assertEqual(len(q.planned_keys()),360)
        self.assertEqual(len(set(q.planned_keys())),360)
        self.assertFalse(set(q.planned_keys()) & {tuple(row['key']) for row in prior})
        a = q.aggregate(prior, [])
        self.assertEqual(a['by_truth'],[100,10,10,10,10])
        self.assertEqual(a['remaining_pairs'],360)

    def test_duplicate_and_invalid_keys(self):
        row={'key':q.planned_keys()[0]}
        for rows in ([row,row],[{'key':[0,0,0,0]}]):
            with self.assertRaises(ValueError):
                q.validate_rows(rows)

    def test_environment_mismatch_rejected(self):
        with patch.object(q.platform,'python_version',return_value='different'):
            with self.assertRaisesRegex(ValueError,'incompatible benchmark source or environment'):
                q.manifest()

    def test_saved_continuation_reaggregates(self):
        prior=json.loads(q.PRIOR_PATH.read_text())['rows']
        path=q.PRIOR_PATH.with_name('performance-continuation-e128.json')
        doc=json.loads(path.read_text())
        self.assertEqual(doc['manifest']['prior_sha256'],q.sha(q.PRIOR_PATH))
        self.assertEqual(doc['manifest']['continuation_source_sha256'],q.sha(Path(q.__file__)))
        self.assertEqual(q.aggregate(prior,doc['rows']),doc['aggregate'])
        self.assertEqual(doc['segments'][-1]['additional_after'],len(doc['rows']))
        self.assertIn(doc['segments'][-1]['status'],('BUDGET_STOP','COMPLETE'))

    def test_saved_second_segment_preserves_first(self):
        prior=json.loads(q.PRIOR_PATH.read_text())['rows']
        old=json.loads(q.PRIOR_PATH.with_name('performance-continuation-e128.json').read_text())
        new=json.loads(q.PRIOR_PATH.with_name('performance-continuation-e129.json').read_text())
        self.assertEqual(old['manifest'],new['manifest'])
        self.assertEqual(old['segments'],new['segments'][:len(old['segments'])])
        rows={tuple(row['key']):row for row in new['rows']}
        self.assertEqual(len(rows),len(new['rows']))
        self.assertTrue(all(rows.get(tuple(row['key']))==row for row in old['rows']))
        self.assertEqual(new['segments'][-1]['additional_before'],len(old['rows']))
        self.assertEqual(new['segments'][-1]['additional_after'],len(new['rows']))
        self.assertIn(new['segments'][-1]['status'],('BUDGET_STOP','COMPLETE'))
        self.assertEqual(q.aggregate(prior,new['rows']),new['aggregate'])

    def test_incomplete_write_retains_checkpoint(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'checkpoint.json'
            q.save(path,{'rows':[1]})
            with self.assertRaises(ValueError):
                q.save(path,{'rows':[float('nan')]})
            self.assertEqual(json.loads(path.read_text()),{'rows':[1]})
            self.assertEqual(len(list(Path(d).iterdir())),1)

    def test_unmatched_manifest_rejected_before_pool(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'checkpoint.json'
            q.save(path,{'manifest':{},'rows':[]})
            with patch.object(q,'manifest',return_value=([],{'validated':True})), \
                 patch.object(q,'Pool',side_effect=AssertionError('worker started')):
                with self.assertRaisesRegex(ValueError,'conflicting continuation manifest'):
                    q.run(path,1,1)
