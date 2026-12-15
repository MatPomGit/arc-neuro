"""Technical session tests, no human measurements."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROTOCOL = Path(__file__).resolve().parents[1] / 'protocol'
sys.path.insert(0, str(PROTOCOL))
try:
    from session import BREAK_MS, Session, recover
    from simulator import SCENARIOS, allocation, allocation_schedule
finally:
    sys.path.pop(0)


class SessionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'session.sqlite'
        self.now = 0

    def make(self, index=0, seed=7, path=None):
        return Session(path or self.path, 20, seed, index, clock=lambda: self.now)

    def advance(self, ms):
        self.now += ms * 1_000_000

    def solve(self, s, rating=50):
        for action in SCENARIOS[s.active.trial.scenario]:
            self.advance(10)
            s.act(action)
        s.record(rating)

    def test_all_slots_order_and_complete(self):
        slots = allocation_schedule(20, 7)
        for slot in range(8):
            with self.subTest(slot=slot):
                s = self.make(slots.index(slot), path=self.path.with_name(f'{slot}.sqlite'))
                try:
                    for i, (variant, scenario) in enumerate(allocation(slot), 1):
                        self.assertEqual(s.start_next(), i)
                        self.assertEqual((s.active.trial.variant, s.active.trial.scenario), (variant, scenario))
                        self.assertEqual(s.active.trial.limit_ms, 60_000 if scenario.startswith('simple') else 180_000)
                        self.solve(s, None if i == 2 else 0)
                        self.advance(BREAK_MS)
                    report = s.report()
                    self.assertEqual(report['state'], 'complete')
                    self.assertEqual(report['plan']['schedule'], list(slots))
                    self.assertEqual([t['status'] for t in report['trials']], ['done'] * 4)
                    self.assertEqual([t['record']['mental_demand'] for t in report['trials']], [0, None, 0, 0])
                    self.assertTrue(report['trials'][1]['record']['rating_missing'])
                    with self.assertRaises(RuntimeError):
                        s.start_next()
                finally:
                    s.close()
                self.assertEqual(recover(self.path.with_name(f'{slot}.sqlite')), report)

    def test_break_boundary_and_timeout(self):
        s = self.make()
        self.addCleanup(s.close)
        s.start_next()
        self.advance(s.active.trial.limit_ms)
        self.assertTrue(s.poll())
        s.record(100)
        self.assertEqual(s.report()['trials'][0]['record']['trial']['termination'], 'timeout')
        self.advance(BREAK_MS - 1)
        with self.assertRaises(RuntimeError):
            s.start_next()
        self.advance(1)
        self.assertEqual(s.start_next(), 2)
        self.assertEqual(s.active.elapsed(), 0)
        self.assertEqual(s.active.trial.events, [])

    def test_rating_and_invalid_operations(self):
        s = self.make()
        self.addCleanup(s.close)
        with self.assertRaises(RuntimeError):
            s.act('light')
        s.start_next()
        with self.assertRaises(RuntimeError):
            s.start_next()
        with self.assertRaises(RuntimeError):
            s.record(50)
        for action in SCENARIOS[s.active.trial.scenario]:
            s.act(action)
        for rating in (1, 49, 105, -5, True, 5.0):
            with self.assertRaises(ValueError):
                s.record(rating)
        s.record(0)
        with self.assertRaises(RuntimeError):
            s.record(5)

    def test_interruption_before_start_during_trial_and_break(self):
        for when in ('before', 'task', 'break'):
            with self.subTest(when=when):
                path = self.path.with_name(f'{when}.sqlite')
                s = self.make(path=path)
                if when != 'before':
                    s.start_next()
                if when == 'break':
                    self.solve(s)
                report = s.interrupt()
                self.assertEqual(report['state'], 'interrupted')
                self.assertEqual(report['reason'], 'withdrawal')
                self.assertEqual([t['status'] for t in report['trials']],
                                 ['not_started'] * 4 if when == 'before' else ['done'] + ['not_started'] * 3)
                if when == 'task':
                    self.assertTrue(report['trials'][0]['record']['rating_missing'])
                with self.assertRaises(RuntimeError):
                    s.start_next()
                s.close()
                self.assertEqual(recover(path), report)

    def test_explicit_fault_with_rating(self):
        s = self.make()
        self.addCleanup(s.close)
        s.start_next()
        s.finish('fault')
        s.record(35)
        report = s.report()
        self.assertEqual(report['state'], 'interrupted')
        self.assertEqual(report['reason'], 'fault')
        self.assertEqual(report['trials'][0]['record']['mental_demand'], 35)

    def test_crash_recovery_during_task_and_rating(self):
        code = '''
import os, sys
sys.path.insert(0, sys.argv[1])
from session import Session
from simulator import SCENARIOS
now = [0]
s = Session(sys.argv[2], 20, 7, 0, clock=lambda: now[0])
s.start_next()
now[0] = 123000000
if sys.argv[3] == 'rating':
    for action in SCENARIOS[s.active.trial.scenario]:
        s.act(action)
else:
    s.act('alarm')
os._exit(23)
'''
        for when in ('task', 'rating'):
            with self.subTest(when=when):
                path = self.path.with_name(f'{when}.sqlite')
                proc = subprocess.run([sys.executable, '-c', code, str(PROTOCOL), str(path), when], check=False)
                self.assertEqual(proc.returncode, 23)
                report = recover(path)
                self.assertEqual(report['state'], 'interrupted')
                self.assertEqual(report['reason'], 'fault')
                record = report['trials'][0]['record']
                self.assertTrue(record['recovered'])
                self.assertTrue(record['rating_missing'])
                self.assertEqual(record['timing_complete'], when == 'rating')
                self.assertEqual(record['trial']['exposure_ms'], 123 if when == 'rating' else None)
                self.assertEqual(record['exposure_lower_bound_ms'], 123)
                self.assertEqual([t['status'] for t in report['trials']], ['done'] + ['not_started'] * 3)
                self.assertEqual(recover(path), report)

    def test_recover_open_break_and_preserve_completed_trials(self):
        s = self.make()
        s.start_next()
        self.solve(s, 45)
        before = s.report()['trials'][0]['record']
        s.close()
        report = recover(self.path)
        self.assertEqual(report['state'], 'interrupted')
        self.assertEqual(report['reason'], 'fault')
        self.assertEqual(report['trials'][0]['record'], before)
        self.assertEqual(recover(self.path), report)

    def test_failed_rating_commit_and_recovery(self):
        s = self.make()
        s.start_next()
        for action in SCENARIOS[s.active.trial.scenario]:
            s.act(action)
        s.journal.db.execute("CREATE TRIGGER fail_write BEFORE UPDATE ON trials BEGIN SELECT RAISE(ABORT, 'test'); END")
        import sqlite3
        with self.assertRaises(sqlite3.IntegrityError):
            s.record(50)
        self.assertEqual(s.active.trial.phase, 'rating')
        self.assertEqual(s.report()['trials'][0]['status'], 'rating')
        s.journal.db.execute('DROP TRIGGER fail_write')
        s.close()
        self.assertTrue(recover(self.path)['trials'][0]['record']['rating_missing'])


if __name__ == '__main__':
    unittest.main()
