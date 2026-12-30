"""Nominal ADHD prototype pilot: exact OU and observed-data comparators."""
import numpy as np
from scipy.special import expit, logit

T, DT, SIGMA, RTSD, GAMMA = 8., .5, .05, .3, .3
TIMES = np.arange(0, 2*T+DT/2, DT)
AMPLITUDES = (.4, .8)
B = logit([.85, .90])
M = np.log([.6, .7])


def transition(k, dt, sigma):
    return np.exp(-k*dt), sigma**2*(-np.expm1(-2*k*dt)/(2*k) if k else dt)


def calibration(rng):
    random = rng(1101, 1, 0, 0, 1)
    y = random.random((2, 100)) < expit(B[:, None])
    rt = M[:, None] + RTSD*random.normal(size=y.shape)
    return logit((y.sum(axis=1)+.5)/101), np.array([rt[i, y[i]].mean()
                                                        for i in range(2)])


def episode(label, root, i, rng, sigma=SIGMA, mcar=0., mnar=False,
            off_family=False, rt_shift=0., lapses=0.):
    a = AMPLITUDES[label]
    k = np.log(a/.2)/T
    decay, var = transition(k, DT, sigma)
    p = rng(root, 1, label, i, 0)
    o = rng(root, 1, label, i, 1)
    missing = rng(root, 1, label, i, 2)
    x = np.empty(len(TIMES))
    x[0] = a
    for j in range(1, len(x)):
        x[j] = decay*x[j-1]+np.sqrt(var)*p.normal()
    if off_family:
        x += .15*(np.exp(-.05*TIMES)-np.exp(-k*TIMES))
    y = o.random(len(x)) < ((1-lapses)*expit(B[0]-x)+.5*lapses)
    rt = M[0]+GAMMA*x+rt_shift+RTSD*o.normal(size=len(x))
    rt[~y] = np.nan
    keep = missing.random(len(x)) >= (expit(-2+2*x) if mnar else mcar)
    return y, rt, keep


