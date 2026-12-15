"""Technical sessions only; no participants or recruitment."""
import argparse
import json
import time

from acquisition import Acquisition, Journal, canonical
from interface import Trial
from simulator import SCENARIOS, allocation, allocation_schedule

BREAK_MS = 30_000


def trial_limit(scenario):
    return 60_000 if len(SCENARIOS[scenario]) == 1 else 180_000


def plan(n, seed, index):
    schedule = allocation_schedule(n, seed)
    if type(index) is not int or not 0 <= index < n:
        raise ValueError('invalid technical schedule index')
    slot = schedule[index]
    return dict(n=n, seed=seed, index=index, schedule=list(schedule), slot=slot,
                trials=[dict(variant=v, scenario=s, limit_ms=trial_limit(s))
                        for v, s in allocation(slot)], break_ms=BREAK_MS)


def read_session(journal):
    row = journal.db.execute('SELECT plan, state, reason FROM session WHERE id=1').fetchone()
    if row is None:
        raise ValueError('missing technical session plan')
    stored, state, reason = row
    stored = json.loads(stored)
    if stored != plan(stored['n'], stored['seed'], stored['index']):
        raise ValueError('session plan differs from allocation')
    if state not in ('open', 'stopping', 'interrupted', 'complete'):
        raise ValueError('invalid session state')
    if ((state in ('open', 'complete') and reason is not None) or
            (state in ('stopping', 'interrupted') and reason not in ('withdrawal', 'fault'))):
        raise ValueError('invalid session reason')
    records = journal.records()
    if len(records) > 4:
        raise ValueError('too many trials')
    trials = []
    for i, spec in enumerate(stored['trials'], 1):
        record = None
        if i <= len(records):
            record_id, record = records[i-1]
            result = record['trial']
            if (record_id != i or result['scenario'] != spec['scenario'] or
                    result['variant'] != spec['variant'] or record['limit_ms'] != spec['limit_ms'] or
                    (i < len(records) and (record['phase'] != 'done' or
                     record['recovered'] or result['termination'] not in ('success', 'timeout')))):
                raise ValueError('trial differs from session plan or history')
            rating = record['mental_demand']
            if rating is not None and rating % 5:
                raise ValueError('rating not on technical grid')
        trials.append(dict(period=i, **spec, record=record,
                           status='not_started' if record is None else record['phase']))
    if state in ('complete', 'interrupted') and any(t['status'] in ('task', 'rating') for t in trials):
        raise ValueError('terminal session contains an unfinished trial')
    if state == 'complete' and not completed(trials):
        raise ValueError('invalid complete session')
    return dict(schema_version=1, data_kind='synthetic_technical', plan=stored,
                state=state, reason=reason, trials=trials)


def completed(trials):
    return all(t['status'] == 'done' and not t['record']['recovered'] and
               t['record']['trial']['termination'] in ('success', 'timeout') for t in trials)


def set_state(journal, state, reason=None):
    with journal.db:
        journal.db.execute('UPDATE session SET state=?, reason=? WHERE id=1', (state, reason))


