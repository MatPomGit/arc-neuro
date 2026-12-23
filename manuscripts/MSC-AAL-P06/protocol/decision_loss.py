"""Exact illustrative decision-loss sensitivity; no participant or clinical data."""
import csv
import sys
from fractions import Fraction as Q
from itertools import product

DH = Q(1, 10)
DFS = (Q(-1, 20), Q(0), Q(1, 10), Q(1, 4))
PIS = (Q(1, 20), Q(1, 5), Q(1, 2), Q(4, 5))
RATIOS = (1, 3, 10)

def benefit(pi, r, dh, df):
    return pi * r * dh - (1 - pi) * df

def rows():
    for df, pi, r in product(DFS, PIS, RATIOS):
        b = benefit(pi, r, DH, df)
        yield [str(df), str(pi), r, str(DH), str(b),
               "improve" if b > 0 else "worse" if b < 0 else "tie"]

if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["delta_f", "pi", "r", "delta_h", "benefit", "direction"])
    writer.writerows(rows())