def category(obs, b):
    y, _, keep = obs
    # Half-open 2s bins, with final sample at 16s in its own bin.
    nbin = int(TIMES[-1]//2)+1
    below = []
    for j in range(nbin):
        mask = keep & (TIMES >= 2*j) & (TIMES < 2*(j+1))
        n = mask.sum()
        below.append(None if n < 2 else b-logit((y[mask].sum()+.5)/(n+1)) < .2)
    for j in range(nbin-1):
        if below[j] is not None and below[j+1] is not None and below[j] and below[j+1]:
            return j
    return nbin+int(not any(below[j] is not None and below[j+1] is not None
                            for j in range(nbin-1)))


def model(label, nodes):
    a = AMPLITUDES[label]
    decay, var = transition(np.log(a/.2)/T, DT, SIGMA)
    grid = np.linspace(-1.5, 1.5, nodes)
    # Trapezoidal quadrature of the continuous transition density,
    # rather than treating integrated bins as point masses at their centres.
    weights = np.ones(nodes)
    weights[[0, -1]] = .5
    def probabilities(x):
        log_density = -.5*(grid[None, :]-decay*np.asarray(x)[:, None])**2/var
        raw = np.exp(log_density-log_density.max(axis=1, keepdims=True))*weights
        return raw/raw.sum(axis=1, keepdims=True)
    return a, grid, probabilities([a])[0], probabilities(grid)


def likelihood(obs, b, m, model, mnar=False):
    y, rt, keep = obs
    a, grid, first, matrix = model
    def emission(j, x):
        missing = expit(-2+2*x) if mnar else np.zeros_like(x)
        if not keep[j]:
            return missing if mnar else np.ones_like(x)
        p = expit(b-x)
        if not y[j]:
            return (1-missing)*(1-p)
        return (1-missing)*p*np.exp(-.5*((rt[j]-m-GAMMA*x)/RTSD)**2)/(np.sqrt(2*np.pi)*RTSD)
    ll = np.log(emission(0, np.array(a)))
    weights = first.copy()
    for j in range(1, len(y)):
        weights *= emission(j, grid)
        norm = weights.sum()
        if norm <= 0 or not np.isfinite(norm):
            raise FloatingPointError("invalid filtering likelihood")
        ll += np.log(norm)
        weights = (weights/norm) @ matrix
    return float(ll)


def pilot(n, rng, summarize, root=3303, offset=0):
    b, m = calibration(rng)
    cats = np.full((2, 11), .5)
    for label in range(2):
        for i in range(1000):
            cats[label, category(episode(label, 2202, i, rng), b[0])] += 1
    cats /= cats.sum(axis=1, keepdims=True)
    models = {k: [model(label, k) for label in range(2)] for k in (41, 81, 161)}
    cells, full, threshold, max_error, same = [], [], [], 0., 0
    # n total independent episodes with exactly balanced classes.
    if n % 2:
        raise ValueError("balanced pilot requires even n")
    for i in range(n):
        label = i % 2
        obs = episode(label, root, i+offset, rng)
        scores = {k: np.array([likelihood(obs, b[0], m[0], mod) for mod in mods])
                  for k, mods in models.items()}
        max_error = max(max_error, float(np.max(np.abs(scores[81]-scores[161]))/len(TIMES)))
        same += int(np.argmax(scores[81]) == np.argmax(scores[161]))
        f = int(scores[161][label] > scores[161][1-label])
        p = cats[:, category(obs, b[0])]
        h = int(p[label] > p[1-label])
        full.append(f); threshold.append(h); cells.append(f-h)
    return dict(configuration=dict(T=T, dt=DT, sigma=SIGMA, rt_sd=RTSD, mcar=0,
                                  calibration_per_rule=100, development_per_class=1000,
                                  evaluation_root=root, replica_offset=offset),
                contrast=summarize(cells), full_correct=sum(full), threshold_correct=sum(threshold),
                quadrature=dict(max_delta_81_161_per_observation=max_error,
                                agreement_81_161=same/n,
                                gate_pass=bool(max_error < .001 and same/n >= .99)),
                failures=0, limitations=["Nominal cell only; free parameter recovery, MNAR likelihood, "
                                         "off-family rejection and sensitivity not qualified.",
                                         "41-node scores computed but convergence gate compares 81 to 161."])


def missing_sensitivity(n,rng,summarize):
    b,m=calibration(rng)
    models=[model(label,161) for label in range(2)]
    rows=[]
    for cell,(mcar,mnar) in enumerate(((.1,False),(.3,False),(0.,True))):
        offset=30000+cell*2000
        cats=np.full((2,11),.5)
        for label in range(2):
            for i in range(1000):
                obs=episode(label,2202,offset+i,rng,mcar=mcar,mnar=mnar)
                cats[label,category(obs,b[0])]+=1
        cats/=cats.sum(axis=1,keepdims=True)
        correct,ignored,threshold=[],[],[]
        for i in range(n):
            label=i%2
            obs=episode(label,3303,offset+i,rng,mcar=mcar,mnar=mnar)
            scores=[likelihood(obs,b[0],m[0],mod,mnar=mnar) for mod in models]
            naive=[likelihood(obs,b[0],m[0],mod) for mod in models]
            p=cats[:,category(obs,b[0])]
            correct.append(int(scores[label]>scores[1-label]))
            ignored.append(int(naive[label]>naive[1-label]))
            threshold.append(int(p[label]>p[1-label]))
        a=np.array(correct); q=np.array(ignored); h=np.array(threshold)
        rows.append(dict(offset=offset,mcar=mcar,mnar=mnar,full_correct=int(a.sum()),
                         ignored_correct=int(q.sum()),threshold_correct=int(h.sum()),
                         full_vs_threshold=summarize(a-h),full_vs_ignored=summarize(a-q)))
    off=[]
    for j,kwargs in enumerate((dict(off_family=True),dict(rt_shift=.3),dict(lapses=.1))):
        offset=50000+j*1000
        scores=[]
        for i in range(n):
            obs=episode(i%2,3303,offset+i,rng,**kwargs)
            ll=[likelihood(obs,b[0],m[0],mod) for mod in models]
            scores.append(float(np.logaddexp(*ll)-np.log(2))/len(TIMES))
        off.append(dict(offset=offset,scenario=kwargs,mean_mixture_logscore_per_observation=float(np.mean(scores))))
    return dict(missing=rows,off_family=off,
                limitations=["Off-family log score only, no forced correct class or calibrated rejection threshold.",
                             "Free A/k estimation, alternative time/noise grids and null nonidentification remain."])
