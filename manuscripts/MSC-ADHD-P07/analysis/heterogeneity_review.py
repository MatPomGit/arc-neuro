"""T05 review: conditional EB intervals, paired policy contrasts and sensitivities."""
import argparse
import csv
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import platform
import statistics as st
import numpy as np
import scipy
from scipy.special import expit
from scipy.stats import t as student
import heterogeneity as h
from simulate import evaluate, learn, rules


def cases():
    s=h.scenarios()
    base=s['reference']
    for name,change in {
        'selection_zero':dict(selection=0), 'selection_high':dict(selection=.6),
        'drop_informative':dict(dropout=.25,informative_dropout=True),
        'mar_profile':dict(missing=.25,mechanism='MAR_H')
    }.items(): s[name]=dict(base,**change)
    return s


def weighted_quantile(x,w,p):
    ix=np.argsort(x); c=np.cumsum(w[ix]); c/=c[-1]
    return float(x[ix[min(np.searchsorted(c,p),len(ix)-1)]])


def effect_nodes(x,b,z):
    re=z*np.exp(b[7:]); d=[]
    for c in (0,1):
        for history in (0.,1.):
            r=(0,0,x,c,history)
            d.append(expit(np.dot(h.design(r,1),b[:7])+re[:,0]+re[:,1])-
                     expit(np.dot(h.design(r,0),b[:7])+re[:,0]))
    return np.mean(d,axis=0)


def true_effect(x,u,v):
    return float(np.mean([expit(-.2+.3*x+.2*c+.4*a+u-.15+.7*c+.15*x+v)-
                          expit(-.2+.3*x+.2*c+.4*a+u) for c in (0,1) for a in (0,1)]))


def decisions(people,b,z,lw):
    result={}
    for person in people:
        w=h.posterior([r for r in person if r[1]<20],b,z,lw)
        for r in person:
            if r[1]>=20: result[r[:2]]=float(np.diff(h.risks(r,b,z,w))[0]>0)
    return result


def run_case(s,seed,order=7,sd_min=.05):
    people,latent,ledger=h.generate(s['n'],s,seed,audit=True)
    split=len(people)//2; train,test=people[:split],people[split:]
    b,ok,obj,grad=h.fit(train,order,sd_min,True)
    out=dict(converged=int(ok),objective=obj,gradient=grad)
    if not ok:return out
    z,lw=h.quadrature(order); prior=np.exp(lw)
    context,profile=learn([r for p in train for r in p]); base=rules(context,profile)
    early=[r for p in test for r in p if r[1]<20]
    late=[r for p in test for r in p if r[1]>=20]
    out.update(sd_slope=float(np.exp(b[-1])),sd_intercept=float(np.exp(b[-2])),
               slope_boundary=int(abs(b[-1]-np.log(sd_min))<1e-5 or abs(b[-1]-np.log(2.5))<1e-5),
               intercept_boundary=int(abs(b[-2]-np.log(sd_min))<1e-5 or abs(b[-2]-np.log(2.5))<1e-5))
    for j,k in enumerate(('planned','attended','available','dropped')):out[k]=sum(l[j] for l in ledger[split:])
    out.update(early_available=len(early),late_available=len(late),late_observed=sum(r[8] is not None for r in late))
    cov=[]; widths=[]; err=[]; true=[]; estimated=[]; stable=[[],[]]; a1=[[],[]]; a2=[[],[]]
    for i,p in enumerate(test,split):
        first=[r for r in p if r[1]<20]; second=[r for r in p if r[1]>=20]
        w=h.posterior(first,b,z,lw); x,u,v=latent[i]; d=effect_nodes(x,b,z)
        lo,hi=[weighted_quantile(d,w,q) for q in (.025,.975)]; truth=true_effect(x,u,v); est=float(w@d)
        cov.append(int(lo<=truth<=hi));widths.append(hi-lo);err.append((est-truth)**2);true.append(truth);estimated.append(est)
        if not any(r[8] is not None for r in first) or not any(r[8] is not None for r in second):continue
        w2=h.posterior(second,b,z,lw)
        for c in (0,1):
            probe=(0,0,x,c,0.)
            p1=int(np.diff(h.risks(probe,b,z,w))[0]>0);p2=int(np.diff(h.risks(probe,b,z,w2))[0]>0)
            stable[c].append(int(p1==p2));a1[c].append(p1);a2[c].append(p2)
    out.update(eb_coverage=float(np.mean(cov)),eb_width=float(np.mean(widths)),eb_rmse=float(np.sqrt(np.mean(err))),
               eb_n=len(cov),true_risk_sd=float(np.std(true)),estimated_risk_sd=float(np.std(estimated)),stability_n=len(stable[0]))
    for c in (0,1):
        for k,ls in [('agreement',stable),('action_first',a1),('action_second',a2)]:out[f'{k}_c{c}']=st.mean(ls[c]) if ls[c] else None
    d=decisions(test,b,z,lw)
    population=lambda r:float(np.diff(h.risks(r,b,z,prior))[0]>0)
    by_profile=s['mechanism']=='MAR_H'
    cold=evaluate(early,population,by_profile)
    for k in ('ope','reference_value','ess','supported'):out['cold_'+k]=cold[k]
    policies={k:base[k] for k in ('pause','action','random','context','personal')}
    policies.update(hier_new=population,hier_within=lambda r:d[r[:2]])
    for k,p in policies.items():
        ev=evaluate(late,p,by_profile)
        for m in ('ope','reference_value','ess','supported','weight_max','matched'):out[k+'_'+m]=ev[m]
    for k in policies:
        if k=='hier_within':continue
        for m in ('ope','reference_value'):
            a,c=out['hier_within_'+m],out[k+'_'+m];out['gain_'+k+'_'+m]=None if a is None or c is None else a-c
    return out


