"""Offline fixture tests; no audio output or hardware access."""
import json
import unittest
from pathlib import Path
import numpy as np
from t03_audio_fixture import generate

class FixtureTests(unittest.TestCase):
    def setUp(self):
        self.c = json.loads(Path(__file__).with_name("t03_audio_fixture.json").read_text())

    def test_dimensions(self):
        s, m = generate(self.c)
        self.assertEqual(len(m), 8)
        for v in s.values():
            self.assertEqual(v.shape, (192000, 2))
            self.assertTrue(np.isfinite(v).all())

    def test_routing_and_silence(self):
        for start in (0, 1):
            s, m = generate(self.c, start)
            for j, event in enumerate(m):
                i, k = event["onset_sample"], event["offset_sample"]
                ch = (start+j)%2
                self.assertEqual(event["a_channel"], ch)
                self.assertTrue(np.any(s["A"][i:k,ch]))
                self.assertFalse(np.any(s["A"][i:k,1-ch]))
                np.testing.assert_allclose(s["B"][i:k,0], s["A"][i:k,ch]/np.sqrt(2))
                np.testing.assert_array_equal(s["B"][i:k,0], s["B"][i:k,1])
                for a in ("A","B"):
                    self.assertFalse(np.any(s[a][k:i+24000]))
            self.assertFalse(np.any(s["C"]))

    def test_energy(self):
        s, _ = generate(self.c)
        np.testing.assert_allclose(np.sum(s["A"]**2,axis=0),np.sum(s["B"]**2,axis=0),rtol=1e-12)
        self.assertAlmostEqual(float(np.sum(s["A"]**2)),float(np.sum(s["B"]**2)),places=10)

    def test_peak(self):
        s, _ = generate(self.c)
        np.testing.assert_allclose(np.max(abs(s["A"]),axis=0)/np.max(abs(s["B"]),axis=0),np.sqrt(2),rtol=1e-12)

    def test_spectrum(self):
        s, m = generate(self.c)
        e=m[0]
        i,k=e["onset_sample"],e["offset_sample"]
        a=np.abs(np.fft.rfft(s["A"][i:k,e["a_channel"]]))
        b=np.abs(np.fft.rfft(s["B"][i:k,0]))
        np.testing.assert_allclose(a/np.linalg.norm(a),b/np.linalg.norm(b),atol=1e-12)

    def test_markers(self):
        _, m=generate(self.c)
        for j,e in enumerate(m):
            self.assertEqual(e["pulse"],j)
            self.assertEqual(e["onset_sample"],j*24000)
            self.assertEqual(e["offset_sample"],j*24000+4800)
            self.assertEqual(e["planned_time_s"],j*.5)

    def test_determinism(self):
        x,m=generate(self.c)
        y,n=generate(self.c)
        self.assertEqual(m,n)
        for k in x:
            np.testing.assert_array_equal(x[k],y[k])

    def test_invalid_inputs(self):
        for key,value in [("schema_version",2),("purpose","PLAYBACK"),("participant_ready",True),
                          ("physical_qualification",{}),("pulse_count",3),("sample_rate_hz",0),
                          ("tone_hz",24000),("tone_hz",float("nan")),("amplitude_fs",1),
                          ("pulse_ms",501),("period_ms",.01),("pulse_count",1000000),
                          ("pulse_ms","100"),("amplitude_fs",True)]:
            with self.subTest(key=key,value=value):
                with self.assertRaises(ValueError):
                    generate(dict(self.c,**{key:value}))
        for start in (-1,2,True,0.0):
            with self.assertRaises(ValueError):
                generate(self.c,start)

    def test_missing_and_non_mapping(self):
        for key in self.c:
            c = dict(self.c)
            del c[key]
            with self.subTest(key=key), self.assertRaises(ValueError):
                generate(c)
        for c in (None, [], "invalid", 1):
            with self.assertRaises(ValueError):
                generate(c)

    def test_extreme_and_degenerate_inputs(self):
        for key, value in [("schema_version", True), ("sample_rate_hz", 10**400),
                           ("period_ms", 10**400), ("tone_hz", float("inf")),
                           ("amplitude_fs", 1e-300), ("tone_hz", 1e-300),
                           ("pulse_ms", 1000/24000)]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                generate(dict(self.c, **{key: value}))

if __name__ == "__main__":
    unittest.main()
