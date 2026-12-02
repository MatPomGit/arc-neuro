"""T05 synthetic balanced-session MRT, logistic Gaussian random effects.
Marginal likelihood by tensor Gauss-Hermite quadrature, no empirical inputs.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import random
import statistics as st
import numpy as np
import scipy
from scipy.special import expit, logsumexp
from scipy.optimize import minimize
from numpy.polynomial.hermite import hermgauss
from simulate import evaluate, learn, rules

HERE = Path(__file__).resolve().parent


def generate(n, s, seed, audit=False):
    """Two sessions, five 2+2 blocks each; dropout only between sessions."""
    rng = random.Random(seed)
    people, latent, ledger = [], [], []
    for i in range(n):
        x = rng.choice((-1, 1))
        u, v = rng.gauss(0, .45), rng.gauss(0, s['sd'])
        la = ly = 0.
        rows = []
        drop_draw = rng.random()
        dropped = drop_draw < s['dropout']
        latent.append((x,u,v))
        attended = available = 0
        for session in range(2):
            if session:
                if s.get('informative_dropout'):
                    dropped = drop_draw < float(expit(np.log(s['dropout']/(1-s['dropout'])) + 1.5*(.5-ly)))
                la *= s['retention']; ly *= s['retention']
            for block in range(5):
                cc = [0, 0, 1, 1]; rng.shuffle(cc)
                for j, c in enumerate(cc):
                    t = 20*session+4*block+j
                    ui, ua, uy, ur = [rng.random() for _ in range(4)]
                    if session and dropped:
                        continue
                    attended += 1
                    if ui >= .65+.12*c+s['selection']*(ly-.5):
                        continue
                    available += 1
                    eta = -.2+.3*x+.2*c+.4*la+u
                    p0 = float(expit(eta)); p1 = float(expit(eta-.15+.7*c+.15*x+v))
                    a = int(ua < .5); y = int(uy < (p1 if a else p0))
                    m = s['missing']
                    if s['mechanism']=='MAR': m *= .5+.5*c+.5*a
                    if s['mechanism']=='MAR_H': m *= .5+.5*c+.5*a+.25*(x+1)
                    if s['mechanism']=='MNAR': m *= .5+y
                    rows.append((i,t,x,c,la,p0,p1,a,y if ur>=m else None,y))
                    la, ly = a, y
        people.append(rows)
        ledger.append((40,attended,available,int(dropped)))
    return (people,latent,ledger) if audit else people


def design(r, a):
    x,c,h=r[2],r[3],r[4]
    return [1,a,c,a*c,x,a*x,h]


def quadrature(order):
    z,w=hermgauss(order); z=z*np.sqrt(2); w=w/np.sqrt(np.pi)
    return np.array([(a,b) for a in z for b in z]), np.log(np.outer(w,w).ravel())


def arrays(rows):
    rr=[r for r in rows if r[8] is not None]
    return np.array([design(r,r[7]) for r in rr]).reshape(-1,7), np.array([r[8] for r in rr])


def objective_for(people, order=7):
    """Marginal likelihood; independent Gaussian intercept and slope.
    Tiny fixed-effect ridge, bounded SDs; quadrature approximation, not MCMC.
    """
    z,lw=quadrature(order)
    data=[arrays(p) for p in people]; data=[(X,y) for X,y in data if len(y)]
    if not data: raise ValueError('no observations')
    # padded vectorized participant likelihood; mask excludes padding
    n=len(data); t=max(len(y) for X,y in data)
    X=np.zeros((n,t,7)); Y=np.zeros((n,t)); M=np.zeros((n,t))
    for i,(x,y) in enumerate(data):
        X[i,:len(y)]=x;Y[i,:len(y)]=y;M[i,:len(y)]=1
    def objective(b):
        sd=np.exp(b[7:]); re=z*sd
        eta=(X@b[:7])[...,None]+re[:,0]+X[...,1,None]*re[:,1]
        lp=((Y[...,None]*eta-np.logaddexp(0,eta))*M[...,None]).sum(1)+lw
        ll=logsumexp(lp,axis=1); post=np.exp(lp-ll[:,None])
        residual=(Y[...,None]-expit(eta))*M[...,None]*post[:,None,:]
        g=np.r_[np.einsum('ntk,nt->k',X,residual.sum(2)),
                np.sum(residual*re[:,0]),np.sum(residual*X[...,1,None]*re[:,1])]
        return -ll.sum()+.005*np.dot(b[:7],b[:7]), -g+np.r_[.01*b[:7],0,0]
    return objective


def fit(people, order=7, sd_min=.05, details=False):
    objective=objective_for(people,order)
    init=np.r_[np.zeros(7),np.log([.4,.4])]
    res=minimize(objective,init,jac=True,method='L-BFGS-B',bounds=[(None,None)]*7+[(np.log(sd_min),np.log(2.5))]*2,options={'maxiter':100,'ftol':1e-8})
    answer=(res.x, bool(res.success), float(res.fun))
    if not details: return answer
    grad=objective(res.x)[1].copy()
    for j in (7,8):
        if res.x[j] <= np.log(sd_min)+1e-6 and grad[j]>0: grad[j]=0
        if res.x[j] >= np.log(2.5)-1e-6 and grad[j]<0: grad[j]=0
    return (*answer,float(np.max(np.abs(grad))))


def posterior(rows,b,z,lw):
    X,y=arrays(rows); re=z*np.exp(b[7:]); eta=(X@b[:7])[:,None]+re[:,0]+X[:,1,None]*re[:,1]
    lp=(y[:,None]*eta-np.logaddexp(0,eta)).sum(0)+lw
    return np.exp(lp-logsumexp(lp))


def risks(r,b,z,w):
    re=z*np.exp(b[7:])
    return [float(w@expit(np.dot(design(r,a),b[:7])+re[:,0]+a*re[:,1])) for a in (0,1)]


def experiment(s,seed,order):
    people=generate(s['n'],s,seed); split=len(people)//2
    train,test=people[:split],people[split:]; b,ok,_=fit(train,order)
    if not ok: return {'converged':0}
    z,lw=quadrature(order); prior=np.exp(lw)
    context,profile=learn([r for p in train for r in p]); base=rules(context,profile)
    rows=[r for p in test for r in p]; late=[r for r in rows if r[1]>=20]
    out={'converged':1,'sd_slope':float(np.exp(b[-1])),'sd_intercept':float(np.exp(b[-2])),
         'sd_slope_error':float(np.exp(b[-1])-s['sd']),
         'boundary':int(any(abs(b[j]-k)<1e-5 for j in (7,8) for k in (np.log(.05),np.log(2.5))))}
    if not late: return out
    posts={p[0][0]:posterior([r for r in p if r[1]<20],b,z,lw) for p in test if p}
    # Prediction and decision use only training people and first session of test people.
    pred={}; decisions={}; changes=[]; errs=[]; brier=[]; stability=[]; calibrated=[]
    for person in test:
        early=[r for r in person if r[1]<20]; later=[r for r in person if r[1]>=20]
        if not early or not later: continue
        w1=posterior(early,b,z,lw); w2=posterior(later,b,z,lw)
        # Retrospective stability at common profile/context/history, not OPE.
        for c in (0,1):
            probe=(0,0,person[0][2],c,0.)
            stability.append(float((np.diff(risks(probe,b,z,w1))[0]>0)==(np.diff(risks(probe,b,z,w2))[0]>0)))
    for r in late:
        p0,p1=risks(r,b,z,posts[r[0]]); q0,q1=risks(r,b,z,prior)
        key=r[:2]; pred[key]=[p0,p1]; decisions[key]=float(p1>p0)
        changes.append(float((p1>p0)!=(q1>q0)))
        errs.append(((p1-p0)-(r[6]-r[5]))**2)
        if r[8] is not None:
            brier.append((pred[key][r[7]]-r[8])**2); calibrated.append(pred[key][r[7]]-r[8])
    out.update(delta_rmse=float(np.sqrt(np.mean(errs))),decision_change=float(np.mean(changes)),
               brier_observed=float(np.mean(brier)) if brier else None,
               calibration_observed=float(np.mean(calibrated)) if calibrated else None,
               stability_two_sessions=float(np.mean(stability)) if stability else None,
               stability_n=len(stability)//2,
               true_delta_sd=float(np.std([r[6]-r[5] for r in late])),
               late_availability=len(late)/(20*len(test)))
    policies={k:base[k] for k in ('pause','action','random','context','personal')}
    policies['hier_new']=lambda r: float(np.diff(risks(r,b,z,prior))[0]>0)
    policies['hier_within']=lambda r: decisions[r[:2]]
    for k,policy in policies.items():
        ev=evaluate(late,policy)
        for metric in ('reference_value','ope','ess','supported'):
            out[k+'_'+metric]=ev[metric]
    for k in ('pause','action','context','personal','hier_new'):
        for m in ('reference_value','ope'):
            a,c=out['hier_within_'+m],out[k+'_'+m]
            out['gain_'+k+'_'+m]=None if a is None or c is None else a-c
    return out


def scenarios():
    base=dict(n=80,sd=.5,dropout=0.,retention=.5,selection=.2,missing=0.,mechanism='MCAR')
    changes={'zero':{'sd':0},'small':{'sd':.2},'reference':{},'large':{'sd':1.},
             'reset':{'retention':0},'carry':{'retention':1},'drop10':{'dropout':.1},'drop25':{'dropout':.25},
             'mcar':{'missing':.25},'mar':{'missing':.25,'mechanism':'MAR'},'mnar':{'missing':.25,'mechanism':'MNAR'},
             'n40':{'n':40},'n120':{'n':120},'n200':{'n':200},'n400':{'n':400}}
    return {k:dict(base,**v) for k,v in changes.items()}


def summary(values):
    a=[v for v in values if v is not None]; n=len(a)
    if not n:return {'n':0,'mean':None,'mcse':None,'ci95':None}
    mean=st.mean(a); se=st.stdev(a)/n**.5 if n>1 else None
    return {'n':n,'mean':mean,'mcse':se,'ci95':None if se is None else [mean-1.96*se,mean+1.96*se]}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--reps',type=int,default=20);p.add_argument('--order',type=int,default=7)
    p.add_argument('--scenario',action='append',choices=scenarios());p.add_argument('--seed',type=int,default=20261202)
    p.add_argument('--output',type=Path,default=HERE.parent/'results'/'t05.json');a=p.parse_args()
    if a.reps<2 or a.order<3: p.error('reps >= 2, order >= 3')
    out={'manifest':{'seed':a.seed,'reps':a.reps,'order':a.order,'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,
        'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'simulator_sha256':hashlib.sha256((HERE/'simulate.py').read_bytes()).hexdigest()},'cases':{}}
    for i,name in enumerate(scenarios()):
        if a.scenario and name not in a.scenario:continue
        s=scenarios()[name]; runs=[experiment(s,a.seed+100000*i+j,a.order) for j in range(a.reps)]
        keys=sorted(set().union(*(r.keys() for r in runs)))
        out['cases'][name]={'parameters':s,'metrics':{k:summary([r.get(k) for r in runs]) for k in keys}}
        print(name, sum(r['converged'] for r in runs), '/',a.reps,flush=True)
    a.output.parent.mkdir(exist_ok=True,parents=True);a.output.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':main()
