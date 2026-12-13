import json,time,platform
import numpy as np
import scipy
import dense_reference as old
import h1_glmm as new
rows=[]
for n in (40,80,160,320):
 a,p,c=new.design(n); rng=np.random.default_rng(20261213+n); beta=np.array([.8,.5,.4,-.3]); sd=np.array([.8,.5,.3]); y=new.simulate(rng,a,p,c,beta,sd,np.linspace(-.7,.7,8)); y[rng.random(y.shape)<.1]=np.nan
 for slope in (True,False):
  theta=np.r_[beta,np.log(sd if slope else sd[:2])]; vals=[]; timings=[]
  for mod in (old,new):
   obj=mod.problem(y,a,p,c,slope); times=[]
   for _ in range(3):
    start=time.perf_counter(); v,g=obj(theta); times.append(time.perf_counter()-start)
   vv,mode=obj(theta,details=True); vals.append((v,g,mode)); timings.append(float(np.median(times)))
  rows.append(dict(n=n,slope=slope,dense_s=timings[0],block_s=timings[1],speedup=timings[0]/timings[1],nll_diff=abs(vals[0][0]-vals[1][0]),gradient_diff=float(np.max(abs(vals[0][1]-vals[1][1]))),mode_diff=float(np.max(abs(vals[0][2]-vals[1][2])))))
  print(rows[-1],flush=True)
 start=time.perf_counter(); f=new.fit(y,a,p,c); t=time.perf_counter()-start
 rows[-2].update(block_fit_s=t,block_rd=f.rd,block_sd=f.sd.tolist())
 if n<=80:
  start=time.perf_counter(); f0=old.fit(y,a,p,c); t0=time.perf_counter()-start
  rows[-2].update(dense_fit_s=t0,dense_rd=f0.rd,dense_sd=f0.sd.tolist(),fit_rd_diff=abs(f0.rd-f.rd),fit_speedup=t0/t)
 print('fit',n,t,flush=True)
 json.dump(dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,rows=rows),open('profile_results.json','w'),indent=2)
