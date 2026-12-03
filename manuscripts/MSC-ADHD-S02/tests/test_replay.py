import copy
import os
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from conformance import pinned_checkout, load_module, load_json
from replay import qualify_sequence, evaluate_reference


class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = pinned_checkout(os.environ["S02_EVENTS"], "events")
        cls.queue = load_module(root / "scripts/validate_telemetry_queue.py", "s02_queue")
        cls.record = load_json(root / "examples/telemetry_queue.pending.json")

    def test_reference(self):
        self.assertTrue(evaluate_reference(os.environ["S02_ADAPT"]))

    def test_bounded_session(self):
        records = [copy.deepcopy(self.record) for _ in range(2)]
        for i, record in enumerate(records):
            record["event"].update(event_id=f"synthetic-{i}", sequence_number=i,
                                   event_type=("session_started", "session_ended")[i],
                                   monotonic_ms=i)
        manifest = {k: records[0]["event"][k] for k in ("session_id", "participant_pseudonym",
                    "event_schema_version", "intervention_version", "configuration_hash")}
        manifest.update(first=0, last=1)
        self.assertEqual(len(qualify_sequence(records, manifest, self.queue)), 2)
        with self.assertRaises(ValueError):
            qualify_sequence(records[:1], manifest, self.queue)
