"""Synthetic ordinal identification audit; not an estimator or empirical validation."""
import numpy as np
from scipy.special import ndtr
from itertools import combinations

N = 12
ANCHORS = (0, 3, 6, 9)  # one candidate per domain, per form
GROUPS = [(stage, seq) for stage in range(2) for seq in range(2)]


def moments(anchors=True, link=True):
    """Return deterministic model-implied identifiable summaries and parameters.

    Residual variance = 1 (probit), positive slopes, ordered thresholds.
    Separate sequence likelihoods; no moments for never coobserved items.
    """
    params = {}
    def param(key, value):
        if key not in params:
            params[key] = value
        return key
    cells = []
    for stage, seq in GROUPS:
        visits = []
        for time in range(2):
            form = seq ^ time
            # Randomized sequences have the same baseline distribution within stage.
            loc = (stage, 0, 0) if link and time == 0 else (stage, seq, time)
            mu = None if loc == (0, 0, 0) else param(('mu', *loc), .15+.1*stage+.1*time)
            sd = None if loc == (0, 0, 0) else param(('logsd', *loc), .08+.05*time)
            items = []
            for i in range(N):
                k = (form, i) if anchors and i in ANCHORS else (stage, seq, time, i)
                items.append((param(('slope', *k), .65+.04*i),
                              param(('low', *k), -.7+.025*i),
                              param(('gap', *k), .3+.01*i)))
            visits.append((mu, sd, items))
        cells.append((visits, param(('rho', stage, seq), .45)))
    keys = list(params)
    idx = {key:i for i,key in enumerate(keys)}
    x = np.array(list(params.values()))
    def f(x):
        def get(k, default=0.):
            return default if k is None else x[idx[k]]
        out = []
        for visits, rho in cells:
            load = []
            for mu, sd, items in visits:
                m, s = get(mu), np.exp(get(sd))
                a = np.array([get(k[0]) for k in items])
                lo = np.array([get(k[1]) for k in items])
                hi = lo + np.exp([get(k[2]) for k in items])
                den = np.sqrt(1+(a*s)**2)
                out.extend(ndtr((lo-a*m)/den))
                out.extend(ndtr((hi-a*m)/den))
                w = a*s/den
                out.extend(w[i]*w[j] for i,j in combinations(range(N),2))
                load.append(w)
            out.extend((np.outer(*load)*get(rho)).ravel())
        return np.array(out)
    return f, x


def rank(anchors, link):
    f, x = moments(anchors, link)
    eps = 1e-5
    J = np.column_stack([(f(x+eps*d)-f(x-eps*d))/(2*eps) for d in np.eye(len(x))])
    sv = np.linalg.svd(J, compute_uv=False)
    k = int(np.sum(sv > sv[0]*1e-7))
    return len(x), k, len(x)-k


def synthetic(seed=31003, n=160):
    rng = np.random.default_rng(seed)
    result = []
    for stage, seq in GROUPS:
        z = rng.multivariate_normal([.15*stage, .15*stage+.2], [[1,.45],[.45,1]], size=n)
        y = np.full((n, 2, 2*N), -1, dtype=int)
        for time in range(2):
            form = seq ^ time
            a = .65+.04*np.arange(N)
            lo = -.7+.025*np.arange(N)
            hi = lo+np.exp(.3+.01*np.arange(N))
            v = z[:,time,None]*a+rng.normal(size=(n,N))
            y[:,time,form*N:(form+1)*N] = (v>lo).astype(int)+(v>hi).astype(int)
        result.append(y)
    return np.array(result)


def main():
    y = synthetic()
    assert np.array_equal(y, synthetic())
    assert y.shape == (4,160,2,24)
    assert np.sum(y == -1) == 15360
    for g, (_, seq) in enumerate(GROUPS):
        for time in range(2):
            form = seq ^ time
            observed = y[g,:,time,form*N:(form+1)*N]
            absent = y[g,:,time,(1-form)*N:(2-form)*N]
            assert np.all(absent == -1)
            assert all(set(observed[:,i]) == {0,1,2} for i in range(N))
    print('synthetic: 640 persons; 15360 observed; 15360 structural missing; all observed item cells have 3 categories')
    for label, a, l in [('unanchored_linked',False,True),('anchored_unlinked',True,False),('anchored_linked',True,True)]:
        p,r,d = rank(a,l)
        print(f'{label}: parameters={p}; rank={r}; nullity={d}')
        assert (d == 0) if a and l else (d > 0)
    print('PASS: structural masks, category support, deterministic replay, rank checks')


if __name__ == '__main__':
    main()
