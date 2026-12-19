from pathlib import Path
import json
from scipy.stats import binomtest
from math import ceil
rows=[]
for line in Path('sensitivity_e119_console.txt').read_text().splitlines():
    p,s,n,a,b=line.split()
    n=int(n); a=float(a); b=float(b)
    def rate(x):
        k=round(x*10000); ci=binomtest(k,10000).proportion_ci()
        return dict(rate=x, count_for_rate=k, ci=[ci.low,ci.high])
    ac,pc=rate(a),rate(b)
    aok=ac['ci'][0]>=.04 and ac['ci'][1]<=.06
    pok=pc['ci'][0]>=.8
    rows.append(dict(project=p,scenario=s,n=n,B_per_phase=10000,alpha=ac,power=pc,alpha_ci_pass=aok,power_ci_pass=pok,rate_criteria_pass=aok and pok,fit_failures=None,qualified=None))
assert len(rows)==37 and len({(r['project'],r['scenario']) for r in rows})==37
for r in rows:
    print(r['project'],r['scenario'],f"{r['alpha']['rate']:.4f} [{r['alpha']['ci'][0]:.4f},{r['alpha']['ci'][1]:.4f}]",
          f"{r['power']['rate']:.4f} [{r['power']['ci'][0]:.4f},{r['power']['ci'][1]:.4f}]",r['rate_criteria_pass'])
print('Total rate pass:',sum(r['rate_criteria_pass'] for r in rows),'alpha pass:',sum(r['alpha_ci_pass'] for r in rows),'power pass:',sum(r['power_ci_pass'] for r in rows))
Path('sensitivity_e119_console.json').write_text(json.dumps({'provenance':'Author-supplied terminal output, 2026-12-19; reconstructed exact binomial CIs from reported bounded rates. Raw sensitivity.json and SQLite not provided; failures, fit estimates, runtime hash and final qualified flags not independently verified.', 'command':'python glmm_e119_sensitivity.py --workers 16 --replications 10000 --db sensitivity.sqlite --out sensitivity.json','results':rows},indent=2)+'\n')
