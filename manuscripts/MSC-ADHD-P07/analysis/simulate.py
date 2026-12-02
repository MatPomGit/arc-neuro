"""Synthetic MRT simulator, MSC-ADHD-P07 T03. No empirical data or clinical claims."""
import argparse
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
            elif m and s['mechanism'] == 'MNAR':
                m = clip(m * (.5 + y))
            observed = ur >= m
            rows.append(row + (a, y if observed else None, y))
            last_a, last_y = a, y
        people.append(rows)
    return people


def counts(people):
    """Per participant counts (allocated, observed, successes), keyed by C,A."""
    out = []
    for person in people:
        cts = [[0, 0, 0] for _ in range(4)]
        for _, _, _, c, _, _, _, a, y, _ in person:
            v = cts[2*c+a]
            v[0] += 1
            if y is not None:
                v[1] += 1
                v[2] += y
        out.append(tuple(tuple(v) for v in cts))
    return out


def estimate(cts, weights=None):
    """Ratio HT; q re-estimated by C,A (saturated MAR model) every call."""
    weights = [1]*len(cts) if weights is None else weights
    z = [[0, 0, 0] for _ in range(4)]
    for person, w in zip(cts, weights):
        if w:
            for k, v in enumerate(person):
                for j in range(3):
                    z[k][j] += w*v[j]
    if any(n == 0 or obs == 0 for n, obs, _ in z):
        return None
    ds, lo, hi = [], [], []
    for c in (0, 1):
        n0,o0,y0 = z[2*c]
        n1,o1,y1 = z[2*c+1]
        den = n0+n1
        ds.append(2*(y1*n1/o1-y0*n0/o0)/den)
        lo.append(2*(y1-y0-(n0-o0))/den)
        hi.append(2*(y1+n1-o1-y0)/den)
    return (ds[1]-ds[0], ds[1], lo[1]-hi[0], hi[1]-lo[0])


def quantile(v, p):
    v = sorted(v)
    k = (len(v)-1)*p
    j = int(k)
    return v[j] + (v[min(j+1,len(v)-1)]-v[j])*(k-j)


def inference(people, b, seed):
    cts = counts(people)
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


def evaluate(rows, policy):
    """Holdout instantaneous OPE; estimated q by C,A on evaluation only."""
    if not rows:
        return None
    cells = counts([rows])[0]
    val = actual = 0.
    for r in rows:
        c,a,y = r[3],r[7],r[8]
        p = policy(r)
        actual += (1-p)*r[5]+p*r[6]
        # Require observed support for any action with positive policy mass.
        for k,mass in ((0,1-p),(1,p)):
            if mass and cells[2*c+k][1] == 0:
                return None
        if y is not None:
            n,o,_ = cells[2*c+a]
            val += 2*(p if a else 1-p)*y*n/o
    return val/len(rows),actual/len(rows)