class Session:
    """One exclusive technical run with four prescribed trials."""
    def __init__(self, path, n, seed, index, *, clock=None):
        spec = plan(n, seed, index)
        self.clock = clock
        self.now = time.monotonic_ns if clock is None else clock
        self.active, self.break_started = None, None
        self.journal = Journal(path)
        try:
            with self.journal.db:
                self.journal.db.execute('CREATE TABLE session (id INTEGER PRIMARY KEY CHECK(id=1), '
                                        'plan TEXT NOT NULL, state TEXT NOT NULL, reason TEXT)')
                self.journal.db.execute('INSERT INTO session VALUES (1, ?, ?, NULL)',
                                        (canonical(spec), 'open'))
        except BaseException:
            self.journal.close()
            raise

    def report(self):
        return read_session(self.journal)

    def break_remaining_ms(self):
        if self.break_started is None:
            return 0
        remaining = BREAK_MS * 1_000_000 - (self.now() - self.break_started)
        return max(0, (remaining + 999_999) // 1_000_000)

    def start_next(self, *, before_start=None):
        report = self.report()
        if report['state'] != 'open' or self.active is not None:
            raise RuntimeError('session cannot start another trial')
        started = [t for t in report['trials'] if t['record'] is not None]
        if len(started) == 4 or any(t['status'] != 'done' or t['record']['recovered'] or
                                   t['record']['trial']['termination'] not in ('success', 'timeout')
                                   for t in started):
            raise RuntimeError('invalid preceding trial history')
        if started and (self.break_started is None or
                        self.break_remaining_ms() > 0):
            raise RuntimeError('30 second break not finished')
        spec = report['trials'][len(started)]
        self.active = Acquisition(Trial(spec['scenario'], spec['variant'], spec['limit_ms']),
                                  self.journal, self.clock)
        if before_start is not None:
            before_start(self.active)
        self.active.start()
        return spec['period']

    def _active(self):
        if self.active is None or self.report()['state'] != 'open':
            raise RuntimeError('no active technical trial')
        return self.active

    def act(self, action):
        return self._active().act(action)

    def poll(self):
        return self._active().poll()

    def finish(self, reason):
        return self._active().finish(reason)

    def record(self, rating):
        if rating is not None and (type(rating) is not int or rating % 5 or not 0 <= rating <= 100):
            raise ValueError('rating must be 0–100 in steps of five or missing')
        active = self._active()
        result = active.record(rating)
        reason = active.trial.result['termination']
        self.break_started = self.now()
        if reason in ('withdrawal', 'fault'):
            set_state(self.journal, 'interrupted', reason)
        elif completed(self.report()['trials']):
            set_state(self.journal, 'complete')
        self.active = None
        return result

    def interrupt(self):
        if self.report()['state'] != 'open':
            raise RuntimeError('session already closed')
        set_state(self.journal, 'stopping', 'withdrawal')
        if self.active is not None:
            self.active.close()
        set_state(self.journal, 'interrupted', 'withdrawal')
        self.active = None
        return self.report()

    def close(self):
        """Release SQLite; an open session must be finalized by offline recovery."""
        self.journal.close()


def recover(path):
    """Only after the owning process stops: never resume interrupted sessions."""
    journal = Journal(path, create=False)
    try:
        before = read_session(journal)
        if before['state'] in ('complete', 'interrupted'):
            return before
        journal.recover()
        report = read_session(journal)
        if before['state'] == 'open' and completed(report['trials']):
            set_state(journal, 'complete')
        else:
            last = next((t['record'] for t in reversed(report['trials']) if t['record'] is not None), None)
            termination = last['trial']['termination'] if last else None
            reason = before['reason'] or (termination if termination in ('withdrawal', 'fault') else 'fault')
            set_state(journal, 'interrupted', reason)
        return read_session(journal)
    finally:
        journal.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--technical', action='store_true', required=True)
    parser.add_argument('--db', required=True, help='local SQLite outside repository')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--recover', action='store_true', help='only after owning process stops')
    mode.add_argument('--gui', action='store_true', help='technical four-trial panel')
    parser.add_argument('--n', type=int, default=20)
    parser.add_argument('--seed', type=int, default=20261214)
    parser.add_argument('--index', type=int, default=0)
    args = parser.parse_args()
    if args.recover:
        report = recover(args.db)
    elif args.gui:
        from interface import Panel, tk
        if tk is None:
            parser.error('Tkinter unavailable')
        root = tk.Tk()
        session = None
        try:
            session = Session(args.db, args.n, args.seed, args.index)
            Panel(root, session=session)
            root.mainloop()
            report = session.report()
        finally:
            if session is not None:
                session.close()
            try:
                root.destroy()
            except tk.TclError:
                pass
    else:
        now = [0]
        session = Session(args.db, args.n, args.seed, args.index, clock=lambda: now[0])
        try:
            for i in range(4):
                session.start_next()
                for action in SCENARIOS[session.active.trial.scenario]:
                    now[0] += 100_000_000
                    session.act(action)
                session.record(None if i == 1 else 50)
                now[0] += BREAK_MS * 1_000_000
            report = session.report()
        finally:
            session.close()
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