def summary(values):
    v=[x for x in values if x is not None];n=len(v)
    if not n:return dict(n=0,mean=None,mcse=None,ci95=None)
    m=st.mean(v);se=st.stdev(v)/n**.5 if n>1 else None
    q=float(student.ppf(.975,n-1))*se if se is not None else None
    return dict(n=n,mean=m,mcse=se,ci95=None if q is None else [m-q,m+q])


def wilson(k,n):
    if not n:return None
    p=k/n;z=1.95996398454;den=1+z*z/n;c=(p+z*z/(2*n))/den;w=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [float(max(0,c-w)),float(min(1,c+w))]


def task(arg):return run_case(*arg)


def export(out,path):
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(out,allow_nan=False,separators=(',',':'))+'\n')
    with path.with_suffix('.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['scenario','metric','n','mean','mcse','lo','hi'])
        for name,c in out['cases'].items():
            for k,v in c['metrics'].items():w.writerow([name,k,v['n'],v['mean'],v['mcse'],*(v['ci95'] or [None,None])])
    points=[]
    for k in ('zero','small','reference','large'):
        v=out['cases'].get(k,{}).get('metrics',{}).get('gain_hier_new_reference_value')
        if v and v['ci95']:points.append((k,100*v['mean'],*[100*x for x in v['ci95']]))
    if points:
        low=min(0,min(p[2] for p in points));high=max(.1,max(p[3] for p in points));y=lambda v:250-200*(v-low)/(high-low)
        svg=['<svg xmlns="http://www.w3.org/2000/svg" width="700" height="300" viewBox="0 0 700 300"><rect width="700" height="300" fill="white"/><g font-family="sans-serif" font-size="12" fill="#222">', '<text x="350" y="20" text-anchor="middle">Incremental personalization vs population policy (pp)</text>']
        for i in range(5):
            v=low+(high-low)*i/4;svg.append(f'<path d="M65 {y(v)} H680" stroke="#ddd"/><text x="58" y="{y(v)+4}" text-anchor="end">{v:.2f}</text>')
        svg.append(f'<path d="M65 {y(0)} H680" stroke="#555"/>')
        for i,(k,m,l,u) in enumerate(points):
            x=120+145*i;svg.append(f'<path d="M{x} {y(l)} V{y(u)} M{x-5} {y(l)} H{x+5} M{x-5} {y(u)} H{x+5}" stroke="#333"/><circle cx="{x}" cy="{y(m)}" r="5" fill="#356b91"/><text x="{x}" y="270" text-anchor="middle">{k}</text>')
        svg.append('<text x="350" y="290" text-anchor="middle">Synthetic scenario; t interval for Monte Carlo mean</text></g></svg>');path.with_suffix('.svg').write_text(''.join(svg)+'\n')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--reps',type=int,default=20);p.add_argument('--key-reps',type=int,default=100);p.add_argument('--workers',type=int,default=1);p.add_argument('--seed',type=int,default=20261203);p.add_argument('--scenario',action='append',choices=cases());p.add_argument('--output',type=Path,required=True);p.add_argument('--order',type=int,default=7);p.add_argument('--sd-min',type=float,default=.05);a=p.parse_args()
    if min(a.reps,a.key_reps)<2 or a.workers<1 or a.order<3 or not 0<a.sd_min<=.4:p.error('invalid settings')
    out=dict(manifest=dict(seed=a.seed,order=a.order,sd_min=a.sd_min,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (Path(__file__),Path(h.__file__),Path(h.__file__).with_name('simulate.py'))}),cases={})
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        for i,(name,s) in enumerate(cases().items()):
            if a.scenario and name not in a.scenario:continue
            n=a.key_reps if name in ('zero','small','reference','large') else a.reps
            runs=list(pool.map(task,[(s,a.seed+100000*i+j,a.order,a.sd_min) for j in range(n)]))
            metrics={k:summary([r.get(k) for r in runs]) for k in sorted(set().union(*(r.keys() for r in runs)))}
            out['cases'][name]=dict(parameters=s,n=n,metrics=metrics,convergence_wilson=wilson(sum(r['converged'] for r in runs),n),runs=runs)
            export(out,a.output);print(name,n,sum(r['converged'] for r in runs),flush=True)


if __name__=='__main__':main()
