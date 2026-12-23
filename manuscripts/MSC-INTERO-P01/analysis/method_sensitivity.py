"""Exact illustrative score-level sensitivity; no participant data or fitted values."""
from fractions import Fraction as F
from itertools import product
import csv
from pathlib import Path

def coefficient(beta, a, c, d):
    """Residual method variance after one noisy proxy is 1/(1+d*d)."""
    return (beta*(1+d*d)+a*c)/(1+d*d+a*a)

def direct(beta,a,c,d):
    xx=1+a*a; zz=1+d*d; xz=a*d; yz=c*d; xy=beta+a*c
    return (xy*zz-xz*yz)/(xx*zz-xz*xz)

def run():
    rows=[]
    for b,a,c,d in product([F(-1,5),F(0),F(1,5)],[F(0),F(1,2),F(1)], [F(-1,2),F(0),F(1,2)], [F(0),F(1),F(2)]):
        observed=coefficient(b,a,c,d)
        assert observed==direct(b,a,c,d)
        rows.append((b,a,c,d,observed,observed-b))
    return rows

if __name__=='__main__':
    rows=run()
    with Path(__file__).with_name('method_sensitivity.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['beta','a','c','d','observed_beta','difference'])
        writer.writerows(rows)
    print(len(rows), 'exact covariance checks PASS')
    assert coefficient(F(0),F(1,2),F(1,2),F(0))==F(1,5)
    assert coefficient(F(0),F(1,2),F(1,2),F(1))==F(1,9)
    assert coefficient(F(0),F(1,2),F(1,2),F(2))==F(1,21)
    assert coefficient(F(1,5),F(1),F(-1,2),F(0))==F(-3,20)
