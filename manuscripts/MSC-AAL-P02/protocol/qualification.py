"""Technical qualification of MSC-AAL-P02; no participants or physical latency claims."""
import argparse
import copy
import hashlib
import json
import math
import platform
import statistics
import sys
import tempfile
import time
from pathlib import Path

from simulator import CONTROLS, SCENARIOS, Event, presentation, replay


def require(condition, message):
    if not condition:
        raise ValueError(message)


def without_highlight(result):
    result = copy.deepcopy(result)
    result.pop('variant')
    for view in (result['initial_view'], result['final_view'], *result['trace']):
        view.pop('highlight')
    return result


def audit_scenarios():
    """Exhaustive outgoing edges of all reachable nonterminal states, in S and A."""
    rows = []
    for scenario, steps in SCENARIOS.items():
        require(len(set(steps)) == len(steps) and set(steps) <= set(CONTROLS)
                and 'alarm' not in steps, 'invalid reference path')
        checked = 0
        for pos, expected in enumerate(steps):
            for action in CONTROLS:
                events = [Event(i + 1, a) for i, a in enumerate((*steps[:pos], action))]
                s, a = (replay(scenario, v, events, len(events)) for v in ('S', 'A'))
                require(without_highlight(s) == without_highlight(a), 'S/A transition differs')
                edge = a['trace'][-1]
                require(edge['accepted'] == (action == expected), 'unexpected acceptance')
                require(edge['critical'] == (action == 'alarm'), 'unexpected critical error')
                require(edge['highlight'] == expected and s['trace'][-1]['highlight'] is None,
                        'incorrect pre-action highlight')
                next_pos = pos + int(action == expected)
                require(a['final_view'] == presentation(scenario, 'A', next_pos), 'incorrect state')
                require(a['success'] == (next_pos == len(steps)), 'incorrect terminal state')
                checked += 1
        rows.append({'scenario': scenario, 'minimum_actions': len(steps),
                     'nonterminal_states': len(steps), 'paired_edges_checked': checked})
    return rows


def summarize(rows, repeats):
    """Per scenario/variant; nearest-rank p95 of observed software durations."""
    require(type(repeats) is int and repeats > 0, 'invalid repeats')
    expected = {(scenario, variant, block, step)
                for scenario, steps in SCENARIOS.items()
                for variant in ('S', 'A') for block in range(repeats)
                for step in range(len(steps))}
    seen = set()
    for row in rows:
        key = (row['scenario'], row['variant'], row['block'], row['step'])
        require(type(row['block']) is int and type(row['step']) is int and
                key in expected and key not in seen, 'invalid or duplicate latency key')
        seen.add(key)
        times = [row[k] for k in ('invoke_ns', 'callback_ns', 'committed_ns', 'configured_ns', 'idle_ns')]
        require(all(type(v) is int and v >= 0 for v in times) and times == sorted(times),
                'invalid latency timestamps')
        require(type(row['duration_ns']) is int and row['duration_ns'] == times[-1] - times[1],
                'inconsistent latency duration')
    require(seen == expected, 'incomplete latency keys')
    result = []
    for scenario, steps in SCENARIOS.items():
        cells = {}
        for variant in ('S', 'A'):
            vals = sorted(r['duration_ns'] / 1e6 for r in rows
                          if r['scenario'] == scenario and r['variant'] == variant)
            require(len(vals) == repeats * len(steps) and all(v >= 0 for v in vals),
                    'incomplete or invalid latency cell')
            cells[variant] = {'n': len(vals), 'median_ms': statistics.median(vals),
                              'p95_ms': vals[math.ceil(.95 * len(vals)) - 1], 'max_ms': max(vals)}
            for label, first, last in (('invoke_to_callback', 'invoke_ns', 'callback_ns'),
                                       ('callback_to_commit_return', 'callback_ns', 'committed_ns'),
                                       ('commit_return_to_configured', 'committed_ns', 'configured_ns'),
                                       ('configured_to_idle', 'configured_ns', 'idle_ns')):
                parts = sorted((r[last] - r[first]) / 1e6 for r in rows
                               if r['scenario'] == scenario and r['variant'] == variant)
                cells[variant][label] = {'median_ms': statistics.median(parts),
                                         'p95_ms': parts[math.ceil(.95 * len(parts)) - 1],
                                         'max_ms': max(parts)}
        difference = abs(cells['A']['median_ms'] - cells['S']['median_ms'])
        within = max(c['p95_ms'] for c in cells.values()) <= 50 and difference <= 10
        result.append({'scenario': scenario, **cells, 'abs_median_difference_ms': difference,
                       'candidate_software_gate': ('PASS' if within else 'FAIL') if repeats >= 30 else 'NOT_EVALUATED'})
    return result


