"""Frozen P04 paired ITT runner; explicit final mode, checkpointed JSONL."""
import argparse
import hashlib
import json
import math
import os
import platform
import sys
import subprocess
import time
from pathlib import Path
import numpy as np
import scipy
import yaml
import itt_grid_qualification as q

PAPER=Path(__file__).resolve().parents[1]
ROOT=PAPER.parents[1]
MANIFEST=PAPER/'final_protocol.json'
ARTICLE=PAPER/'article.yaml'
NOMINAL=(4000,4026,4052,4078,4113)
POLICIES=('never','always','random','stress')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frozen_plan(expected):
    if not expected or digest(ARTICLE)!=expected:
        raise ValueError('canonical article SHA256 mismatch')
    a=yaml.safe_load(ARTICLE.read_text()); m=json.loads(MANIFEST.read_text())
    if a['evidence']['study']['protocol_frozen'] is not True:
        raise ValueError('protocol not frozen')
    marker='E1.3 protocol_sha256: '+digest(MANIFEST)
    if marker not in a['roadmap']['plan'].splitlines():
        raise ValueError('frozen manifest SHA256 mismatch')
    if (m['schema']!=1 or m['root']!=4404 or m['R']!=1000 or m['mcse_target_pp']!=1
            or m['cells']!=list(range(4000,4139)) or m['nominal_cells']!=list(NOMINAL)
            or m['streams']!=[0,1,4] or m['policies']!=list(POLICIES)):
        raise ValueError('frozen plan mismatch')
    required={str(p.relative_to(ROOT)) for p in (Path(__file__),Path(q.__file__),PAPER/'analysis/simulate.py',Path(q.cp_pilot.__file__),PAPER/'results/itt-grid-e128.json')}
    if set(m['sources'])!=required:
        raise ValueError('source inventory mismatch')
    for path,sha in m['sources'].items():
        if digest(ROOT/path)!=sha:raise ValueError('source SHA256 mismatch: '+path)
    if m['environment']!=environment():raise ValueError('runtime environment mismatch')
    return m


def committed_plan(expected):
    m=frozen_plan(expected)
    files=[ARTICLE,MANIFEST,*[ROOT/path for path in m['sources']]]
    for path in files:
        rel=path.relative_to(ROOT).as_posix()
        try: committed=subprocess.check_output(['git','show','HEAD:'+rel],cwd=ROOT,stderr=subprocess.DEVNULL)
        except (OSError,subprocess.CalledProcessError) as err:raise ValueError('frozen file not committed: '+rel) from err
        if hashlib.sha256(committed).hexdigest()!=digest(path):raise ValueError('frozen file differs from committed HEAD: '+rel)
    return m


def environment():
    return dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)


def grid():
    model=q.load(4); rows=list(q.scenarios(model))
    historic=json.loads((PAPER/'results/itt-grid-e128.json').read_text())
    actual=[(r['family'],r['scenario'],r['params']) for r in historic['rows']]
    if len(rows)!=139 or rows!=actual or [r['cell'] for r in historic['rows']]!=list(range(4000,4139)):
        raise ValueError('grid differs from accepted qualification')
    if tuple(4000+i for i,r in enumerate(rows) if r[1]=='base')!=NOMINAL:
        raise ValueError('nominal grid mismatch')
    return {4000+i:r for i,r in enumerate(rows)}


def summary(delta, n):
    d=np.asarray(delta,float)
    if d.shape!=(n,):raise ValueError('incomplete paired sample')
    valid=np.isfinite(d)&(np.abs(d)<=1);k=int(valid.sum());s=float(d[valid].sum())
    bounds=[100*(s-(n-k))/n,100*(s+(n-k))/n]
    if k!=n:
        return dict(n=n,valid_pairs=k,failed_pairs=n-k,mean_pp=None,sd=None,mcse_pp=None,mc_ci95_pp=None,bounds_pp=bounds,status='FAIL')
    mean=float(100*d.mean());sd=float(d.std(ddof=1));mcse=100*sd/math.sqrt(n)
    return dict(n=n,valid_pairs=k,failed_pairs=0,mean_pp=mean,sd=sd,mcse_pp=mcse,
                mc_ci95_pp=[max(-100.,mean-1.959963984540054*mcse),min(100.,mean+1.959963984540054*mcse)],bounds_pp=bounds,status='PASS' if mcse<=1 else 'PRECISION_LIMIT')


