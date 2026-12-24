import json, hashlib, platform
import numpy as np

def observation_masks(rng, baseline, y, opportunity, loss, missingness, jitter, seed):
    """Prompt-level loss and admissibility; realized lag is never a predictor."""
    if not 0 <= loss < 1 or not 0 <= jitter < 1.5:
        raise ValueError("invalid loss or jitter")
    n = len(baseline)
    shape = (n, 14, 4)
    if missingness == "MCAR":
        prob = loss
    elif missingness in ("MAR", "MNAR"):
        if missingness == "MAR":
            indicator = np.broadcast_to((baseline > 0)[:, None, None], shape)
        else:
            indicator = np.zeros(shape, dtype=bool)
            indicator[:, :, 1:] = (y.astype(bool) & opportunity).reshape(n, 14, 3)
        # Exact mean loss probability in each synthetic replicate.
        prob = loss + min(loss, 1-loss) * (indicator.astype(float) - indicator.mean())
    else:
        raise ValueError("unknown missingness mechanism")
    observed = rng.random(shape) >= prob
    temporal = np.ones(n * 42, dtype=bool)
    if jitter:
        lag_rng = np.random.default_rng(np.random.SeedSequence([seed, 9131]))
        deviations = lag_rng.uniform(-jitter, jitter, size=shape)
        elapsed = (3 + np.diff(deviations, axis=2)).ravel()
        temporal = (elapsed >= 1) & (elapsed <= 4)
    return observed, temporal

def run(effect, seed, *, loss=.25, missingness='MCAR', jitter=0.):
    from sklearn.model_selection import GroupKFold
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LogisticRegression
    from scipy.special import expit

    rng=np.random.default_rng(seed)
    n=200
    g=np.repeat(np.arange(n),42)
    person=rng.normal(size=(n,4))
    context=rng.normal(size=len(g))
    x=np.column_stack((person[g,:2],context,np.full(len(g),3.),person[g,2]))
    opportunity=rng.random(len(g))<expit(.5+.3*context)
    y=(rng.random(len(g))<expit(-.5+.4*x[:,0]+.3*x[:,1]+.4*context+effect*x[:,4]+.4*person[g,3])).astype(int)
    observed, temporal = observation_masks(rng, person[:, 0], y, opportunity, loss, missingness, jitter, seed)
    eligible=(observed[:,:,:-1]&observed[:,:,1:]).ravel()&opportunity&temporal
    train_people=rng.permutation(n)[:140]
    tr=np.flatnonzero(eligible&np.isin(g,train_people)); te=np.flatnonzero(eligible&~np.isin(g,train_people))
    assert not set(g[tr])&set(g[te])
    folds=list(GroupKFold(5).split(x[tr],y[tr],g[tr]))
    def fit(cols):
        def model(c): return make_pipeline(StandardScaler(),LogisticRegression(C=c,max_iter=1000))
        def loss(idx,p):
            return np.array([np.mean((y[idx][g[idx]==i]-p[g[idx]==i])**2) for i in np.unique(g[idx])])
        scores=[]
        for c in [.1,1,10]:
            scores.append(np.mean(np.concatenate([loss(tr[b],model(c).fit(x[tr[a],:cols],y[tr[a]]).predict_proba(x[tr[b],:cols])[:,1]) for a,b in folds])))
        c=[.1,1,10][np.argmin(scores)]
        p=model(c).fit(x[tr,:cols],y[tr]).predict_proba(x[te,:cols])[:,1]
        return c,loss(te,p)
    c0,b0=fit(4); c1,b1=fit(5); d=b0-b1
    prevalence_ref=float(np.mean([y[tr][g[tr]==i].mean() for i in np.unique(g[tr])]))
    brier_ref=float(np.mean([np.mean((y[te][g[te]==i]-prevalence_ref)**2) for i in np.unique(g[te])]))
    boot=d[rng.integers(len(d),size=(2000,len(d)))].mean(axis=1)
    return dict(seed=seed,effect=effect,prompt_loss=float(1-observed.mean()),temporal_eligible=float(temporal.mean()),opportunity_rate=float(opportunity.mean()),train_windows=len(tr),test_windows=len(te),test_event_prevalence=float(y[te].mean()) if len(te)>0 else None,test_people=len(d),test_people_excluded=n-len(train_people)-len(d),train_people_excluded=len(train_people)-len(np.unique(g[tr])),prevalence_ref=prevalence_ref,brier_ref=brier_ref,brier_base=float(b0.mean()),brier_aug=float(b1.mean()),delta_b=float(d.mean()),relative_delta_b=float(d.mean()/b0.mean()) if b0.mean()>0 else None,ci=np.quantile(boot,[.025,.975]).tolist(),C=[c0,c1])
if __name__=='__main__':
    import sklearn
    print(json.dumps(dict(synthetic=True,replicate=0,python=platform.python_version(),numpy=np.__version__,sklearn=sklearn.__version__,results=[run(0,20261224),run(.6,20261224)]),indent=2,sort_keys=True))
