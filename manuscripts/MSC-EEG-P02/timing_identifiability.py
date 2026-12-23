"""Exact bounded-delay identifiability diagnostic; synthetic reference times only."""
from fractions import Fraction as F
from itertools import combinations, product
import csv, sys
from pathlib import Path

def feasible_rate(times, observed, delay):
    if len(times) != len(observed) or len(times)<2 or delay<0:
        raise ValueError("invalid input")
    if any(v<=u for u,v in zip(times,times[1:])):
        raise ValueError("strict reference time order required")
    intervals=[((observed[j]-observed[i]-delay)/(times[j]-times[i]),
                (observed[j]-observed[i]+delay)/(times[j]-times[i]))
               for i,j in combinations(range(len(times)),2)]
    lower=max(i[0] for i in intervals)
    upper=min(i[1] for i in intervals)
    return (lower,upper) if lower<=upper else None

def feasible_offset(times, observed, rate, delay):
    offsets=[y-rate*t for t,y in zip(times,observed)]
    return max(offsets)-delay,min(offsets)

def ppm(rate): return (rate-1)*1000000

def scenarios():
    # Times in seconds, every one second; rates and delays exact rational numbers.
    t=list(map(F,range(61)))
    for drift, delay_ms, profile in product((-100,0,100),(1,5,20),
                                          ("constant","rising","falling","alternating","burst")):
        d=F(delay_ms,1000); b=1+F(drift,1000000); a=F(1,10)
        patterns={"constant":[d/2]*61,"rising":[d*x/60 for x in t],
                  "falling":[d*(60-x)/60 for x in t],
                  "alternating":[d*(x%2) for x in range(61)],
                  "burst":[d if 25<=x<=35 else F(0) for x in range(61)]}
        obs=[a+b*x+e for x,e in zip(t,patterns[profile])]
        low,high=feasible_rate(t,obs,d)
        assert low<=b<=high
        for edge in (low,b,high):
            x,y=feasible_offset(t,obs,edge,d)
            assert x<=y
        apparent=(obs[-1]-obs[0])/60
        yield [drift,delay_ms,profile,float(ppm(apparent)),float(ppm(low)),float(ppm(high)),
               float((high-low)*1000000),float(ppm(apparent-b+1))]

def write(path):
    rows=list(scenarios())
    with Path(path).open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(["true_drift_ppm","bound_ms","profile","endpoint_ppm","lower_ppm","upper_ppm","width_ppm","endpoint_error_ppm"])
        writer.writerows(rows)

def test():
    t=[F(0),F(60)]
    assert feasible_rate(t,[F(0),F(60)],F(0))==(F(1),F(1))
    assert feasible_rate(t,[F(0),F(60)],F(1,50))==(1-F(1,3000),1+F(1,3000))
    assert feasible_rate([F(0),F(1),F(2)],[F(0),F(1),F(3)],F(0)) is None
    assert feasible_offset(t,t,F(1),F(1,50)) == (-F(1,50),F(0))
    try: feasible_rate([F(0),F(0)],[F(0),F(1)],F(1))
    except ValueError: pass
    else: raise AssertionError("duplicate reference accepted")
    rows=list(scenarios())
    assert len(rows)==45
    assert all(r[4]<=r[0]<=r[5] and r[6]>=0 for r in rows)
    assert all(abs(r[6]-(r[5]-r[4]))<1e-8 for r in rows)
    assert all(r[6]==0 for r in rows if r[2] in ('alternating','burst'))
    print("9 assertions + 45 scenario/rate and 135 offset checks PASS")

if __name__=="__main__":
    test()
    write(sys.argv[1])

