"""Synthetic MRT simulator, MSC-ADHD-P07 T03. No empirical data or clinical claims."""
import argparse
import hashlib
import platform
import time
import csv
import json
import math
import random
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
CONFIG = HERE / 'config.json'
POLICIES = ('pause', 'action', 'random', 'context', 'personal', 'oracle')


def clip(x):
    return min(.98, max(.02, x))


def generate(n, tmax, s, seed, policy=None):
    """Fixed scheduled opportunities; random draws independent of policy path."""
    rng = random.Random(seed)
    people = []
    for i in range(n):
        x = rng.choice((-1, 1))
        u = rng.uniform(-1, 1)
        last_a = last_y = 0
        rows = []
        for t in range(tmax):
            ui, uc, ua, uy, ur = [rng.random() for _ in range(5)]
            available = ui < clip(.80 + s['selection'] * (last_y - .5))
            c = int(uc < clip(.5 + s['selection'] * (last_a - .5)))
            if not available:
                continue
            p0 = clip(.46 + .08*x + .07*u + .06*c + s['carryover']*(last_a-.5))
            delta = s['d0'] + (s['d1']-s['d0'])*c + s['heterogeneity']*(x+u)/2
            p1 = clip(p0 + delta)
            row = (i, t, x, c, last_a, p0, p1)
            prob = .5 if policy is None else policy(row)
            a = int(ua < prob)
            y = int(uy < (p1 if a else p0))
            m = s['missing']
            if m and s['mechanism'] == 'MAR':
                m = clip(m * (.5 + .5*c + .5*a))
            elif m and s['mechanism'] == 'MAR_H':
                m = clip(m * (.5 + .5*c + .5*a + .25*(x+1)))
            elif m and s['mechanism'] == 'MNAR':
                m = clip(m * (.5 + y))
            observed = ur >= m
            rows.append(row + (a, y if observed else None, y))
            last_a, last_y = a, y
        people.append(rows)
    return people


def counts(people, by_profile=False):
    """Per participant counts (allocated, observed, successes), keyed by C,A."""
    out = []
    for person in people:
        cts = [[0, 0, 0] for _ in range(8 if by_profile else 4)]
        for _, _, x, c, _, _, _, a, y, _ in person:
            v = cts[2*c+a + (4*int(x==1) if by_profile else 0)]
            v[0] += 1
            if y is not None:
                v[1] += 1
                v[2] += y
        out.append(tuple(tuple(v) for v in cts))
    return out


def aggregate(cts, weights=None):
    weights = [1]*len(cts) if weights is None else weights
    z = [[0,0,0] for _ in range(len(cts[0]))] if cts else [[0,0,0] for _ in range(4)]
    for person, w in zip(cts, weights):
        for k, v in enumerate(person):
            for j in range(3):
                z[k][j] += w*v[j]
    return z


def bounds(z):
    """Extreme completions: defined even without observed outcomes."""
    lo, hi = [], []
    for c in (0,1):
        arm = [[sum(z[k][j] for k in range(2*c+a,len(z),4)) for j in range(3)] for a in (0,1)]
        (n0,o0,y0),(n1,o1,y1) = arm
        if not n0 or not n1:
            return None
        den=n0+n1
        lo.append(2*(y1-y0-(n0-o0))/den)
        hi.append(2*(y1+n1-o1-y0)/den)
    return lo[1]-hi[0],hi[1]-lo[0]


def estimate(cts, weights=None):
    """Ratio HT; refit saturated q in each bootstrap, optionally including x."""
    z=aggregate(cts,weights)
    if any(n and not o for n,o,_ in z):
        return None
    limits=bounds(z)
    if limits is None:
        return None
    ds=[]
    for c in (0,1):
        arms=[[z[k] for k in range(2*c+a,len(z),4)] for a in (0,1)]
        # No observed support for an arm in an occupied profile/context.
        if len(z)==8 and any((z[k][0]+z[k^1][0]) and not z[k][1] for k in range(2*c, len(z),4)):
            return None
        if len(z)==8 and any((z[k][0]+z[k^1][0]) and not z[k][1] for k in range(2*c+1,len(z),4)):
            return None
        den=sum(n for arm in arms for n,_,_ in arm)
        val=[sum(y*n/o for n,o,y in arm if o) for arm in arms]
        ds.append(2*(val[1]-val[0])/den)
    return ds[1]-ds[0],ds[1],*limits


def quantile(v, p):
    v = sorted(v)
    k = (len(v)-1)*p
    j = int(k)
    return v[j] + (v[min(j+1,len(v)-1)]-v[j])*(k-j)


