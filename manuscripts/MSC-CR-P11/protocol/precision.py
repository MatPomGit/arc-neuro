"""Synthetic H1 precision planning; no empirical data."""
import hashlib
import json
import platform
from pathlib import Path
import numpy as np
import scipy
from scipy.stats import rankdata
from scipy.special import ndtr

SEED, BOOT_SEED, B, M, NREP = 20261213, 1102, 5000, 4, 12
SIZES = (20, 40, 80, 160)
SCENARIOS = [(e,s,c) for e,s in ((.65,.25),(.45,.35)) for c in (0.,.35)]


def rank_spec(x):
    order = np.argsort(x, kind='stable')
    starts = np.r_[0, np.flatnonzero(np.diff(x[order]))+1]
    groups = np.repeat(np.arange(len(starts)), np.diff(np.r_[starts,len(x)]))
    return order, starts, groups


def weighted_ranks(w, spec):
    order, starts, groups = spec
    g = np.add.reduceat(w[:,order], starts, axis=1)
    mids = np.cumsum(g, axis=1) - (g-1)/2
    ranks = np.empty(w.shape, dtype=float)
    ranks[:,order] = mids[:,groups]
    return ranks


def wcorr(a,b,w):
    n = w.sum(axis=1, keepdims=True)
    a = a - (a*w).sum(axis=1,keepdims=True)/n
    b = b - (b*w).sum(axis=1,keepdims=True)/n
    den = np.sqrt((w*a*a).sum(axis=1)*(w*b*b).sum(axis=1))
    return np.divide((w*a*b).sum(axis=1),den,out=np.full(len(w),np.nan),where=den>0)


def paired(x, clusters, b=B, seed=BOOT_SEED, batch=128):
    x=np.asarray(x,float); clusters=np.asarray(clusters)
    if x.ndim!=2 or x.shape[1]!=3 or len(x)!=len(clusters) or not np.isfinite(x).all() or b<1:
        raise ValueError('expected complete finite Q/evidence/style triples and cluster IDs')
    ids, inv=np.unique(clusters,return_inverse=True); k=len(ids)
    if k<2: raise ValueError('need at least two clusters')
    specs=[rank_spec(v) for v in x.T]
    def evaluate(w):
        q,e,s=[weighted_ranks(w,t) for t in specs]
        return wcorr(q,e,w),wcorr(q,s,w)
    e,s=evaluate(np.ones((1,len(x)),dtype=int)); point=float(e[0]-s[0])
    rng=np.random.default_rng(seed); draws=[]
    for i in range(0,b,batch):
        n=min(batch,b-i)
        counts=rng.multinomial(k,np.full(k,1/k),size=n)
        e_b,s_b=evaluate(counts[:,inv]); draws.extend((e_b-s_b).tolist())
    arr=np.array(draws); valid=arr[np.isfinite(arr)]; fraction=len(valid)/b
    ci=np.quantile(valid,[.025,.975]).tolist() if np.isfinite(point) and fraction>=.95 else None
    return {'rho_e':float(e[0]),'rho_s':float(s[0]),'delta':point,'valid_fraction':fraction,'ci':ci}


def simulate(k,e,s,icc,rng):
    z=np.sqrt(icc)*rng.normal(size=(k,1,3))+np.sqrt(1-icc)*rng.normal(size=(k,M,3))
    q,u,v=z.reshape(-1,3).T
    return np.column_stack((np.minimum(12,np.floor(13*ndtr(q)))/12,e*q+np.sqrt(1-e*e)*u,s*q+np.sqrt(1-s*s)*v))


