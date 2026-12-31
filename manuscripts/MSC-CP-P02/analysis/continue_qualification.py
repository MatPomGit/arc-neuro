"""Bounded, resumable continuation of the paired WFPT candidate benchmark."""
import argparse
import hashlib
import json
from multiprocessing import Pool, TimeoutError
import os
from pathlib import Path
import platform
import tempfile
import time

import numpy as np
import scipy
from performance_qualification import ROOT, fit_pair, summarize

BASE_SHA = 'd9a96baacc5dcbe81dc608228fea088037f69693'
PRIOR_PATH = Path(__file__).resolve().parents[1] / 'results/performance-qualification-e126.json'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def planned_keys():
    return [(i, j, k, s) for i in range(1, 5) for s in range(1, 10)
            for j in range(2) for k in range(5)]


def manifest():
    prior = json.loads(PRIOR_PATH.read_text())
    source = Path(__file__).parent / 'performance_qualification.py'
    reference = source.with_name('simulate.py')
    runners = {name: sha(ROOT/'scripts'/name)
               for name in ('cp_pilot.py', 'cp_recovery.py', 'cp_checkpoint.py')}
    if (prior['reference_source_sha256'] != sha(reference)
        or prior['qualification_source_sha256'] != sha(source)
        or prior['runner_sources_sha256'] != runners
        or (prior['python'], prior['numpy'], prior['scipy']) !=
           (platform.python_version(), np.__version__, scipy.__version__)):
        raise ValueError('incompatible benchmark source or environment')
    keys = [tuple(row['key']) for row in prior['rows']]
    expected = {(i,j,k,0) for i in range(5) for j in range(2) for k in range(5)}
    expected.update((0,j,k,s) for s in range(1,10) for j in range(2) for k in range(5))
    if len(keys) != 140 or set(keys) != expected:
        raise ValueError('prior missing or duplicate key')
    if (prior['root_seed'], prior['cell_offset'], prior['replica'], prior['trials_per_replica'],
            prior['optimizer_series_terms'], prior['verification_series_terms']) != (
                3303, 200, 0, 512, 8, [32,64]):
        raise ValueError('incompatible benchmark configuration')
    meta = dict(schema=1, base_sha=BASE_SHA, prior_sha256=sha(PRIOR_PATH),
        reference_source_sha256=sha(reference), qualification_source_sha256=sha(source),
        continuation_source_sha256=sha(Path(__file__)), runner_sources_sha256=runners,
        python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
        root_seed=3303, cell_offset=200, replica=0, trials_per_replica=512, starts=10,
        planned_additional_pairs=360, stage='candidate qualification; production NOT_CHANGED')
    return prior['rows'], meta


def validate_rows(rows):
    keys = [tuple(row['key']) for row in rows]
    if len(keys) != len(set(keys)) or not set(keys) <= set(planned_keys()):
        raise ValueError('unexpected or duplicate continuation key')


def save(path, document):
    # A worker never writes the durable checkpoint. Parent replaces it after each
    # completed comparison, so an interrupted run can be resumed exactly.
    with tempfile.NamedTemporaryFile(dir=path.parent, mode='w', encoding='utf-8',
                                     delete=False) as handle:
        temp = Path(handle.name)
        try:
            json.dump(document, handle, indent=2, allow_nan=False)
            handle.write('\n'); handle.flush(); os.fsync(handle.fileno())
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)


def aggregate(prior, new):
    validate_rows(new)
    rows = prior + new
    counts = [sum(row['key'][0] == i for row in rows) for i in range(5)]
    return dict(complete_pairs=len(rows), additional_pairs=len(new),
                by_truth=counts, remaining_pairs=500-len(rows),
                complete_truth_families=[i for i,n in enumerate(counts) if n==100],
                summary=summarize(rows))


def run(path, budget, workers):
    if not 1<=workers<=3 or not 1<=budget<=360:
        raise ValueError('workers 1..3 and budget 1..360 s required')
    started = time.monotonic()
    prior, meta = manifest()
    if path.exists():
        doc = json.loads(path.read_text())
        if doc['manifest'] != meta:
            raise ValueError('conflicting continuation manifest')
        rows = doc['rows']
    else:
        doc = dict(manifest=meta, rows=[], segments=[])
        rows = doc['rows']
    validate_rows(rows)
    before = len(rows)
    done = {tuple(row['key']) for row in rows}
    keys = [key for key in planned_keys() if key not in done]
    if not keys:
        return doc
    # Use ordered truth-family workload, and unordered completions within workers.
    # Hard cap terminates only uncommitted in-flight comparisons.
    segment = dict(workers=workers,budget_s=budget,additional_before=before,
                   status='IN_PROGRESS',elapsed_wall_s=0,additional_after=before)
    doc['segments'].append(segment)
    doc['aggregate'] = aggregate(prior,rows)
    save(path,doc)
    with Pool(workers) as pool:
        results = pool.imap_unordered(fit_pair,keys,chunksize=1)
        for _ in keys:
            remaining = budget-(time.monotonic()-started)
            if remaining <= 0:
                break
            try:
                row = results.next(timeout=remaining)
            except TimeoutError:
                break
            rows.append(row)
            rows.sort(key=lambda r:r['key'])
            segment['elapsed_wall_s'] = time.monotonic()-started
            segment['additional_after'] = len(rows)
            doc['aggregate'] = aggregate(prior,rows)
            save(path,doc)
        pool.terminate()
    segment['status'] = 'COMPLETE' if len(rows)==len(planned_keys()) else 'BUDGET_STOP'
    segment['elapsed_wall_s'] = time.monotonic()-started
    save(path,doc)
    return doc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--budget-seconds', type=int, default=360)
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        if os.environ.get(name) != '1':
            parser.error(f'set {name}=1 before starting')
    doc = run(args.output,args.budget_seconds,args.workers)
    print(json.dumps({k:v for k,v in doc['aggregate'].items() if k!='summary'}))


if __name__ == '__main__':
    main()
