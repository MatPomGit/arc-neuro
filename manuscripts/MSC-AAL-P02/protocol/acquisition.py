"""Local technical acquisition only; SQLite checkpoints, no participant data."""
import copy
import json
import sqlite3
import time
from pathlib import Path

from simulator import Event, replay


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def snapshot(trial, clock_kind):
    result = copy.deepcopy(trial.result)
    if trial.phase == 'task':
        result['termination'] = None
    return json.loads(canonical({
        'schema_version': 2, 'data_kind': 'synthetic_technical',
        'clock_kind': clock_kind, 'phase': trial.phase,
        'limit_ms': trial.limit_ms, 'trial': result,
        'timing_complete': trial.phase != 'task', 'recovered': False,
        'exposure_lower_bound_ms': result['exposure_ms'],
        'mental_demand': trial.rating,
        'rating_missing': trial.rating is None if trial.phase == 'done' else None,
    }))


def validate(record):
    """Verify phase, timing, rating and the entire replay, including errors."""
    if record['schema_version'] != 2 or record['data_kind'] != 'synthetic_technical':
        raise ValueError('unsupported record')
    phase, result = record['phase'], record['trial']
    limit, bound = record['limit_ms'], record['exposure_lower_bound_ms']
    if (phase not in ('task', 'rating', 'done') or
            record['clock_kind'] not in ('monotonic_ns', 'test') or
            type(limit) is not int or type(bound) is not int or not 0 <= bound <= limit or limit == 0):
        raise ValueError('invalid phase or timing')
    rating = record['mental_demand']
    if rating is not None and (type(rating) is not int or not 0 <= rating <= 100):
        raise ValueError('invalid rating')
    if phase == 'done':
        if record['rating_missing'] is not (rating is None):
            raise ValueError('inconsistent rating')
    elif rating is not None or record['rating_missing'] is not None:
        raise ValueError('premature rating')
    reason = result['termination']
    complete = record['timing_complete']
    if type(complete) is not bool or type(record['recovered']) is not bool:
        raise ValueError('invalid timing flag')
    if record['recovered'] and (phase != 'done' or rating is not None):
        raise ValueError('invalid recovery marker')
    if phase == 'task':
        if complete or reason is not None or bound >= limit:
            raise ValueError('invalid active trial')
    elif complete:
        if reason not in ('success', 'timeout', 'withdrawal', 'fault') or (reason == 'timeout') != (bound == limit):
            raise ValueError('invalid termination')
    elif phase != 'done' or reason != 'fault' or bound >= limit or rating is not None or not record['recovered']:
        raise ValueError('invalid recovery')
    events = [Event(e['time_ms'], e['action']) for e in result['trace']]
    if any(e.time_ms >= limit for e in events):
        raise ValueError('action at or after deadline')
    expected = replay(result['scenario'], result['variant'], events, bound,
                      reason if reason in ('withdrawal', 'fault') else 'timeout')
    if phase == 'task':
        if expected['success']:
            raise ValueError('success in active trial')
        expected['termination'] = None
    elif not complete:
        expected['exposure_ms'] = None
    if json.loads(canonical(expected)) != result:
        raise ValueError('record differs from replay')
    return record