def inference(people, b, seed, by_profile=False):
    cts = counts(people, by_profile)
    est = estimate(cts)
    if est is None:
        return None, None, 1.0
    rng = random.Random(seed)
    n = len(cts)
    reps = []
    for _ in range(b):
        w = Counter(rng.randrange(n) for _ in range(n))
        e = estimate(cts, [w[i] for i in range(n)])
        if e is not None:
            reps.append(e[:2])
    fail = 1-len(reps)/b
    # Numerical reliability rule, not a clinical threshold.
    if len(reps) < 20 or fail > .05:
        return est, None, fail
    ci = [(quantile([v[k] for v in reps], .025), quantile([v[k] for v in reps], .975)) for k in (0,1)]
    return est, ci, fail


def truth(people):
    """Independent reference under MRT, with cluster ratio MCSE."""
    stats = []
    for person in people:
        z = [0.,0.,0.,0.]
        for row in person:
            c = row[3]
            z[2*c] += row[6]-row[5]
            z[2*c+1] += 1
        stats.append(z)
    den = [st.mean(z[2*c+1] for z in stats) for c in (0,1)]
    if min(den) == 0:
        raise ValueError('Reference stratum empty')
    d = [st.mean(z[2*c] for z in stats)/den[c] for c in (0,1)]
    infl = [(z[2]-d[1]*z[3])/den[1]-(z[0]-d[0]*z[1])/den[0] for z in stats]
    i1 = [(z[2]-d[1]*z[3])/den[1] for z in stats]
    return (d[1]-d[0],d[1]), (st.stdev(infl)/math.sqrt(len(stats)),st.stdev(i1)/math.sqrt(len(stats)))


def learn(rows, prior=8):
    """Partial pooling of observed arm-specific Bernoulli means, by context/x."""
    totals = defaultdict(lambda: [0,0])
    for row in rows:
        x,c,a,y = row[2],row[3],row[7],row[8]
        if y is not None:
            for key in ((c,a),(x,c,a)):
                totals[key][0] += y
                totals[key][1] += 1
    context = {(c,a):(totals[c,a][0]+1)/(totals[c,a][1]+2) for c in (0,1) for a in (0,1)}
    personal = {(x,c,a):(totals[x,c,a][0]+prior*context[c,a])/(totals[x,c,a][1]+prior) for x in (-1,1) for c in (0,1) for a in (0,1)}
    return context,personal


def rules(context, personal):
    return dict(pause=lambda r:0., action=lambda r:1., random=lambda r:.5,
                context=lambda r:float(context[r[3],1]>context[r[3],0]),
                personal=lambda r:float(personal[r[2],r[3],1]>personal[r[2],r[3],0]),
                oracle=lambda r:float(r[6]>r[5]))


def evaluate(rows, policy, by_profile=False):
    """OPE under randomized logging; profile support and weight diagnostics."""
    result=dict(ope=None,reference_value=None,ope_bias=None,ess=None,weight_max=None,
                weight_min_positive=None,matched=0,supported=0,n_eval=len(rows))
    if not rows:
        return result
    cells=counts([rows],by_profile)[0]
    support=counts([rows],True)[0]
    weights=[]; total=actual=0.; unsupported=False
    for r in rows:
        x,c,a,y=r[2],r[3],r[7],r[8]
        p=policy(r)
        actual+=(1-p)*r[5]+p*r[6]
        for k,mass in ((0,1-p),(1,p)):
            if mass and not support[4*int(x==1)+2*c+k][1]:
                unsupported=True
        mass=p if a else 1-p
        if y is not None and mass:
            n,o,_=cells[(4*int(x==1) if by_profile else 0)+2*c+a]
            w=2*mass*n/o
            weights.append(w); total+=w*y
    result['reference_value']=actual/len(rows)
    result['matched']=len(weights)
    if weights:
        result.update(ess=sum(weights)**2/sum(w*w for w in weights),weight_max=max(weights),weight_min_positive=min(weights))
    if not unsupported and weights:
        result.update(ope=total/len(rows),supported=1,ope_bias=total/len(rows)-actual/len(rows))
    return result


def individual_decisions(people, t, personal):
    decisions={}
    for person in people:
        individual=defaultdict(lambda:[0,0])
        for r in person:
            if r[1]<t//2 and r[8] is not None:
                v=individual[r[3],r[7]]; v[0]+=r[8]; v[1]+=1
        for r in person:
            if r[1]>=t//2:
                c,x=r[3],r[2]
                v=[(individual[c,a][0]+8*personal[x,c,a])/(individual[c,a][1]+8) for a in (0,1)]
                decisions[r[0],r[1]]=float(v[1]>v[0])
    return decisions


