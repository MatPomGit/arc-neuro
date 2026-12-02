"""Independent synthetic checks of v0.2.1, run with its directory on PYTHONPATH."""
from itertools import product
import numpy as np
from eeg_recovery import recovery, window_quality, FrozenDistance, fit_clock, validate_clock

# Oracle based on full candidate intervals, not a running counter.
count=0
for states in product((0,1,2), repeat=6): # 0 stable, 1 unstable, 2 missing
    ends=np.arange(2,8)
    observed=np.array(states)!=2
    for k in range(1,7):
        qualifying=[i for i in range(7-k) if all(s==0 for s in states[i:i+k])]
        if qualifying:
            i=qualifying[0]; j=i+k-1
            expected=('invalid_earlier_gap',None,None,None,None) if 2 in states[:i] else ('observed',i+2,j+2,None,None)
        elif 2 in states: expected=('invalid_incomplete',None,None,None,None)
        else: expected=('right_censored',None,None,7,8-k)
        r=recovery(ends[observed],np.array(states,dtype=float)[observed]*2, monitoring_ms=0,duration_ms=2,stride_ms=1,horizon_ms=7,threshold=1,consecutive=k)
        assert (r.status,r.onset_ms,r.confirmation_ms,r.censor_ms,r.onset_censor_ms)==expected,(states,k,r,expected)
        count+=1
print(f'Recovery exhaustive oracle: {count}/{count} PASS')

# Repeat fraction sweep at fixed amplitude and full coverage.
for i in range(101):
    x=np.r_[np.zeros(i),np.ones(100-i)][:,None]
    actual=bool(window_quality(np.arange(100),x,0,100)[0])
    assert actual==(5<=i<=95),(i,actual)
print('R10 repeat proportion sweep: 101/101 PASS')

rng=np.random.default_rng(20261202)
for i in range(200):
    ref=rng.normal(size=(11,4)); mask=np.array([True,False,True,False]); x=rng.normal(size=(6,4))
    med=np.median(ref[:,mask],axis=0); mad=np.median(np.abs(ref[:,mask]-med),axis=0)
    expected=np.median(np.abs(x[:,mask]-med)/(1.4826*mad+.1),axis=1)
    model=FrozenDistance(ref,epsilon=.1,min_features=2,feature_mask=mask)
    ref[:]=np.nan; mask[:]=False
    q=np.ones_like(x,dtype=bool); q[:,1::2]=False
    np.testing.assert_allclose(model.series(x,q),expected)
print('R11 frozen reference and mask: 200/200 PASS')

for i in range(200):
    e=np.arange(10,dtype=float)*3 + rng.uniform(0,10000); a0=rng.uniform(-1,1); s0=1+rng.uniform(-300,300)*1e-6
    a=s0*e+a0+rng.uniform(-.001,.001,len(e)); s,o=fit_clock(a,e)
    hold=e[:-1]+1.5; truth=s0*hold+a0
    assert validate_clock(s,o,truth,hold)<.01
    try: validate_clock(s,o,truth+.08,hold)
    except ValueError: pass
    else: raise AssertionError('80 ms shift accepted')
print('R13 independent synthetic markers: 200/200 PASS (400 evaluations)')
