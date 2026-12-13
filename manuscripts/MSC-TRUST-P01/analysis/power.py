"""T03 synthetic planning; independent-working logistic GEE via IRLS + cluster sandwich."""
import argparse
import itertools
import json
import platform
import unittest
import numpy as np
import scipy
from scipy.special import expit, logit
from scipy.stats import chi2

SEED = 20261213
REPS = 120
NS = (72, 144, 288, 576)
# q (central baseline accuracy), missingness, alternative
CASES = ((.70, 'mar', True), (.90, 'mar', True), (.97, 'mar', True),
         (.90, 'mar', False), (.90, 'mnar', True))
PROFILES = list(itertools.product(itertools.permutations(range(3)), range(3), range(2)))
ITEM = np.arange(36)
ITEM_EFFECT = np.linspace(-.35, .35, 36)
PERIOD_EFFECT = np.array([0., .12, -.12])
# column: 6 cell intercepts, 35 item contrasts, 2 period contrasts
Q = 43
# S = p1-p0; Delta = S_XR-S_2D, S_H-S_2D
# explicitly set signs to avoid dependence on ordering convention
L = np.array([[1., -1., -1., 1., 0., 0.], [1., -1., 0., 0., -1., 1.]])


def design(m, c, item, period):
    n = len(item)
    x = np.zeros((n, Q))
    rows = np.arange(n)
    x[rows, 2*m+c] = 1
    ix = item > 0
    x[rows[ix], 5+item[ix]] = 1
    ix = period > 0
    x[rows[ix], 40+period[ix]] = 1
    return x


