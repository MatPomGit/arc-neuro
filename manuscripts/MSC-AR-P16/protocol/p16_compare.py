import numpy as np
from scipy.special import ndtr, ndtri
from scipy.stats import t, norm
import json
n=220; reps=5000; rho=0; missing=.1; df=1; dy=.15
seed=16051223+int(n*1000+(rho+1)*100+missing*100+df*10+dy*100)
rng=np.random.default_rng(seed); arms=[]
for arm in (0,1):
 u=rng.normal(size=(reps,n)); v=rho*u+np.sqrt(1-rho*rho)*rng.normal(size=u.shape)
 low=.325+(1-arm)*df/8
 score=np.where(ndtr(u)<low,1,np.where(ndtr(u)<low+.35,5,9))
 y=(v>ndtri(1-(.45+arm*dy))).astype(float)
 keep=rng.random(u.shape)>=missing; count=keep.sum(axis=1); means=[]; vars=[]
 for x in (score,y):
  mean=(x*keep).sum(axis=1)/count; var=(((x-mean[:,None])**2)*keep).sum(axis=1)/(count-1); means.append(mean); vars.append(var)
 arms.append((count,np.array(means),np.array(vars)))
nr,mr,vr=arms[0]; nw,mw,vw=arms[1]; ar=vr/nr; aw=vw/nw; se2=ar+aw; dof=se2**2/(ar**2/(nr-1)+aw**2/(nw-1)); reject=(mw-mr)/np.sqrt(se2)>t.ppf(.95,dof)
p=(mr[1]*nr+mw[1]*nw)/(nr+nw); score=(mw[1]-mr[1])/np.sqrt(p*(1-p)*(1/nr+1/nw))>norm.ppf(.95)
assert np.isfinite(dof).all() and ((p>0)&(p<1)).all()
print(json.dumps(dict(seed=seed,reps=reps,h1=int(reject[0].sum()),welch=int(reject[1].sum()),score=int(score.sum()),joint_welch=int(reject.all(axis=0).sum()),joint_score=int((reject[0]&score).sum()),discordant=int((reject[1]!=score).sum()),numpy=np.__version__),indent=2))
