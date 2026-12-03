"""Synthetic reference checks; no participant data or hardware validation."""
import sys
import unittest
from pathlib import Path

ANALYSIS = Path(__file__).resolve().parents[1] / "analysis"
sys.path.insert(0, str(ANALYSIS))
try:
    from prediction_cutoff import CameraState, Cutoff, FeatureTiming, camera_eligible, qualify
finally:
    sys.path.remove(str(ANALYSIS))


class PredictionCutoffTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(qualify(FeatureTiming("s", 1, 2, 3), "s", 4), Cutoff.ACCEPT)

    def test_boundary_and_delayed(self):
        for sample, end, available in [(4, 4, 4), (1, 4, 4), (1, 2, 4), (1, 2, 5)]:
            with self.subTest(times=(sample, end, available)):
                self.assertEqual(qualify(FeatureTiming("s", sample, end, available), "s", 4),
                                 Cutoff.AT_OR_AFTER_CUTOFF)

    def test_unknown(self):
        for times in [(None, 2, 3, 4), (1, None, 3, 4), (1, 2, None, 4), (1, 2, 3, None)]:
            with self.subTest(times=times):
                self.assertEqual(qualify(FeatureTiming("s", *times[:3]), "s", times[3]),
                                 Cutoff.UNKNOWN_TIME)

    def test_invalid_times(self):
        for value in [-1, True, 1.5, float("nan"), "1"]:
            with self.subTest(value=value):
                self.assertEqual(qualify(FeatureTiming("s", value, 2, 3), "s", 4),
                                 Cutoff.INVALID_TIME)

    def test_wrong_order(self):
        for times in [(3, 2, 3), (1, 3, 2)]:
            self.assertEqual(qualify(FeatureTiming("s", *times), "s", 4), Cutoff.INVALID_ORDER)

    def test_other_session(self):
        self.assertEqual(qualify(FeatureTiming("old", 1, 2, 3), "new", 4),
                         Cutoff.WRONG_SESSION)

    def test_camera_states(self):
        timing = FeatureTiming("s", 1, 2, 3)
        for state in CameraState:
            with self.subTest(state=state):
                self.assertEqual(camera_eligible(state, timing, "s", 4),
                                 state is CameraState.AVAILABLE)
        self.assertFalse(camera_eligible(CameraState.AVAILABLE, timing, "s", 3))


if __name__ == "__main__":
    unittest.main()