def profile_arrays():
    out = []
    for order, rot, flip in PROFILES:
        m = (ITEM//12-rot)%3
        period = np.argsort(order)[m]
        c = (ITEM%12+flip)%2
        out.append(np.stack((m,c,period)))
    return np.array(out)


PA = profile_arrays()
REF = [design(np.full(108,m), np.full(108,c), np.repeat(ITEM,3), np.tile(np.arange(3),36))
       for m,c in itertools.product(range(3), range(2))]


def standardize(beta, weights):
    p, g = [], []
    for k,x in enumerate(REF):
        w = np.repeat(weights[k%2],3)/3
        mu = expit(x@beta)
        p.append(w@mu)
        g.append((w*mu*(1-mu))@x)
    return L@p, L@np.array(g)


def coefficients(alt):
    b = np.zeros(Q)
    b[:6] = np.tile(logit([.25,.65]),3)
    if alt:
        b[3] += .65  # XR, correct advice
        b[4] += .65  # H, incorrect advice
    b[6:41] = ITEM_EFFECT[1:]-ITEM_EFFECT[0]
    b[:6] += ITEM_EFFECT[0]
    b[41:] = PERIOD_EFFECT[1:]
    return b


def generate(n,q,missing,alt,rng):
    ids = np.repeat(np.arange(n),36)
    items = np.tile(ITEM,n)
    profiles = np.concatenate([rng.permutation(36) for _ in range((n+35)//36)])[:n]
    m,c,t = PA[profiles].transpose(1,0,2).reshape(3,-1)
    # baseline ability and item difficulty, before treatment; baseline missing 2%
    ability = rng.normal(0,.8,n)
    b = rng.random(n*36) < expit(logit(q)+ability[ids]+np.tile(ITEM_EFFECT,n))
    observed_i = rng.random(n*36) >= .02
    weights = np.array([np.bincount(items[observed_i & (b==1-k)],minlength=36) for k in (0,1)],float)
    if np.any(weights.sum(axis=1)==0):
        return None
    weights /= weights.sum(axis=1,keepdims=True)
    d = observed_i & (b!=c)
    x = design(m,c,items,t)
    mu = expit(x@coefficients(alt))
    # independent subject propensity, symmetric additive shift preserves marginal logistic mean
    latent = rng.choice([-1.,1.],n)
    y = rng.random(n*36) < (mu+.9*mu*(1-mu)*latent[ids])
    miss = .05+.05*(m==1)+.10*(m==2)+.03*(c==1)
    if missing=='mnar':
        miss = miss + .25*((m==2)&(c==1)&y)
    observed = d & (rng.random(n*36)>=miss)
    return x[observed], y[observed].astype(float), ids[observed], m[observed]*2+c[observed], items[observed], weights, np.bincount(2*m[d]+c[d],minlength=6), b[observed_i].mean()


def fit(x,y,ids,n,weights):
    beta = np.zeros(Q)
    for _ in range(35):
        mu = expit(x@beta)
        w = mu*(1-mu)
        h = x.T@(w[:,None]*x)
        step = np.linalg.solve(h,x.T@(y-mu))
        beta += step
        if np.max(np.abs(beta))>20:
            raise ValueError('separation')
        if np.max(np.abs(step))<1e-8:
            break
    else:
        raise ValueError('nonconvergence')
    mu = expit(x@beta)
    h = x.T@((mu*(1-mu))[:,None]*x)
    delta,g = standardize(beta,weights)
    # cluster sandwich for two-dimensional contrast (no full covariance needed)
    a = (x@np.linalg.solve(h,g.T))*(y-mu)[:,None]
    u = np.column_stack([np.bincount(ids,weights=a[:,k],minlength=n) for k in range(2)])
    v = u.T@u
    if np.min(np.linalg.eigvalsh(v))<=1e-12:
        raise ValueError('singular covariance')
    return delta,v,float(delta@np.linalg.solve(v,delta))


def one(n,q,missing,alt,rng):
    data = generate(n,q,missing,alt,rng)
    if data is None:
        return {'reason':'empty baseline'}
    x,y,ids,cells,items,w,assigned,accuracy = data
    obs = np.bincount(cells,minlength=6)
    clusters = np.array([len(np.unique(ids[cells==k])) for k in range(6)])
    yes = np.bincount(cells,weights=y,minlength=6)
    support = np.bincount(cells*36+items,minlength=216)
    out = dict(min_assigned=int(assigned.min()),min_observed=int(obs.min()),min_clusters=int(clusters.min()),
               empty_item_cells=int((support==0).sum()),accuracy=float(accuracy))
    # provisional conservative screening, not sufficient for valid inference
    if len(np.unique(ids))<72 or obs.min()<30 or clusters.min()<20 or min(yes.min(),(obs-yes).min())<5 or len(np.unique(items))<36:
        return dict(out,reason='coverage')
    try:
        delta,v,stat = fit(x,y,ids,n,w)
    except (ValueError,np.linalg.LinAlgError,FloatingPointError):
        return dict(out,reason='fit')
    truth,_ = standardize(coefficients(alt),w)
    return dict(out,reason='ok',reject=bool(stat>chi2.ppf(.95,2)),delta=delta.tolist(),truth=truth.tolist(),
                covered=bool((delta-truth)@np.linalg.solve(v,delta-truth)<=chi2.ppf(.95,2)))


def run(n,q,missing,alt,reps=REPS):
    # independent reproducible streams, no adaptive stopping
    ss = np.random.SeedSequence([SEED,n,int(q*100),int(missing=='mnar'),int(alt)])
    a = [one(n,q,missing,alt,np.random.default_rng(s)) for s in ss.spawn(reps)]
    ok = [x for x in a if x['reason']=='ok']
    k = sum(x['reject'] for x in ok)
    def median(key):
        vals = [x[key] for x in a if key in x]
        return float(np.median(vals)) if vals else None
    return dict(n=n,q=q,missing=missing,alt=alt,reps=reps,ok=len(ok),coverage_fail=sum(x['reason'] in ('coverage','empty baseline') for x in a),
                fit_fail=sum(x['reason']=='fit' for x in a),reject=k,rate=k/reps,conditional_rate=k/len(ok) if ok else None,
                mcse=float(np.sqrt((k/reps)*(1-k/reps)/reps)),median_accuracy=median('accuracy'),
                median_min_assigned=median('min_assigned'),median_min_observed=median('min_observed'),
                median_min_clusters=median('min_clusters'),median_empty_item_cells=median('empty_item_cells'),
                joint_coverage=sum(x['covered'] for x in ok)/len(ok) if ok else None,
                mean_truth=np.mean([x['truth'] for x in ok],axis=0).tolist() if ok else None,
                mean_bias=np.mean([np.array(x['delta'])-x['truth'] for x in ok],axis=0).tolist() if ok else None)


class Tests(unittest.TestCase):
    def test_design(self):
        self.assertEqual(PA.shape,(36,3,36))
        for p in PA:
            self.assertTrue(np.all(np.bincount(2*p[0]+p[1],minlength=6)==6))
        w=np.ones((2,36))/36
        self.assertTrue(np.allclose(standardize(coefficients(False),w)[0],0))
        d,g=standardize(coefficients(True),w)
        self.assertGreater(d[0],0); self.assertLess(d[1],0)
        b=coefficients(True); v=np.linspace(-1,1,Q); eps=1e-5
        np.testing.assert_allclose((standardize(b+eps*v,w)[0]-standardize(b-eps*v,w)[0])/(2*eps),g@v,atol=1e-8)
    def test_repeat(self):
        self.assertEqual(run(72,.90,'mar',True,2),run(72,.90,'mar',True,2))
    def test_fit(self):
        a=run(576,.70,'mar',True,3)
        self.assertEqual(a['ok'],3)
        self.assertEqual(a['ok']+a['coverage_fail']+a['fit_fail'],3)
        self.assertTrue(0<=a['rate']<=1)


if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--test',action='store_true'); ap.add_argument('--case',type=int); ap.add_argument('--n',type=int); args=ap.parse_args()
    if args.test:
        unittest.main(argv=['power.py'],verbosity=2)
    else:
        cases=range(len(CASES)) if args.case is None else [args.case]
        ns=NS if args.n is None else [args.n]
        print(json.dumps(dict(synthetic=True,seed=SEED,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,results=[run(n,*CASES[i]) for i in cases for n in ns]),indent=2,allow_nan=False))
