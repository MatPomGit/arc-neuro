"""Paired sensitivity to quadrature and lower SD bound, same synthetic samples."""
import argparse
import csv
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import heterogeneity as h
import heterogeneity_review as r

SETTINGS=((7,.05),(11,.05),(15,.05),(11,.005))


def check(task):
    name,seed=task;s=r.cases()[name];people=h.generate(s['n'],s,seed);split=len(people)//2
    train,test=people[:split],people[split:];late=[x for p in test for x in p if x[1]>=20]
    results=[];predictions=[]
    for order,bound in SETTINGS:
        b,ok,obj,grad=h.fit(train,order,bound,True);z,lw=h.quadrature(order)
        posts={p[0][0]:h.posterior([x for x in p if x[1]<20],b,z,lw) for p in test if p}
        pred=np.array([h.risks(x,b,z,posts[x[0]]) for x in late]);predictions.append(pred)
        d=pred[:,1]>pred[:,0];pop=np.array([np.diff(h.risks(x,b,z,np.exp(lw)))[0]>0 for x in late])
        gain=float(np.mean((d.astype(float)-pop.astype(float))*np.array([x[6]-x[5] for x in late])))
        results.append([name,seed,order,bound,int(ok),obj,grad,float(np.exp(b[-1])),float(np.exp(b[-2])),gain])
    ref=predictions[2]
    for row,pred in zip(results,predictions):
        row.extend([float(np.max(np.abs(pred-ref))),float(np.mean((pred[:,1]>pred[:,0])!=(ref[:,1]>ref[:,0])))])
    return results


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--reps',type=int,default=5);p.add_argument('--workers',type=int,default=1);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if a.reps<1 or a.workers<1:p.error('positive reps and workers required')
    tasks=[(name,20261203+100000*i+j) for i,name in enumerate(('zero','small','reference','large')) for j in range(a.reps)]
    with ProcessPoolExecutor(max_workers=a.workers) as pool: rows=[row for block in pool.map(check,tasks) for row in block]
    a.output.parent.mkdir(exist_ok=True,parents=True)
    with a.output.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['scenario','seed','order','sd_min','converged','objective','gradient','sd_slope','sd_intercept','gain_hier_new_reference_value','max_risk_diff_vs_order15','decision_disagreement_vs_order15']);w.writerows(rows)
    print(len(rows),sum(row[4] for row in rows))

if __name__=='__main__':main()
