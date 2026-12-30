"""Nominal ADHD prototype pilot: exact OU and observed-data comparators."""
import numpy as np
from scipy.special import expit, logit, ndtr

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
            off_family=False):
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
    y = o.random(len(x)) < expit(B[0]-x)
    rt = M[0]+GAMMA*x+RTSD*o.normal(size=len(x))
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
    edges = np.r_[-np.inf, (grid[1:]+grid[:-1])/2, np.inf]
    def probabilities(x):
        return np.diff(ndtr((edges[None, :]-decay*np.asarray(x)[:, None])/np.sqrt(var)), axis=1)
    return a, grid, probabilities([a])[0], probabilities(grid)


def likelihood(obs, b, m, model):
    y, rt, keep = obs
    a, grid, first, matrix = model
    def emission(j, x):
        if not keep[j]:
            return np.ones_like(x)
        p = expit(b-x)
        if not y[j]:
            return 1-p
        return p*np.exp(-.5*((rt[j]-m-GAMMA*x)/RTSD)**2)/(np.sqrt(2*np.pi)*RTSD)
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


def pilot(n, rng, summarize):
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
        obs = episode(label, 3303, i, rng)
        scores = {k: np.array([likelihood(obs, b[0], m[0], mod) for mod in mods])
                  for k, mods in models.items()}
        max_error = max(max_error, float(np.max(np.abs(scores[81]-scores[161]))/len(TIMES)))
        same += int(np.argmax(scores[81]) == np.argmax(scores[161]))
        f = int(scores[161][label] > scores[161][1-label])
        p = cats[:, category(obs, b[0])]
        h = int(p[label] > p[1-label])
        full.append(f); threshold.append(h); cells.append(f-h)
    return dict(configuration=dict(T=T, dt=DT, sigma=SIGMA, rt_sd=RTSD, mcar=0,
                                  calibration_per_rule=100, development_per_class=1000),
                contrast=summarize(cells), full_correct=sum(full), threshold_correct=sum(threshold),
                quadrature=dict(max_delta_81_161_per_observation=max_error,
                                agreement_81_161=same/n,
                                gate_pass=bool(max_error < .001 and same/n >= .99)),
                failures=0, limitations=["Nominal cell only; free parameter recovery, MNAR likelihood, "
                                         "off-family rejection and sensitivity not qualified.",
                                         "41-node scores computed but convergence gate compares 81 to 161."])
