"""Final runner tests use development seeds exclusively."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import numpy as np
import yaml
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
import final_itt as f

class TestFinalITT(unittest.TestCase):
    def test_hash_gate_and_unfrozen(self):
        with self.assertRaisesRegex(ValueError,'SHA256 mismatch'):f.frozen_plan('0'*64)
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'article.yaml';a=yaml.safe_load(f.ARTICLE.read_text());a['evidence']['study']['protocol_frozen']=False;path.write_text(yaml.safe_dump(a))
            with patch.object(f,'ARTICLE',path):
                with self.assertRaisesRegex(ValueError,'not frozen'):f.frozen_plan(f.digest(path))
    def test_plan_rejects_bad_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'article.yaml';m=Path(d)/'manifest.json';m.write_text('{}');a=yaml.safe_load(f.ARTICLE.read_text());a['evidence']['study']['protocol_frozen']=True;a['roadmap']['plan']='bad marker';path.write_text(yaml.safe_dump(a))
            with patch.object(f,'ARTICLE',path),patch.object(f,'MANIFEST',m):
                with self.assertRaisesRegex(ValueError,'manifest SHA256'):f.frozen_plan(f.digest(path))
    def test_source_hash_guard(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'article.yaml';m=Path(d)/'manifest.json';data=json.loads(f.MANIFEST.read_text());data['sources'][str(Path(f.__file__).relative_to(f.ROOT))]='0'*64;m.write_text(json.dumps(data));a=yaml.safe_load(f.ARTICLE.read_text());a['evidence']['study']['protocol_frozen']=True;a['roadmap']['plan']='E1.3 protocol_sha256: '+f.digest(m);path.write_text(yaml.safe_dump(a))
            with patch.object(f,'ARTICLE',path),patch.object(f,'MANIFEST',m):
                with self.assertRaisesRegex(ValueError,'source SHA256 mismatch'):f.frozen_plan(f.digest(path))

    def test_grid_partial_and_precision(self):
        self.assertEqual(list(f.grid()),list(range(4000,4139)))
        self.assertEqual(f.summary(np.zeros(16),16)['mcse_pp'],0.)
        r=f.summary(np.array([.5,np.nan,-.5]),3);self.assertEqual(r['failed_pairs'],1);self.assertIsNone(r['mean_pp']);np.testing.assert_allclose(r['bounds_pp'],[-100/3,100/3])
        self.assertEqual(f.summary(np.array([-1.,1.]),2)['status'],'PRECISION_LIMIT')
    def test_smoke_resume_and_no_overwrite(self):
        rows={c:f.grid()[c] for c in f.NOMINAL};header=dict(type='header',schema=1,mode='smoke',root=2202,R=16,cells=list(rows))
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'r.jsonl';self.assertFalse(f.run(p,header,rows,f.q.rng,0))
            self.assertTrue(f.run(p,header,rows,f.q.rng,600,True));r=[json.loads(x) for x in p.read_text().splitlines()];self.assertEqual(r[-1]['status'],'SMOKE_COMPLETE');self.assertEqual(r[-1]['completed'],5)
            self.assertEqual([x['cell'] for x in r if x['type']=='cell'],list(rows));self.assertEqual(set(r[2]['nominal_secondary']),set(f.POLICIES))
            with self.assertRaises(FileExistsError):f.run(p,header,rows,f.q.rng,600)
            with self.assertRaises(ValueError):f.run(p,header,rows,f.q.rng,600,True)
    def test_failed_cell_and_broken_checkpoint(self):
        rows={c:f.grid()[c] for c in f.NOMINAL};header=dict(type='header',schema=1,mode='smoke',root=2202,R=16,cells=list(rows))
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'r.jsonl'
            with patch.object(f,'cell_result',side_effect=ValueError('bad input')):self.assertFalse(f.run(p,header,rows,f.q.rng,600))
            r=[json.loads(x) for x in p.read_text().splitlines()];self.assertEqual(r[-1]['status'],'FAILED');self.assertEqual(r[-2]['bounds_pp'],[-100,100]);self.assertEqual(r[-1]['remaining'],5)
            p.write_text(json.dumps(header));
            with self.assertRaisesRegex(ValueError,'incomplete checkpoint line'):f.run(p,header,rows,f.q.rng,600,True)

if __name__=='__main__':unittest.main()
