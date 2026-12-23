"""Prospective synthetic planning only. No human data or fixed N."""
import csv
from pathlib import Path
import numpy as np
from scipy.special import ndtr, ndtri
from scipy.stats import t
SEED = 16051223
REPS = 5000
def simulate(n,rho,missing,df,dy,seed):
    rng=np.random.default_rng(seed)
    arms=[]
    for arm in (0,1):
        u=rng.normal(size=(REPS,n))
        v=rho*u+np.sqrt(1-rho*rho)*rng.normal(size=u.shape)
        # R mean 5-df, W mean 5; score in {1,5,9}; mass at 5 = .35.
        low=.325+((1-arm)*df)/8
        score=np.where(ndtr(u)<low,1,np.where(ndtr(u)<low+.35,5,9))
        # R risk .45, W risk .45+dy. Larger latent v implies success.
        y=(v>ndtri(1-(.45+arm*dy))).astype(float)
        # same participant-level MCAR mask; endpoints may differ in practice.
        keep=rng.random(u.shape)>=missing
        count=keep.sum(axis=1)
        means=[]; vars=[]
        for x in (score,y):
            mean=(x*keep).sum(axis=1)/count
            var=(((x-mean[:,None])**2)*keep).sum(axis=1)/(count-1)
            means.append(mean); vars.append(var)
        arms.append((count,np.array(means),np.array(vars)))
    nr,mr,vr=arms[0]; nw,mw,vw=arms[1]
    ar=vr/nr; aw=vw/nw
    se2=ar+aw
    dof=se2**2/(ar**2/(nr-1)+aw**2/(nw-1))
    reject=(mw-mr)/np.sqrt(se2)>t.ppf(.95,dof)
    joint=reject.all(axis=0).mean()
    return reject[0].mean(),reject[1].mean(),joint
def rows():
    for n in (180,220,260):
      for rho in (-.6,0,.6):
       for miss in (.1,.2):
        for df,dy in ((1,.15),(0,.15),(1,0),(0,0)):
          p,q,j=simulate(n,rho,miss,df,dy,SEED+int(n*1000+(rho+1)*100+miss*100+df*10+dy*100))
          assert max(0,p+q-1)-1e-12<=j<=min(p,q)+1e-12
          yield n,rho,miss,df,dy,p,q,j
if __name__=='__main__':
    with Path(__file__).with_name('iut_planning.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['n_per_arm','latent_rho','mcar','delta_frustration','delta_recovery','power_h1','power_h2','joint_rejection']);w.writerows(rows())