def benchmark(repeats, workdir, warmup=5):
    """Button.invoke to Tk idle flush, including SQLite commit. Not input-to-photon."""
    from interface import Panel, Trial, tk
    from acquisition import Journal
    import sqlite3

    require(repeats > 0 and warmup >= 0, 'invalid repeat count')
    if tk is None:
        raise RuntimeError('Tkinter unavailable')
    root = tk.Tk()
    root.withdraw()
    rows = []
    try:
        with tempfile.TemporaryDirectory(dir=workdir) as directory:
            journal = Journal(Path(directory) / 'qualification.sqlite')
            try:
                for block in range(warmup + repeats):
                    for scenario, steps in SCENARIOS.items():
                        for variant in ('S', 'A') if block % 2 == 0 else ('A', 'S'):
                            window = tk.Toplevel(root)
                            try:
                                panel = Panel(window, Trial(scenario, variant, 60000),
                                              lambda _: None, journal=journal, measure=True)
                                window.update()
                                for step, action in enumerate(steps):
                                    start = time.perf_counter_ns()
                                    panel.buttons[action].invoke()
                                    window.update_idletasks()
                                    idle = time.perf_counter_ns()
                                    require(not panel.failed and len(panel.trial.events) == step + 1,
                                            'action did not commit')
                                    require(panel.last_action_timing is not None, 'missing callback timing')
                                    callback, committed, configured = panel.last_action_timing
                                    if block >= warmup:
                                        rows.append({'block': block - warmup, 'scenario': scenario,
                                                     'variant': variant, 'step': step, 'invoke_ns': start,
                                                     'callback_ns': callback, 'committed_ns': committed,
                                                     'configured_ns': configured, 'idle_ns': idle,
                                                     'duration_ns': idle - callback})
                                require(panel.trial.phase == 'rating' and panel.trial.result['success'],
                                        'trial did not succeed')
                                panel.record(None)
                                require(panel.trial.phase == 'done' and not panel.failed, 'rating did not commit')
                            finally:
                                window.destroy()
                records = journal.records()
                require(len(records) == (warmup + repeats) * len(SCENARIOS) * 2 and
                        all(r['phase'] == 'done' and r['trial']['success'] for _, r in records),
                        'journal incomplete')
                environment = {'python': platform.python_version(), 'system': platform.system(),
                               'machine': platform.machine(), 'tk': root.tk.call('info', 'patchlevel'),
                               'sqlite': sqlite3.sqlite_version,
                               'screen_px': [root.winfo_screenwidth(), root.winfo_screenheight()],
                               'clock_resolution_s': time.get_clock_info('perf_counter').resolution}
            finally:
                journal.close()
    finally:
        root.destroy()
    return {'metric': 'callback_to_idle_flush_including_commit', 'repeats_per_cell': repeats,
            'warmup_per_cell': warmup, 'environment': environment, 'rows': rows,
            'summary': summarize(rows, repeats)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--benchmark', action='store_true')
    parser.add_argument('--repeats', type=int, default=30)
    parser.add_argument('--warmup', type=int, default=5)
    parser.add_argument('--workdir', type=Path, help='existing private local directory on target storage')
    parser.add_argument('--output', type=Path, required=True, help='new report path outside repository')
    args = parser.parse_args()
    if args.benchmark and args.workdir is None:
        parser.error('--benchmark requires --workdir')
    files = ('simulator.py', 'interface.py', 'acquisition.py', 'qualification.py') if args.benchmark else ('simulator.py', 'qualification.py')
    directory = Path(__file__).resolve().parent
    report = {'schema_version': 2, 'data_kind': 'synthetic_technical',
              'physical_qualification': 'NOT_VERIFIED', 'station_acceptance': 'NOT_VERIFIED',
              'candidate_thresholds': {'p95_ms': 50, 'abs_median_difference_ms': 10, 'approved': False},
              'scenario_audit': audit_scenarios(),
              'source_sha256': {name: hashlib.sha256((directory / name).read_bytes()).hexdigest() for name in files}}
    if args.benchmark:
        report['software_latency'] = benchmark(args.repeats, args.workdir, args.warmup)
    with args.output.open('x', encoding='utf-8') as stream:
        json.dump(report, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write('\n')
    print(f'SHA-256: {hashlib.sha256(args.output.read_bytes()).hexdigest()}')


if __name__ == '__main__':
    main()
