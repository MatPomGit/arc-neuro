"""Analytical sensitivity illustration, not participant data."""
import csv
from itertools import product
from math import erf, exp, pi, sqrt
from statistics import NormalDist
import sys

normal = NormalDist()

def marginal(a, d, v):
    scale = sqrt(1 + v)
    return normal.cdf((a + d/2)/scale), normal.cdf((d/2-a)/scale)

def integrated(x, v):
    # Midpoint quadrature over standard-normal random effect.
    n = 4000
    step = 16/n
    return sum(normal.cdf(x+sqrt(v)*z)*exp(-z*z/2)/sqrt(2*pi)*step
               for z in (-8+(i+.5)*step for i in range(n)))

def rows():
    for a, delta, v in product((0,.2,.4),(0,.2,.4),(0,.25,1,2)):
        d=1+delta
        h, acc = marginal(a,d,v)
        _, acc0=marginal(0,1,v)
        yield dict(a=a, delta_d=delta, v=v, hit=h, correct_acceptance=acc,
                   delta_marginal_d=delta/sqrt(1+v), delta_acceptance=acc-acc0)

def main():
    data=list(rows())
    writer=csv.DictWriter(sys.stdout,fieldnames=data[0].keys(),lineterminator="\n")
    writer.writeheader()
    for row in data:
        writer.writerow({k:f"{value:.8f}" for k,value in row.items()})

if __name__=="__main__":
    main()
