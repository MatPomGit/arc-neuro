"""Parallel, resumable GLMM calibration. Python 3.10+; numpy/scipy/statsmodels."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[key]='1'
import argparse, json, sqlite3, hashlib, warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy.special import expit
from scipy.sparse import csr_matrix, hstack
from scipy.stats import binomtest
from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
PROJECTS=('MSC-APH-P02','MSC-AGN-P01','MSC-AD-P01','MSC-STROKE-P02')

def replicate(task):
    p,n,phase,b,seed,effect=task
    try:
        r=np.random.default_rng(np.random.SeedSequence([seed,PROJECTS.index(p),n,phase,b]))
        person,item=np.indices((n,20)).reshape(2,-1); period=(item>=10).astype(int); arm=(person+period)%2; side=item%2
        baseline=r.normal(size=20)[item]; stroke=p==PROJECTS[3]
        eta=-.3+.2*period+.25*baseline+r.normal(0,.7,n)[person]+r.normal(0,.4,20)[item]
        beta=effect if phase==2 else 0.
        eta+=(-.6*side+beta*arm*side) if stroke else beta*arm
        y=r.binomial(1,expit(eta));
        if p==PROJECTS[1]: y[r.random(len(y))<.03]=0
        # Reference coding: arm coefficient is directly the neglected-side contrast.
        X=np.column_stack([np.ones(len(y)),arm,period,baseline]+([1-side,arm*(1-side)] if stroke else []))
        rows=np.arange(len(y)); ones=np.ones(len(y)); Z=hstack([csr_matrix((ones,(rows,person)),shape=(len(y),n)),csr_matrix((ones,(rows,item)),shape=(len(y),20))],format='csr')
        m=BinomialBayesMixedGLM(y,X,Z,np.repeat([0,1],[n,20]))
        with warnings.catch_warnings():
            warnings.simplefilter('ignore'); f=m.fit_vb(minim_opts={'maxiter':500})
        est=float(f.fe_mean[1]); sd=float(f.fe_sd[1]); ok=bool(f.optim_retvals.success) and np.isfinite(est) and np.isfinite(sd) and sd>0
        return phase,b,est if ok else None,est/sd if ok else None,None if ok else 'nonconvergence/nonfinite'
    except Exception as e: return phase,b,None,None,repr(e)

def interval(k,n):
    ci=binomtest(k,n).proportion_ci(); return [float(ci.low),float(ci.high)]

def main():
    a=argparse.ArgumentParser(); a.add_argument('--replications',type=int,default=10000); a.add_argument('--workers',type=int,default=4); a.add_argument('--grid',type=int,nargs='+',default=list(range(20,601,20))); a.add_argument('--projects',nargs='+',choices=PROJECTS,default=list(PROJECTS)); a.add_argument('--seed',type=int,default=20261218); a.add_argument('--effect',type=float,default=.4); a.add_argument('--db',default='glmm_e118.sqlite'); a.add_argument('--out',default='glmm_e118.json'); x=a.parse_args()
    if x.replications<2 or x.workers<1 or any(n<4 or n%2 for n in x.grid): a.error('invalid replications, workers or grid')
    config=json.dumps({'seed':x.seed,'effect':x.effect,'code':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},sort_keys=True)
    db=sqlite3.connect(x.db); db.execute('create table if not exists fits (config text,p text,n integer,phase integer,b integer,est real,z real,error text,primary key(config,p,n,phase,b))'); db.commit(); results=[]
    with ProcessPoolExecutor(max_workers=x.workers) as pool:
        for p in x.projects:
            for n in sorted(set(x.grid)):
                for phase in range(3):
                    done={v[0] for v in db.execute('select b from fits where config=? and p=? and n=? and phase=?',(config,p,n,phase))}
                    tasks=[(p,n,phase,b,x.seed,x.effect) for b in range(x.replications) if b not in done]
                    for row in pool.map(replicate,tasks,chunksize=1):
                        db.execute('insert or replace into fits values (?,?,?,?,?,?,?,?)',(config,p,n,*row)); db.commit()
                groups=[db.execute('select est,z from fits where config=? and p=? and n=? and phase=? and b<? and error is null',(config,p,n,i,x.replications)).fetchall() for i in range(3)]
                row={'project':p,'n':n,'B':x.replications,'failures':[x.replications-len(g) for g in groups]}
                if all(groups):
                    q=float(np.quantile(np.abs(np.array(groups[0])[:,1]),.95,method='higher')); row['threshold']=q
                    for name,g in zip(('alpha','power'),groups[1:]):
                        k=int(np.sum(np.abs(np.array(g)[:,1])>q)); row[name]=k/x.replications; row[name+'_ci']=interval(k,x.replications); row[name+'_mean_est']=float(np.mean(np.array(g)[:,0]))
                    row['qualified']=x.replications>=10000 and not any(row['failures']) and row['alpha_ci'][0]>=.04 and row['alpha_ci'][1]<=.06 and row['power_ci'][0]>=.8
                results.append(row); tmp=Path(x.out+'.tmp'); tmp.write_text(json.dumps({'config':json.loads(config),'results':results},indent=2)); tmp.replace(x.out); print(row,flush=True)
                if row.get('qualified'): break
    db.close()
if __name__=='__main__': main()
