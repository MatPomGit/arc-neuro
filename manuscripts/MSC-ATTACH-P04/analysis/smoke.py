import json, hashlib, platform
import numpy as np
import sklearn
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit

def run(effect, seed):
    rng=np.random.default_rng(seed)
    n=200
    g=np.repeat(np.arange(n),42)
    person=rng.normal(size=(n,4))
    context=rng.normal(size=len(g))
    x=np.column_stack((person[g,:2],context,np.full(len(g),3.),person[g,2]))
    opportunity=rng.random(len(g))<expit(.5+.3*context)
    y=(rng.random(len(g))<expit(-.5+.4*x[:,0]+.3*x[:,1]+.4*context+effect*x[:,4]+.4*person[g,3])).astype(int)
    observed=rng.random((n,14,4))>=.25
    eligible=(observed[:,:,:-1]&observed[:,:,1:]).ravel()&opportunity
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
    return dict(seed=seed,effect=effect,train_windows=len(tr),test_windows=len(te),test_event_prevalence=float(y[te].mean()) if len(te)>0 else None,test_people=len(d),test_people_excluded=n-len(train_people)-len(d),train_people_excluded=len(train_people)-len(np.unique(g[tr])),prevalence_ref=prevalence_ref,brier_ref=brier_ref,brier_base=float(b0.mean()),brier_aug=float(b1.mean()),delta_b=float(d.mean()),relative_delta_b=float(d.mean()/b0.mean()) if b0.mean()>0 else None,ci=np.quantile(boot,[.025,.975]).tolist(),C=[c0,c1])
if __name__=='__main__':
    print(json.dumps(dict(synthetic=True,replicate=0,python=platform.python_version(),numpy=np.__version__,sklearn=sklearn.__version__,results=[run(0,20261224),run(.6,20261224)]),indent=2,sort_keys=True))