def self_test():
    x=np.array([[0,1,5],[0,2,4],[1,2,3],[2,4,2],[2,4,1],[3,5,0]],float)
    w=np.array([[2,2,0,0,1,1],[1,1,2,2,0,0]])
    for j in range(3):
        ranks=weighted_ranks(w,rank_spec(x[:,j]))
        for i,wi in enumerate(w):
            idx=np.repeat(np.arange(len(x)),wi)
            assert np.allclose(np.repeat(ranks[i],wi),rankdata(x[idx,j]))
    clusters=np.repeat(np.arange(3),2)
    r=paired(x,clusters,257); assert r==paired(x,clusters,257,batch=64)
    a,b,c=rankdata(x,axis=0).T; assert np.isclose(r['delta'],np.corrcoef(a,b)[0,1]-np.corrcoef(a,c)[0,1])
    counts=np.random.default_rng(BOOT_SEED).multinomial(3,np.full(3,1/3),size=257); ds=[]
    for count in counts:
        y=np.repeat(x,np.repeat(count,2),axis=0); ranks=rankdata(y,axis=0)
        if np.any(np.std(ranks,axis=0)==0): continue
        cc=np.corrcoef(ranks.T); ds.append(cc[0,1]-cc[0,2])
    assert np.isclose(r['valid_fraction'],len(ds)/257)
    assert r['ci'] is None if len(ds)/257<.95 else np.allclose(r['ci'],np.quantile(ds,[.025,.975]))
    y=x.copy(); y[:,0]=1; bad=paired(y,clusters,100); assert bad['ci'] is None and bad['valid_fraction']==0
    try: paired(x,np.zeros(len(x)),10)
    except ValueError: pass
    else: raise AssertionError('one cluster accepted')
    print('PASS: weighted ties, point, explicit paired bootstrap, deterministic replay, degenerate and single-cluster cases',flush=True)


def main():
    import argparse
    import os
    parser = argparse.ArgumentParser(description='Run one synthetic precision cell; never overwrite a checkpoint.')
    parser.add_argument('--clusters', type=int, required=True)
    parser.add_argument('--scenario', type=int, choices=range(len(SCENARIOS)), required=True)
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).with_name('precision_cells'))
    args = parser.parse_args()
    k, j = args.clusters, args.scenario
    if k < 2:
        parser.error('at least two clusters required')
    e, s, icc = SCENARIOS[j]
    path = args.output_dir / f'k{k}-s{j}.json'
    if path.exists():
        raise SystemExit(f'Checkpoint exists: {path}; verify before reuse, do not overwrite.')
    self_test()
    reps = []
    for i in range(NREP):
        rng = np.random.default_rng(np.random.SeedSequence([SEED,k,j,i]))
        x = simulate(k,e,s,icc,rng)
        r = paired(x,np.repeat(np.arange(k),M))
        ci = r['ci']
        reps.append([i, r['rho_e'], r['rho_s'], r['delta'], r['valid_fraction'], ci,
                     None if ci is None else (ci[1]-ci[0])/2])
    widths = [r[-1] for r in reps if r[-1] is not None]
    payload = {'checkpoint':f'P11-PREC-K{k}-S{j}', 'kind':'synthetic', 'k':k, 'scenario':j,
               'latent_parameters':[e,s,icc], 'seed':SEED,'bootstrap_seed':BOOT_SEED,
               'bootstrap_reps':B,'outer_reps':NREP,'responses_per_cluster':M,
               'criterion':'at least 10/12 widths <= 0.20 in each scenario',
               'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,
               'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'columns':['rep','rho_e','rho_s','delta','valid_fraction','ci','halfwidth'],
               'success':sum(w<=.20 for w in widths),'median_halfwidth':float(np.median(widths)) if widths else None,
               'max_halfwidth':max(widths) if widths else None,'reps':reps}
    raw=(json.dumps(payload,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.tmp')
    with tmp.open('xb') as f:
        f.write(raw); f.flush(); os.fsync(f.fileno())
    os.link(tmp,path)  # Atomic no-overwrite publication of the completed cell.
    tmp.unlink()
    assert path.read_bytes()==raw
    print('sha256',hashlib.sha256(raw).hexdigest(),flush=True)
    print(raw.decode(),end='',flush=True)

if __name__=='__main__': main()