def cell_result(cell, row, n, root, rng):
    model=q.load(4);family,scenario,p=row
    x=model.batch_exog(n,p['length'],root,cell,rng);policies=POLICIES if cell in NOMINAL else POLICIES[:2]
    outputs={k:model.batch_rollout(family,k,x,return_observed=True,**p) for k in policies}
    z,U=x[1][:,:p['length']],x[2][:,:,:p['length']]
    for policy,r in outputs.items():
        available={'never':np.zeros_like(z,bool),'always':np.ones_like(z,bool),'random':U[:,0,:]<.5,'stress':z>=1}[policy]
        if any(np.shape(r[k])!=(n,) or not np.isfinite(r[k]).all() or np.any((r[k]<0)|(r[k]>1)) for k in ('p','delayed','state','delayed_state')):raise ValueError('invalid state or probability')
        if (r['events'].shape!=(n,p['length'],3) or r['probe'].shape!=(n,2) or not np.isfinite(r['events']).all() or not np.isfinite(r['probe']).all() or not np.array_equal(r['events'][:,:,0],z) or not np.isin(r['events'][:,:,1:],(0,1)).all() or np.any(r['events'][:,:,1]>available) or not np.isin(r['probe'][:,1],(0,1)).all()):raise ValueError('invalid observable log or unavailable use')
    null=family=='selection' or p['alpha']==p['tau']==p['kappa']==0
    if null and any(not np.array_equal(r[k],outputs['never'][k]) for r in outputs.values() for k in ('state','delayed_state','p','delayed')):raise ValueError('structural null violated')
    # The 16 shared non-selection tau×kappa surface cells have equivalent labels.
    alias=family=='mixture' and all(p[k]==v for k,v in q.DEFAULTS.items())
    if alias:
        for f in ('transfer','substitution','lost_practice'):
            for k in POLICIES[:2]:
                alt=model.batch_rollout(f,k,x,return_observed=True,**p)
                if any(not np.array_equal(v,alt[key]) for key,v in outputs[k].items()):raise ValueError('alias equivalence violated')
    a,b=outputs['always'],outputs['never'];immediate=summary(a['p']-b['p'],n);delayed=summary(a['delayed']-b['delayed'],n)
    if not null and (immediate['sd']==0 or delayed['sd']==0):raise ValueError('unqualified zero variance outside structural null')
    record=dict(type='cell',cell=cell,family=family,scenario=scenario,params=p,structural_null=null,alias_checked=alias,immediate=immediate,delayed=delayed,status='PRECISION_LIMIT' if any(r['status']=='PRECISION_LIMIT' for r in (immediate,delayed)) else 'PASS')
    if cell in NOMINAL:
        secondary={}
        for k,r in outputs.items():
            used=r['events'][:,:,1].any(axis=1); y=r['probe'][:,1];nu=int(used.sum());nn=n-nu
            secondary[k]=dict(immediate_vs_never=summary(r['p']-b['p'],n),delayed_vs_never=summary(r['delayed']-b['delayed'],n),bernoulli_vs_never=summary(y-b['probe'][:,1],n),mean_training_success=float(r['events'][:,:,2].mean()),mean_uptake=float(r['events'][:,:,1].mean()),mean_latent_reference_state=float(r['state'].mean()),users=nu,nonusers=nn,naive_probe_association_pp=float(100*(y[used].mean()-y[~used].mean())) if nu and nn else None)
        record['nominal_secondary']=secondary
    return record


def emit(handle,row):
    handle.write(json.dumps(row,separators=(',',':'),allow_nan=False)+'\n');handle.flush();os.fsync(handle.fileno())


