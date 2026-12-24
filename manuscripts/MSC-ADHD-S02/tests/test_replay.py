import copy
import itertools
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

    def test_sequence_perturbations(self):
        records = [copy.deepcopy(self.record) for _ in range(3)]
        for i, record in enumerate(records):
            record["event"].update(event_id=f"synthetic-{i}", sequence_number=i,
                                   event_type=("session_started", "adaptation_decision",
                                               "session_ended")[i], monotonic_ms=i)
        manifest = {k: records[0]["event"][k] for k in (
            "session_id", "participant_pseudonym", "event_schema_version",
            "intervention_version", "configuration_hash")}
        manifest.update(first=0, last=2)
        expected = [r["event"] for r in records]
        self.assertEqual(qualify_sequence(records, manifest, self.queue), expected)
        for name, variant in (
            ("identical_duplicate", records + [copy.deepcopy(records[1])]),
            ("reordered", list(reversed(records))),
        ):
            with self.subTest(case=name):
                self.assertEqual(qualify_sequence(variant, manifest, self.queue), expected)
        equal_time = copy.deepcopy(records)
        equal_time[1]["event"]["monotonic_ms"] = 0
        self.assertEqual(qualify_sequence(equal_time, manifest, self.queue),
                         [r["event"] for r in equal_time])
        conflicting_id = copy.deepcopy(records[1])
        conflicting_id["event"]["monotonic_ms"] = 2
        conflicting_sequence = copy.deepcopy(records[1])
        conflicting_sequence["event"]["event_id"] = "synthetic-conflict"
        regression = copy.deepcopy(records)
        regression[1]["event"]["monotonic_ms"] = 3
        version = copy.deepcopy(records)
        version[1]["event"]["intervention_version"] = "synthetic-other-version"
        boundary = copy.deepcopy(records)
        boundary[-1]["event"]["event_type"] = "adaptation_decision"
        for name, variant, diagnostic in (
            ("identity_conflict", records + [conflicting_id], "Integrity conflict for event_id"),
            ("sequence_conflict", records + [conflicting_sequence], "sequence conflict or gap"),
            ("internal_gap", [records[0], records[2]], "sequence conflict or gap"),
            ("missing_boundary", boundary, "missing session boundary"),
            ("clock_regression", regression, "monotonic clock regression"),
            ("version_mismatch", version, "provenance mismatch: intervention_version"),
        ):
            with self.subTest(case=name):
                with self.assertRaisesRegex(ValueError, diagnostic):
                    qualify_sequence(variant, manifest, self.queue)

    def test_duplicate_boundaries(self):
        records = [copy.deepcopy(self.record) for _ in range(3)]
        for i, record in enumerate(records):
            record["event"].update(event_id=f"boundary-{i}", sequence_number=i,
                                   event_type=("session_started", "adaptation_decision",
                                               "session_ended")[i], monotonic_ms=i)
        manifest = {k: records[0]["event"][k] for k in (
            "session_id", "participant_pseudonym", "event_schema_version",
            "intervention_version", "configuration_hash")}
        manifest.update(first=0, last=2)
        duplicates = records + [copy.deepcopy(records[0]), copy.deepcopy(records[-1])]
        self.assertEqual(qualify_sequence(duplicates, manifest, self.queue),
                         [r["event"] for r in records])
        for boundary in ("session_started", "session_ended"):
            with self.subTest(boundary=boundary):
                variant = copy.deepcopy(records)
                variant[1]["event"]["event_type"] = boundary
                with self.assertRaisesRegex(ValueError, "additional session boundary"):
                    qualify_sequence(variant, manifest, self.queue)

    def test_reference_finite_domain(self):
        """Compare every valid discrete reference input with a separate decision table."""
        root = pinned_checkout(os.environ["S02_ADAPT"], "adapt")
        controller = load_module(root / "scripts/replay_controller.py", "s02_finite")
        rules = load_json(Path(__file__).resolve().parents[1] /
                          "contracts/config/controller_rules.example.json")
        self.assertEqual(rules["cognitive_level"], {"minimum": 0, "maximum": 4, "step": 1})
        self.assertEqual(rules["sensory_level"], {"minimum": 0, "maximum": 3, "step": 1})
        # The table evaluates named predicates in the specification's priority
        # order. A separate transition table supplies signed level increments.
        conditions = (
            ("safety_override", "safe_stop"),
            ("child_stop", "safe_stop"),
            ("child_pause", "pause"),
            ("sensory_overload", "decrease_sensory"),
            ("performance_below_with_sensory_load", "decrease_sensory"),
            ("performance_below", "decrease_cognitive"),
            ("recovery_not_observed", "hold"),
            ("performance_above", "increase_cognitive"),
            ("hold", "hold"),
        )
        self.assertEqual(rules["priority"], [reason for reason, _ in conditions])
        self.assertEqual(rules["actions"], dict(conditions))
        steps = {"decrease_sensory": (0, -1), "decrease_cognitive": (-1, 0),
                 "increase_cognitive": (1, 0)}
        flags = ("safety_override", "child_stop", "child_pause", "sensory_overload")
        count = 0
        for bits, performance, recovery, cognitive, sensory in itertools.product(
                itertools.product((False, True), repeat=4),
                ("above", "within", "below"), ("none", "stable", "not_observed"),
                range(5), range(4)):
            inputs = dict(zip(flags, bits))
            inputs.update(performance_state=performance, recovery_state=recovery,
                          cognitive_level=cognitive, sensory_level=sensory)
            active = (*bits, performance == "below" and sensory != 0,
                      performance == "below", recovery == "not_observed",
                      performance == "above", True)
            reason, action = next(pair for pair, enabled in zip(conditions, active) if enabled)
            dc, ds = steps.get(action, (0, 0))
            proposed = cognitive + dc, sensory + ds
            bounded = (min(4, max(0, proposed[0])), min(3, max(0, proposed[1])))
            expected = {"controller_version": rules["controller_version"],
                        "reason_code": reason, "proposed_action": action,
                        "previous_cognitive_level": cognitive,
                        "previous_sensory_level": sensory,
                        "cognitive_level": bounded[0], "sensory_level": bounded[1],
                        "clipped": proposed != bounded}
            self.assertEqual(controller.replay_decision(inputs, rules), expected, inputs)
            count += 1
        self.assertEqual(count, 2880)