def policy_experiment(people, n, t, s, seed):
    split=len(people)//2
    train=[r for p in people[:split] for r in p]
    test=[r for p in people[split:] for r in p]
    context,personal=learn(train)
    policies=rules(context,personal)
    by_profile=s['mechanism']=='MAR_H'
    output={}
    for name,policy in policies.items():
        ev=evaluate(test,policy,by_profile)
        if name=='oracle':
            # Latent potential risks are inaccessible to an empirical policy.
            ev={k:(ev[k] if k in ('reference_value','n_eval') else None) for k in ev}
        rollout=generate(n,t,s,seed,policy)
        flat=[r for p in rollout for r in p]
        successes=sum(r[-1] for r in flat)
        output[name]={**ev,'rollout_per_scheduled':successes/(n*t),
                      'rollout_per_available':successes/len(flat) if flat else None,
                      'availability':len(flat)/(n*t)}
    late=[r for r in test if r[1]>=t//2]
    decisions=individual_decisions(people[split:],t,personal)
    output['within_person']=evaluate(late,lambda r:decisions[r[0],r[1]],by_profile)
    for name in ('pause','action','random','context','personal'):
        output['late_'+name]=evaluate(late,policies[name],by_profile)
    return output


def summarize(values, total, proportion=False):
    vals=[v for v in values if v is not None]
    m=len(vals); mean=st.mean(vals) if m else None
    out={'mean':mean,'mcse':st.stdev(vals)/math.sqrt(m) if m>1 else None,'n_valid':m,'n_total':total}
    if proportion and m:
        z=1.959963984540054; den=1+z*z/m
        center=(mean+z*z/(2*m))/den
        half=z*math.sqrt(mean*(1-mean)/m+z*z/(4*m*m))/den
        out.update(wilson_low=max(0.,center-half),wilson_high=min(1.,center+half))
    return out


def run_case(case, mode, seed):
    n,t=case['n'],case['t']
    by_profile=case['mechanism']=='MAR_H'
    ref,ref_mcse=truth(person for start in range(0,mode['reference_n'],500)
                       for person in generate(min(500,mode['reference_n']-start),t,case,seed+100000000+start))
    metrics=defaultdict(list)
    for rep in range(mode['reps']):
        key=seed+10000+rep*3
        people=generate(n,t,case,key)
        est,ci,fail=inference(people,mode['bootstrap'],key+1,by_profile)
        flat=[r for p in people for r in p]
        metrics['missing_rate'].append(sum(r[8] is None for r in flat)/len(flat) if flat else None)
        metrics['availability_rate'].append(len(flat)/(n*t))
        metrics['estimable'].append(int(est is not None)); metrics['ci_valid'].append(int(ci is not None)); metrics['bootstrap_fail'].append(fail)
        metrics['h1_reject_unconditional'].append(int(ci is not None and min(c[0] for c in ci)>0))
        for k,name in enumerate(('theta','delta1')):
            error=None if est is None else est[k]-ref[k]
            metrics[name+'_bias'].append(error)
            metrics[name+'_mse'].append(None if error is None else error**2)
            metrics[name+'_coverage'].append(None if ci is None else int(ci[k][0]<=ref[k]<=ci[k][1]))
        lim=bounds(aggregate(counts(people,by_profile)))
        metrics['theta_bounds_contains_reference'].append(None if lim is None else int(lim[0]<=ref[0]<=lim[1]))
        policies=policy_experiment(people,n,t,case,key+2)
        for name,vals in policies.items():
            for k,v in vals.items():
                metrics[name+'_'+k].append(v)
            base=policies['late_pause' if name=='within_person' or name.startswith('late_') else 'pause']
            for k in ('ope','reference_value','rollout_per_scheduled'):
                v,b=vals.get(k),base.get(k)
                metrics[name+'_'+k+'_vs_pause'].append(None if v is None or b is None else v-b)
        for name in ('pause','action','random','context','personal'):
            for k in ('ope','reference_value'):
                v,b=policies['within_person'][k],policies['late_'+name][k]
                metrics['within_person_'+k+'_vs_'+name].append(None if v is None or b is None else v-b) if name!='pause' else None
    summary={k:summarize(v,mode['reps'],k in ('estimable','ci_valid','h1_reject_unconditional','theta_bounds_contains_reference') or k.endswith(('_coverage','_supported'))) for k,v in sorted(metrics.items())}
    for k in ('theta','delta1'):
        mse=summary[k+'_mse']; mean=mse['mean']; root=math.sqrt(mean) if mean is not None else None
        summary[k+'_rmse']={**mse,'mean':root,'mcse':mse['mcse']/(2*root) if root and mse['mcse'] is not None else None}
    return {'scenario':case,'truth':dict(zip(('theta','delta1'),ref)), 'truth_mcse':dict(zip(('theta','delta1'),ref_mcse)), 'metrics':summary}


def validate_config(cfg):
    if type(cfg.get('seed')) is not int:
        raise ValueError('seed must be an integer')
    names=set()
    if not cfg.get('scenarios'):
        raise ValueError('empty scenarios')
    for c in cfg['scenarios']:
        name=c.get('name')
        if not isinstance(name,str) or not name or name in names:
            raise ValueError('invalid or duplicate scenario name')
        names.add(name)
        if type(c.get('n')) is not int or c['n']<2 or type(c.get('t')) is not int or c['t']<2:
            raise ValueError('n and t must be integers >=2')
        if c.get('mechanism') not in ('MCAR','MAR','MAR_H','MNAR'):
            raise ValueError('unknown missing mechanism')
        for k,lo,hi in [('missing',0,1),('selection',0,1),('heterogeneity',0,1),('carryover',-1,1),('d0',-1,1),('d1',-1,1)]:
            v=c.get(k)
            if type(v) not in (int,float) or not math.isfinite(v) or not lo<=v<=hi or (k=='missing' and v==1):
                raise ValueError('invalid scenario parameter '+k)
    for name in ('test','preliminary','full','custom'):
        validate_mode(cfg['modes'][name])


def validate_mode(mode):
    for k,minimum in [('reps',1),('bootstrap',20),('reference_n',2)]:
        if type(mode.get(k)) is not int or mode[k]<minimum:
            raise ValueError('invalid '+k)


def chart(cases, path):
    """Coverage diagnostic; vector chart with a labelled 0–1 scale."""
    h=72+24*len(cases)
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{h}" viewBox="0 0 720 {h}">',
           '<rect width="100%" height="100%" fill="white"/>',
           '<g font-family="sans-serif" font-size="12" fill="#222">',
           '<text x="12" y="18" font-weight="bold">Synthetic theta: coverage among valid intervals</text>']
    for value in (0,.25,.5,.75,1):
        x=185+460*value
        parts.append(f'<path d="M{x} 30 V{h-30}" stroke="#ddd"/><text x="{x}" y="{h-12}" text-anchor="middle">{value:.2f}</text>')
    parts.append(f'<path d="M622 30 V{h-30}" stroke="#b44" stroke-dasharray="4 3"/>')
    for i,c in enumerate(cases):
        y=42+24*i; v=c['metrics']['theta_coverage']['mean']
        parts.append(f'<text x="12" y="{y+4}">{escape(c["scenario"]["name"])}</text>')
        if v is not None: parts.append(f'<rect x="185" y="{y-6}" width="{460*v}" height="12" fill="#35678e"/>')
        else: parts.append(f'<text x="190" y="{y+4}">NA</text>')
    path.write_text(''.join(parts)+'</g></svg>\n',encoding='utf-8')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,default=CONFIG)
    parser.add_argument('--mode',choices=('test','preliminary','full','custom'),default='test')
    parser.add_argument('--reps',type=int); parser.add_argument('--bootstrap',type=int); parser.add_argument('--reference-n',type=int)
    parser.add_argument('--scenario',action='append'); parser.add_argument('--output',type=Path,default=HERE.parent/'results'/'simulation.json')
    args=parser.parse_args(); raw=args.config.read_bytes(); cfg=json.loads(raw)
    try: validate_config(cfg)
    except (ValueError, KeyError, TypeError) as exc: parser.error(str(exc))
    mode=dict(cfg['modes'][args.mode])
    for k in ('reps','bootstrap','reference_n'):
        v=getattr(args,k)
        if v is not None: mode[k]=v
    try: validate_mode(mode)
    except ValueError as exc: parser.error(str(exc))
    cases=[(i,s) for i,s in enumerate(cfg['scenarios']) if not args.scenario or s['name'] in args.scenario]
    if not cases or (args.scenario and set(args.scenario)!={s['name'] for _,s in cases}): parser.error('Unknown scenario')
    started=time.perf_counter()
    result={'synthetic_only':True,'mode':mode,'seed':cfg['seed'],'manifest':{'python':platform.python_version(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'config_sha256':hashlib.sha256(raw).hexdigest(),'mode_name':args.mode},'cases':[run_case(s,mode,cfg['seed']+i*1000000) for i,s in cases]}
    print(f'Elapsed seconds (not part of reproducible output): {time.perf_counter()-started:.3f}')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    with args.output.with_suffix('.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['scenario','metric','mean','mcse','n_valid','n_total','wilson_low','wilson_high'])
        for c in result['cases']:
            for k,v in c['metrics'].items(): w.writerow([c['scenario']['name'],k,v['mean'],v['mcse'],v['n_valid'],v['n_total'],v.get('wilson_low'),v.get('wilson_high')])
    chart(result['cases'],args.output.with_suffix('.svg'))
    print(f"Synthetic scenarios: {len(cases)}; replications per scenario: {mode['reps']}; output: {args.output}")


if __name__=='__main__':
    main()
