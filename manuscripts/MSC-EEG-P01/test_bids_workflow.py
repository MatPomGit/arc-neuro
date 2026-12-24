"""Synthetic EO/EC end-to-end export check against the pinned source.

Run in an environment with app-eeg-neurolyze's [bids] dependencies.
No measured EEG or human data are used.
"""
import csv
import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import numpy as np
from eeg_athenalyze.archive import load_recording
from eeg_athenalyze.experiments.eyes_open_closed import (
    EyesOpenClosedConfig,
    run_eyes_open_closed,
)
from eeg_athenalyze.recording import SyntheticConfig
from eeg_athenalyze.bids import export_bids, validate_bids


class SyntheticBidsWorkflow(unittest.TestCase):
    def test_eoec_export(self):
        import mne
        self.assertIsNotNone(shutil.which("bids-validator-deno"),
                             "Install the official validator via the bids extra")
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            run = run_eyes_open_closed(root, config=EyesOpenClosedConfig(
                stabilization_seconds=0.5, eyes_open_seconds=4,
                break_seconds=0.5, eyes_closed_seconds=4,
                participant_id="sub001", session_id="session01",
                synthetic=SyntheticConfig(
                    sample_rate_hz=128, seed=10, oscillations_uv=(),
                    alpha_amplitude_uv=10, line_noise_amplitude_uv=0,
                    noise_amplitude_uv=0, blink_rate_hz=0,
                    muscle_burst_rate_hz=0)))
            source = run.archive_path
            digest = hashlib.sha256(source.read_bytes()).digest()
            recording = load_recording(source)
            dataset = export_bids(source, root / "dataset")
            raw = mne.io.read_raw_brainvision(
                next(dataset.rglob("*_eeg.vhdr")), preload=True, verbose="ERROR")
            original = np.asarray(recording.samples_uv).T
            restored = raw.get_data() * 1e6
            self.assertEqual(original.shape, (4, 1152))
            self.assertEqual(restored.shape, original.shape)
            self.assertEqual(raw.ch_names, list(recording.channel_names))
            self.assertEqual(raw.info["sfreq"], recording.sample_rate_hz)
            # Same absolute tolerance as the pinned exporter (1e-8 V),
            # without an additional relative tolerance.
            np.testing.assert_allclose(restored, original, atol=0.01, rtol=0)
            with next(dataset.rglob("*_events.tsv")).open(encoding="utf-8") as stream:
                events = list(csv.DictReader(stream, delimiter="\t"))
            expected = recording.metadata["events"]
            self.assertEqual(len(events), len(expected))
            for actual, event in zip(events, expected):
                self.assertEqual(actual["trial_type"], event["condition"])
                self.assertAlmostEqual(float(actual["onset"]), event["onset_seconds"], delta=1e-9)
                self.assertAlmostEqual(float(actual["duration"]), event["duration_seconds"], delta=1e-9)
            self.assertEqual(hashlib.sha256(source.read_bytes()).digest(), digest)
            self.assertEqual(validate_bids(dataset), 0)
            report = json.loads((root / "dataset.bids-validation.json").read_text())
            issues = json.loads(report["stdout"])["issues"]["issues"]
            errors = sum(x["severity"] == "error" for x in issues)
            self.assertEqual(errors, 0)
            print(f"channels={len(raw.ch_names)}; samples={raw.n_times}; "
                  f"max_sample_error_uv={np.max(np.abs(restored-original)):.9e}; "
                  f"events={len(events)}; validator_errors={errors}; "
                  f"warnings={sum(x['severity']=='warning' for x in issues)}")


if __name__ == "__main__":
    unittest.main()