class Journal:
    """One exclusive new database per technical run; recover only after exit."""
    def __init__(self, path, create=True):
        path = Path(path).resolve()
        if create:
            path.touch(mode=0o600, exist_ok=False)
        elif not path.is_file():
            raise FileNotFoundError(path)
        self.db = sqlite3.connect(path.as_uri() + '?mode=rw', uri=True)
        self.db.execute('PRAGMA synchronous=FULL')
        if create:
            with self.db:
                self.db.execute('CREATE TABLE trials (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)')

    def close(self):
        self.db.close()

    def start(self, record):
        validate(record)
        if record['phase'] != 'task':
            raise ValueError('expected initial checkpoint')
        with self.db:
            return self.db.execute('INSERT INTO trials(payload) VALUES (?)', (canonical(record),)).lastrowid

    def save(self, trial_id, record):
        validate(record)
        with self.db:
            previous = self.db.execute('SELECT payload FROM trials WHERE id=?', (trial_id,)).fetchone()
            if previous is None:
                raise ValueError('unknown trial')
            old = validate(json.loads(previous[0]))
            a, b = old['trial'], record['trial']
            if (old['phase'], record['phase']) not in (('task', 'task'), ('task', 'rating'), ('rating', 'done')):
                raise ValueError('invalid checkpoint transition')
            if (old['clock_kind'] != record['clock_kind'] or old['limit_ms'] != record['limit_ms'] or
                    (a['scenario'], a['variant']) != (b['scenario'], b['variant']) or
                    b['trace'][:len(a['trace'])] != a['trace'] or
                    record['exposure_lower_bound_ms'] < old['exposure_lower_bound_ms'] or
                    (old['phase'] == 'rating' and a != b)):
                raise ValueError('checkpoint changes committed history')
            changed = self.db.execute('UPDATE trials SET payload=? WHERE id=? AND payload=?',
                                      (canonical(record), trial_id, previous[0])).rowcount
            if changed != 1:
                raise RuntimeError('concurrent checkpoint')

    def records(self):
        return [(i, validate(json.loads(p))) for i, p in self.db.execute('SELECT id,payload FROM trials ORDER BY id')]

    def recover(self):
        """After the owning process stops, finalize incomplete trials once."""
        recovered = 0
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            for i, record in self.records():
                if record['phase'] == 'done':
                    continue
                if record['phase'] == 'task':
                    result = record['trial']
                    events = [Event(e['time_ms'], e['action']) for e in result['trace']]
                    result = replay(result['scenario'], result['variant'], events,
                                    record['exposure_lower_bound_ms'], 'fault')
                    result['exposure_ms'] = None
                    record['trial'] = json.loads(canonical(result))
                    record['timing_complete'] = False
                record['phase'], record['rating_missing'], record['recovered'] = 'done', True, True
                validate(record)
                self.db.execute('UPDATE trials SET payload=? WHERE id=?', (canonical(record), i))
                recovered += 1
        return recovered


class Acquisition:
    """Publish the new in-memory state only after its checkpoint commits."""
    def __init__(self, trial, journal=None, clock=None):
        self.trial, self.journal = trial, journal
        self.clock = time.monotonic_ns if clock is None else clock
        self.clock_kind = 'monotonic_ns' if clock is None else 'test'
        self.origin = None
        self.trial_id = None

    def start(self):
        if self.origin is not None or self.trial.phase != 'task':
            raise RuntimeError('trial already started')
        if self.journal is not None:
            self.trial_id = self.journal.start(snapshot(self.trial, self.clock_kind))
        self.origin = self.clock()

    def elapsed(self):
        if self.origin is None:
            raise RuntimeError('trial not started')
        elapsed = (self.clock() - self.origin) // 1_000_000
        if elapsed < self.trial.result['exposure_ms']:
            raise ValueError('clock moved backwards')
        return elapsed

    def _apply(self, method, *args):
        trial = copy.deepcopy(self.trial)
        getattr(trial, method)(*args)
        record = validate(snapshot(trial, self.clock_kind))
        if self.journal is not None:
            self.journal.save(self.trial_id, record)
        self.trial = trial
        return canonical(record)

    def act(self, action):
        return self._apply('act', action, self.elapsed())

    def poll(self):
        if self.trial.phase == 'task' and self.elapsed() >= self.trial.limit_ms:
            self._apply('finish', 'timeout', self.trial.limit_ms)
            return True
        return False

    def finish(self, reason):
        if reason == 'timeout':
            return self.poll()
        return self._apply('finish', reason, self.elapsed())

    def record(self, rating):
        return self._apply('record', rating)

    def reset(self):
        trial = copy.deepcopy(self.trial)
        trial.reset()
        self.trial, self.origin, self.trial_id = trial, None, None

    def close(self):
        if self.trial.phase == 'task':
            self.finish('withdrawal')
        if self.trial.phase == 'rating':
            return self.record(None)
        return None