def policy_experiment(people, n, t, s, seed):
    split = len(people)//2
    train = [r for p in people[:split] for r in p]
    test = [r for p in people[split:] for r in p]
    context, personal = learn(train)
    policies = rules(context,personal)
    output = {}
    for name,policy in policies.items():
        ev = evaluate(test,policy)
        rollout = generate(n,t,s,seed,policy)
        flat = [r for p in rollout for r in p]
        successes = sum(r[-1] for r in flat)
        output[name] = {'ope': None if ev is None or name=='oracle' else ev[0],
                        'reference_value': None if ev is None else ev[1],
                        'rollout_per_scheduled': successes/(n*t),
                        'rollout_per_available': successes/len(flat) if flat else None,
                        'availability':len(flat)/(n*t)}
    # Within-person chronologically held-out blocks; train population prior only on other people.
    within = []
    for person in people[split:]:
        early = [r for r in person if r[1]<t//2]
        late = [r for r in person if r[1]>=t//2]
        individual = defaultdict(lambda:[0,0])
        for r in early:
            if r[8] is not None:
                v=individual[r[3],r[7]]; v[0]+=r[8]; v[1]+=1
        def rule(r):
            c,x=r[3],r[2]
            v=[(individual[c,a][0]+8*personal[x,c,a])/(individual[c,a][1]+8) for a in (0,1)]
            return float(v[1]>v[0])
        within.extend((r,rule(r)) for r in late)
    decisions={(r[0],r[1]):p for r,p in within}
    ev=evaluate([r for r,_ in within],lambda r:decisions[r[0],r[1]])
    output['within_person']={'ope': None if ev is None else ev[0], 'reference_value': None if ev is None else ev[1]}
    return output


def summarize(values, total):
    vals=[v for v in values if v is not None]
    return {'mean':st.mean(vals) if vals else None,
            'mcse':st.stdev(vals)/math.sqrt(len(vals)) if len(vals)>1 else None,
            'n_valid':len(vals),'n_total':total}


def run_case(case, mode, seed):
    n,t=case['n'],case['t']
    ref,ref_mcse=truth(person for start in range(0,mode['reference_n'],500)
                       for person in generate(min(500,mode['reference_n']-start),t,case,seed+100000000+start))
    metrics=defaultdict(list)
    for rep in range(mode['reps']):
        key=seed+10000+rep*3
        people=generate(n,t,case,key)
        est,ci,fail=inference(people,mode['bootstrap'],key+1)
        flat=[r for p in people for r in p]
        metrics['missing_rate'].append(sum(r[8] is None for r in flat)/len(flat) if flat else None)
        metrics['availability_rate'].append(len(flat)/(n*t))
        metrics['estimable'].append(int(est is not None)); metrics['ci_valid'].append(int(ci is not None)); metrics['bootstrap_fail'].append(fail)
        metrics['h1_reject_unconditional'].append(int(ci is not None and min(c[0] for c in ci)>0))
        for k,name in enumerate(('theta','delta1')):
            metrics[name+'_bias'].append(None if est is None else est[k]-ref[k])
            metrics[name+'_coverage'].append(None if ci is None else int(ci[k][0]<=ref[k]<=ci[k][1]))
        metrics['theta_bounds_contains_reference'].append(None if est is None else int(est[2]<=ref[0]<=est[3]))
        policies=policy_experiment(people,n,t,case,key+2)
        for name,vals in policies.items():
            for k,v in vals.items():
                metrics[name+'_'+k].append(v)
            for k in ('ope','rollout_per_scheduled'):
                v,base=vals.get(k),policies['pause'].get(k)
                metrics[name+'_'+k+'_vs_pause'].append(None if v is None or base is None or name=='within_person' else v-base)
    return {'scenario':case,'truth':dict(zip(('theta','delta1'),ref)), 'truth_mcse':dict(zip(('theta','delta1'),ref_mcse)),
            'metrics':{k:summarize(v,mode['reps']) for k,v in sorted(metrics.items())}}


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
    args=parser.parse_args(); cfg=json.loads(args.config.read_text(encoding='utf-8')); mode=dict(cfg['modes'][args.mode])
    for k in ('reps','bootstrap','reference_n'):
        v=getattr(args,k)
        if v is not None: mode[k]=v
    if mode['reps']<1 or mode['bootstrap']<20 or mode['reference_n']<2: parser.error('Invalid replication counts')
    cases=[(i,s) for i,s in enumerate(cfg['scenarios']) if not args.scenario or s['name'] in args.scenario]
    if not cases or (args.scenario and set(args.scenario)!={s['name'] for _,s in cases}): parser.error('Unknown scenario')
    result={'synthetic_only':True,'mode':mode,'seed':cfg['seed'],'cases':[run_case(s,mode,cfg['seed']+i*1000000) for i,s in cases]}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    with args.output.with_suffix('.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['scenario','metric','mean','mcse','n_valid','n_total'])
        for c in result['cases']:
            for k,v in c['metrics'].items(): w.writerow([c['scenario']['name'],k,v['mean'],v['mcse'],v['n_valid'],v['n_total']])
    chart(result['cases'],args.output.with_suffix('.svg'))
    print(f"Synthetic scenarios: {len(cases)}; replications per scenario: {mode['reps']}; output: {args.output}")


if __name__=='__main__':
    main()
