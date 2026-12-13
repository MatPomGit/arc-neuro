"""Recount historical point-sensitivity classifications without re-estimating RD/CI."""
import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor

from h1_mnar import sensitivity
from h1_rd_extended import sample, PROFILES, EFFECTS
from h1_glmm_sim import replication_indices

STATUSES = ('empty_observed_cell', 'nonpositive_at_zero', 'crossing', 'no_crossing_in_range')


def classify(args):
    y, a, _ = sample(args)
    s = sensitivity(y, a)
    return s['bounds'][0] > 0, s['status']


def run(outer=1000, workers=1, start=0):
    indices = replication_indices(outer, start)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for n in (40,80,160,320):
            for profile in range(len(PROFILES)):
                for effect, truth in enumerate(EFFECTS):
                    rows = list(pool.map(classify, ((n,profile,effect,i) for i in indices), chunksize=64))
                    yield (n,profile,truth,outer,sum(r[0] for r in rows),
                           *(sum(r[1]==s for r in rows) for s in STATUSES))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outer', type=int, default=1000)
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--start', type=int, default=0)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(('n','profile','truth','attempted','robust_positive',*STATUSES))
    writer.writerows(run(args.outer,args.workers,args.start))
