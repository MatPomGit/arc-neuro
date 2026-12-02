"""Prespecified paired synthetic IPW screen. No participant data."""
import argparse, csv, hashlib, json, platform, sys, warnings
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import scipy, statsmodels
from simulate import generate, stream
from estimators import resample
from validate_f03 import points
from ipw import point_ipw, contrast

PLAN=dict(seed=20261204,scenarios=['null_complete','base','mnar'],rep=24,b=39,m=2,
          methods=['ipw','glmm_re','gee_re','gee_no_re'],min_success=.9,bias_limit=.02,
          coverage_range=[.90,.98],type_I_limit=.10,mcse_limit=.02)


def one(job):
    cfg,i=job; name=cfg['name']; seed=PLAN['seed']; b=PLAN['b']; m=PLAN['m']
    data,truth,_=generate(cfg,stream(seed,name,i,0),diagnostics=True)
    full=data.pop('oracle'); pi=data.pop('inclusion'); data.pop('diagnostic')
    # Oracle is diagnostic only; fitted methods receive no full outcome or propensities.
    oracle,_=contrast(data,pi)
    complete={**data,'y':full}
    complete_rd,_=contrast(complete,np.ones_like(full))
    def evaluate(d,kind):
        vals={}; diag={}; errors={}
        try:
            x,diag=point_ipw(d); vals['ipw']=float(x[0])
        except (ValueError,RuntimeError,np.linalg.LinAlgError) as e:
            vals['ipw']=np.nan; errors['ipw']=str(e)
        for k,v in points(d,stream(seed,name,i,kind),m).items():
            vals[k]=float(np.mean(v))
            if not np.isfinite(vals[k]): errors[k]='Nonfinite or failed MI fit'
        return vals,diag,errors
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        center,diag,errors=evaluate(data,1); boots={k:[] for k in center}; fails={k:0 for k in center}
        for j in range(b):
            sample=resample(data,stream(seed,name,i,1000+j)); vals,_,err=evaluate(sample,2000+j)
            for k,v in vals.items():
                if np.isfinite(v): boots[k].append(v)
                else: fails[k]+=1
        rows=[]
        for k,e in center.items():
            ok=np.isfinite(e) and len(boots[k])>=np.ceil(PLAN['min_success']*b)
            lo,hi=np.quantile(boots[k],[.025,.975]) if ok else (np.nan,np.nan)
            clean=lambda v: float(v) if np.isfinite(v) else None
            rows.append(dict(scenario=name,rep=i,method=k,truth=float(truth[0]),estimate=clean(e),lo=clean(lo),hi=clean(hi),success=bool(ok),bootstrap_ok=len(boots[k]),error=errors.get(k,''),warning_count=len(caught),missing=float(np.isnan(data['y']).mean()),oracle_ipw=float(oracle[0]),oracle_complete=float(complete_rd[0]),max_weight=diag.get('max_weight') if k=='ipw' else None,min_cluster_ess=diag.get('min_cluster_ess') if k=='ipw' else None))
    return rows


def summarize(rows):
    out=[]
    for name in PLAN['scenarios']:
        for method in PLAN['methods']:
            allr=[x for x in rows if x['scenario']==name and x['method']==method]; rs=[x for x in allr if x['success']]; n=len(rs)
            result=dict(scenario=name,method=method,success=n,total=len(allr),bootstrap_ok=sum(x['bootstrap_ok'] for x in allr))
            if n:
                err=np.array([x['estimate']-x['truth'] for x in rs]); p=np.mean([x['lo']<=x['truth']<=x['hi'] for x in rs]); rej=np.mean([x['lo']>0 or x['hi']<0 for x in rs]); z=1.96
                result.update(bias=float(err.mean()),rmse=float(np.sqrt(np.mean(err**2))),coverage=float(p),rejection=float(rej),mcse_bias=float(err.std(ddof=1)/np.sqrt(n)) if n>1 else None,mcse_coverage=float(np.sqrt(p*(1-p)/n)),mcse_rejection=float(np.sqrt(rej*(1-rej)/n)),wilson_half=float(z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)),oracle_ipw_bias=float(np.mean([x['oracle_ipw']-x['truth'] for x in rs])),oracle_complete_bias=float(np.mean([x['oracle_complete']-x['truth'] for x in rs])))
                if method=='ipw': result.update(max_weight=max(x['max_weight'] for x in rs),min_cluster_ess=min(x['min_cluster_ess'] for x in rs))
            out.append(result)
    return out


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',required=True);ap.add_argument('--workers',type=int,default=4);ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int,default=PLAN['rep']);a=ap.parse_args()
    if not 0<=a.start<a.stop<=PLAN['rep']: ap.error('Invalid replication range')
    cfg=json.loads(Path(__file__).with_name('config.json').read_text());jobs=[({**cfg['defaults'],**c},i) for c in cfg['cases'] if c['name'] in PLAN['scenarios'] for i in range(a.start,a.stop)]
    out=Path(a.out);out.mkdir(parents=True,exist_ok=True);rows=[]
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        for batch in pool.map(one,jobs): rows.extend(batch)
    rows.sort(key=lambda x:(x['scenario'],x['rep'],x['method']))
    (out/'replicates.json').write_text(json.dumps(rows,separators=(',',':'),allow_nan=False)+'\n')
    (out/'summary.json').write_text(json.dumps(summarize(rows),indent=2,allow_nan=False)+'\n')
    names=['ipw.py','validate_ipw.py','tasks.py','simulate.py','estimators.py','validate_f03.py','config.json']
    sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    manifest=dict(synthetic=True,plan=PLAN,replication_range=[a.start,a.stop],workers=a.workers,python=sys.version,platform=platform.platform(),numpy=np.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__,sources={n:sha(Path(__file__).with_name(n)) for n in names},artifacts={n:sha(out/n) for n in ['replicates.json','summary.json']})
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print(len(rows),'method rows')

if __name__=='__main__':main()