def run(output,header,rows,rng,budget,resume=False,guard=None):
    done=[]
    if resume:
        raw=output.read_bytes()
        if not raw.endswith(b'\n'):raise ValueError('incomplete checkpoint line; preserve original')
        old=[json.loads(line) for line in raw.splitlines()]
        if not old or old[0]!=header or (old[-1].get('type')=='terminal' and old[-1].get('status')!='BUDGET_STOP'):raise ValueError('resume requires a matching incomplete checkpoint')
        done=[r for r in old[1:] if r.get('type')=='cell']
        if [r['cell'] for r in done]!=header['cells'][:len(done)] or any(r['status'] not in ('PASS','PRECISION_LIMIT') for r in done):raise ValueError('invalid checkpoint prefix')
        for r in done:
            family,scenario,params=rows[r['cell']]
            if (r.get('family'),r.get('scenario'),r.get('params'))!=(family,scenario,params) or any(r.get(k,{}).get('n')!=header['R'] or r[k].get('valid_pairs')!=header['R'] or r[k].get('failed_pairs')!=0 for k in ('immediate','delayed')):raise ValueError('invalid checkpoint cell')
        if any(r.get('type') not in ('cell','terminal') or (r.get('type')=='terminal' and r.get('status')!='BUDGET_STOP') for r in old[1:]):raise ValueError('invalid checkpoint history')
    started=time.monotonic()
    with output.open('a' if resume else 'x') as out:
        if not resume:emit(out,header)
        count=len(done);limited=sum(r['status']=='PRECISION_LIMIT' for r in done)
        for cell in header['cells'][count:]:
            if time.monotonic()-started>=budget:
                emit(out,dict(type='terminal',status='BUDGET_STOP',completed=count,remaining=len(rows)-count,precision_limited=limited));return False
            try:
                if guard:guard()
                r=cell_result(cell,rows[cell],header['R'],header['root'],rng)
                if guard:guard()
            except (ValueError,FloatingPointError,OverflowError,AssertionError) as e:
                emit(out,dict(type='cell',cell=cell,status='FAIL',error=str(e),failed_pairs=header['R'],bounds_pp=[-100.,100.]))
                emit(out,dict(type='terminal',status='FAILED',completed=count,remaining=len(rows)-count,precision_limited=limited));return False
            emit(out,r);count+=1;limited+=r['status']=='PRECISION_LIMIT'
        emit(out,dict(type='terminal',status='SMOKE_COMPLETE' if header['mode']=='smoke' else ('PRECISION_LIMIT' if limited else 'COMPLETE'),completed=count,remaining=0,precision_limited=limited))
    return header['mode']=='smoke' or not limited


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=('smoke','final'),required=True);p.add_argument('--expected-article-sha256');p.add_argument('--output',type=Path,required=True);p.add_argument('--resume',action='store_true');p.add_argument('--budget-seconds',type=float,default=600);a=p.parse_args()
    if not math.isfinite(a.budget_seconds) or not 0<a.budget_seconds<=600:p.error('budget must be in (0,600]')
    if a.mode=='final':
        plan=committed_plan(a.expected_article_sha256)
        guard=lambda:committed_plan(a.expected_article_sha256)
        root,n,cells=plan['root'],plan['R'],plan['cells']
        rows=grid()
        # Only this strictly gated branch can construct final streams.
        def rng(r,p,c,i,s):
            if r!=root or p!=4 or s not in (0,1,4) or c not in cells or not 0<=i<n:raise ValueError('final seed outside manifest')
            return np.random.default_rng(np.random.SeedSequence(r,spawn_key=(p,c,i,s)))
    else:
        if a.expected_article_sha256:p.error('article SHA is only used for final mode')
        root,n,cells=2202,16,list(NOMINAL);rng=q.rng;guard=None
        rows=grid();rows={c:rows[c] for c in cells}
    header=dict(type='header',schema=1,mode=a.mode,root=root,R=n,cells=cells,article_sha256=digest(ARTICLE),manifest_sha256=digest(MANIFEST),environment=environment(),primary='paired conditional probability ITT in percentage points')
    if not run(a.output,header,rows,rng,a.budget_seconds,a.resume,guard):raise SystemExit(1)

if __name__=='__main__':main()
