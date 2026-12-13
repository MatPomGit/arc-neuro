"""Synthetic reference checks; no participant data or hardware validation."""
import sys
import unittest
from pathlib import Path

ANALYSIS = Path(__file__).resolve().parents[1] / "analysis"
sys.path.insert(0, str(ANALYSIS))
try:
    from prediction_cutoff import CameraState, Cutoff, FeatureTiming, camera_eligible, paired_eligible, qualify
finally:
    sys.path.remove(str(ANALYSIS))


class PredictionCutoffTests(unittest.TestCase):
    def check(self, sample=1, end=2, available=3, prediction=3, cutoff=4,
              feature_clock="epoch-1", clock="epoch-1", session="s"):
        return qualify(FeatureTiming("s", sample, end, available, feature_clock),
                       session, cutoff, clock_id=clock, prediction_ms=prediction)

    def test_valid(self):
        self.assertEqual(self.check(), Cutoff.ACCEPT)

    def test_boundary_and_delayed(self):
        for sample, end, available, prediction in [
            (4, 4, 4, 4), (1, 4, 4, 4), (1, 2, 4, 4), (1, 2, 5, 5),
            (1, 2, 3, 4), (1, 2, 3, 5),
        ]:
            with self.subTest(times=(sample, end, available, prediction)):
                self.assertEqual(self.check(sample, end, available, prediction),
                                 Cutoff.AT_OR_AFTER_CUTOFF)

    def test_unknown(self):
        for name in ("sample", "end", "available", "prediction", "cutoff"):
            with self.subTest(name=name):
                self.assertEqual(self.check(**{name: None}), Cutoff.UNKNOWN_TIME)

    def test_invalid_times(self):
        for name in ("sample", "end", "available", "prediction", "cutoff"):
            for value in [-1, True, 1.5, float("nan"), "1"]:
                with self.subTest(name=name, value=value):
                    self.assertEqual(self.check(**{name: value}), Cutoff.INVALID_TIME)

    def test_wrong_order(self):
        for times in [(3, 2, 3, 3), (1, 3, 2, 3), (1, 2, 3, 2)]:
            self.assertEqual(self.check(*times), Cutoff.INVALID_ORDER)

    def test_other_session(self):
        self.assertEqual(self.check(session="other"), Cutoff.WRONG_SESSION)

    def test_clock_mismatch_and_reset(self):
        self.assertEqual(self.check(clock="epoch-2"), Cutoff.WRONG_CLOCK)

    def test_unknown_clock(self):
        for value in (None, "", " ", 1):
            self.assertEqual(self.check(clock=value), Cutoff.UNKNOWN_CLOCK)
            self.assertEqual(self.check(feature_clock=value), Cutoff.UNKNOWN_CLOCK)

    def test_camera_states(self):
        timing = FeatureTiming("s", 1, 2, 3, "epoch-1")
        for state in CameraState:
            with self.subTest(state=state):
                self.assertEqual(camera_eligible(state, timing, "s", 4,
                                 clock_id="epoch-1", prediction_ms=3),
                                 state is CameraState.AVAILABLE)
        self.assertFalse(camera_eligible(CameraState.AVAILABLE, timing, "s", 4,
                         clock_id="epoch-1", prediction_ms=4))
        self.assertFalse(camera_eligible(CameraState.AVAILABLE, timing, "s", 4,
                         clock_id="epoch-2", prediction_ms=3))


    def test_paired_eligible(self):
        common = (FeatureTiming("s", 1, 2, 3, "epoch-1"),)
        facial = (FeatureTiming("s", 2, 3, 5, "epoch-1"),)
        self.assertTrue(paired_eligible(common, facial, CameraState.AVAILABLE,
                        "s", 7, clock_id="epoch-1", base_prediction_ms=4,
                        extended_prediction_ms=6))

    def test_paired_rejects_bad_common_or_facial_inputs(self):
        valid = FeatureTiming("s", 1, 2, 3, "epoch-1")
        for bad in (FeatureTiming("s", 1, 2, 5, "epoch-1"),
                    FeatureTiming("s", 1, 2, None, "epoch-1"),
                    FeatureTiming("s", 1, 2, 3, "epoch-2"),
                    FeatureTiming("other", 1, 2, 3, "epoch-1")):
            with self.subTest(common=bad):
                self.assertFalse(paired_eligible((valid, bad), (valid,),
                                 CameraState.AVAILABLE, "s", 7,
                                 clock_id="epoch-1", base_prediction_ms=4,
                                 extended_prediction_ms=4))
            with self.subTest(facial=bad):
                self.assertFalse(paired_eligible((valid,), (valid, bad),
                                 CameraState.AVAILABLE, "s", 7,
                                 clock_id="epoch-1", base_prediction_ms=4,
                                 extended_prediction_ms=4))

    def test_paired_prediction_cutoffs(self):
        valid = (FeatureTiming("s", 1, 2, 3, "epoch-1"),)
        for base, extended in ((7, 6), (4, 7), (None, 6), (4, None),
                               (2, 6), (4, 2), (True, 6), (4, 6.0)):
            with self.subTest(base=base, extended=extended):
                self.assertFalse(paired_eligible(valid, valid,
                                 CameraState.AVAILABLE, "s", 7,
                                 clock_id="epoch-1", base_prediction_ms=base,
                                 extended_prediction_ms=extended))

    def test_paired_requires_both_input_sets_and_camera(self):
        valid = (FeatureTiming("s", 1, 2, 3, "epoch-1"),)
        for common, facial in (((), valid), (valid, ()), ((), ())):
            self.assertFalse(paired_eligible(common, facial,
                             CameraState.AVAILABLE, "s", 7,
                             clock_id="epoch-1", base_prediction_ms=4,
                             extended_prediction_ms=6))
        for state in CameraState:
            self.assertEqual(paired_eligible(valid, valid, state, "s", 7,
                             clock_id="epoch-1", base_prediction_ms=4,
                             extended_prediction_ms=6),
                             state is CameraState.AVAILABLE)


if __name__ == "__main__":
    unittest.main()
