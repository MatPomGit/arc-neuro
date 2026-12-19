"""Screen N/trial designs, then independently calibrate and validate finalists.

Synthetic data only. Reuses the unchanged E1.19 generator and VB-GLMM.
"""
import argparse
import json
import sqlite3
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from math import ceil
from pathlib import Path

import glmm_e119_sensitivity as model

np = model.np
PROJECTS = model.PROJECTS
EFFECTS = (.2, .3, .4)
LOSSES = (0., .15)


def fit(task):
    project, n, trials, loss, beta, stage, phase, b, seed = task
    # Stage/phase/effect/loss/trial dimensions make streams disjoint.
    # Null streams have beta=0 and are reused across alternatives.
    derived = int(np.random.SeedSequence(
        [seed, trials, round(loss*100), round(beta*100), stage, phase]
    ).generate_state(1, dtype=np.uint64)[0])
    # Each worker runs tasks sequentially. Reuse the archived generator without
    # changing its source or its original scenario table on disk.
    model.SCENARIOS = {"design": (beta, .7, .4, trials, loss, .03)}
    return model.replicate((project, n, "design", int(beta != 0), b, derived))


def get_fits(db, pool, config, project, n, trials, loss, beta, stage, phase, B, seed):
    prefix = (config, project, n, trials, loss, beta, stage, phase)
    where = ("config=? AND project=? AND n=? AND trials=? AND loss=? "
             "AND beta=? AND stage=? AND phase=?")
    done = {r[0] for r in db.execute("SELECT b FROM fits WHERE "+where, prefix)}
    tasks = ((project,n,trials,loss,beta,stage,phase,b,seed)
             for b in range(B) if b not in done)
    batch = []
    for row in pool.map(fit, tasks, chunksize=4):
        batch.append((*prefix,*row))
        if len(batch) >= 64:
            db.executemany("INSERT INTO fits VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",batch)
            db.commit()
            batch.clear()
    if batch:
        db.executemany("INSERT INTO fits VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",batch)
        db.commit()
    rows = db.execute("SELECT est,z,error FROM fits WHERE "+where+
                      " AND b<? ORDER BY b",(*prefix,B)).fetchall()
    if len(rows) != B:
        raise RuntimeError("incomplete checkpoint")
    return rows


def assess(db,pool,key,project,n,trials,stage,B,seed):
    def run(loss,beta,phase):
        return get_fits(db,pool,key,project,n,trials,loss,beta,stage,phase,B,seed)
    # Calibration and validation use independent samples.
    calibration = run(0.,0.,0)
    good = [abs(z) for _,z,error in calibration if error is None]
    failures = B-len(good)
    row = {"project":project,"n":n,"trials":trials,"B":B,
           "recruitment":20*ceil(n/.85/20),"analysable_trials":n*trials,
           "scheduled_trials":20*ceil(n/.85/20)*trials,
           "calibration_failures":failures,"threshold":None,"conditions":[]}
    if not good:
        return row
    threshold = float(np.quantile(good,.95,method="higher"))
    row["threshold"] = threshold
    for loss in LOSSES if stage == 1 else (0.,):
        alpha = model.summarize(run(loss,0.,1),threshold,B,True)
        for beta in EFFECTS:
            power = model.summarize(run(loss,beta,2),threshold,B,False)
            passed = (stage == 1 and B >= 10000 and failures == 0
                      and alpha["failures"] == power["failures"] == 0
                      and alpha["ci"][0] >= .04 and alpha["ci"][1] <= .06
                      and power["ci"][0] >= .8)
            row["conditions"].append({"loss":loss,"beta":beta,"alpha":alpha,
                                      "power":power,"qualified":passed})
    return row


def provisional(row,beta):
    return next((x for x in row["conditions"] if x["beta"]==beta and x["loss"]==0),None)


def shortlist(rows):
    selected = set()
    for beta in EFFECTS:
        available = [(r,provisional(r,beta)) for r in rows]
        available = [(r,c) for r,c in available if c is not None]
        good = [(r,c) for r,c in available if r["calibration_failures"]==0
                and c["alpha"]["failures"]==c["power"]["failures"]==0
                and .02<=c["alpha"]["rate"]<=.08 and c["power"]["rate"]>=.8]
        if good:
            # Two explicit competing objectives: fewer people / fewer trials.
            for order in (lambda r:(r["n"],r["trials"]),
                          lambda r:(r["scheduled_trials"],r["n"])):
                r,_ = min(good,key=lambda rc:order(rc[0]))
                selected.add((r["n"],r["trials"]))
        elif available:
            # Report a fallback for verification, never call it qualified.
            r,_ = min(available,key=lambda rc:(-rc[1]["power"]["rate"],
                                                rc[0]["scheduled_trials"],rc[0]["n"]))
            selected.add((r["n"],r["trials"]))
    return sorted(selected)


def frontier(rows,beta):
    good = []
    for r in rows:
        eligible = [c for c in r["conditions"] if c["beta"]==beta]
        if len(eligible)==len(LOSSES) and all(c["qualified"] for c in eligible):
            good.append(r)
    return [{"n":r["n"],"trials":r["trials"],"recruitment":r["recruitment"],
             "pilot":20,"scheduled_trials":r["scheduled_trials"],
             "worst_power_lower":min(c["power"]["ci"][0] for c in r["conditions"]
                                     if c["beta"]==beta)}
            for r in good if not any(s["n"]<=r["n"] and s["trials"]<=r["trials"]
                                     and (s["n"]<r["n"] or s["trials"]<r["trials"])
                                     for s in good)]


def portfolio_frontier(projects,beta,budget):
    if not projects or any(not p["complete"] for p in projects.values()):
        return []
    choices = [p["frontiers"].get(str(beta),[]) for p in projects.values()]
    feasible = []
    for combination in product(*choices):
        people = sum(r["recruitment"]+r["pilot"] for r in combination)
        workload = sum(r["scheduled_trials"] for r in combination)
        if people <= budget:
            feasible.append({"total_people_including_pilots":people,
                             "scheduled_main_trials":workload,
                             "designs":dict(zip(projects,combination))})
    return [r for r in feasible if not any(
        s["total_people_including_pilots"]<=r["total_people_including_pilots"]
        and s["scheduled_main_trials"]<=r["scheduled_main_trials"]
        and (s["total_people_including_pilots"]<r["total_people_including_pilots"]
             or s["scheduled_main_trials"]<r["scheduled_main_trials"])
        for s in feasible)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--projects",nargs="+",choices=PROJECTS,default=list(PROJECTS))
    parser.add_argument("--grid",nargs="+",type=int)
    parser.add_argument("--trials",nargs="+",type=int,default=[20,40])
    parser.add_argument("--screen",type=int,default=200)
    parser.add_argument("--validate",type=int,default=10000)
    parser.add_argument("--screen-only",action="store_true")
    parser.add_argument("--budget",type=int,default=600,help="Recruitment cap including separate pilots")
    parser.add_argument("--workers",type=int,default=8)
    parser.add_argument("--seed",type=int,default=20261220)
    parser.add_argument("--db",type=Path,default=Path("optimize_e121.sqlite"))
    parser.add_argument("--out",type=Path,default=Path("optimize_e121.json"))
    a=parser.parse_args()
    if (a.budget<1 or a.workers<1 or a.screen<2 or a.validate<2 or a.seed<0
        or a.seed in (20261218,20261219)
        or any(n<4 or n%2 for n in a.grid or [])
        or any(t<4 or t%4 for t in a.trials)):
        parser.error("Require new nonnegative seed, even N >= 4, trials divisible by 4, and B >= 2")
    path=Path(__file__).parent
    config={"code":model.digest(__file__),
            "generator":model.digest(path/"glmm_e119_sensitivity.py"),
            "baseline":model.digest(path/"glmm_e118.py"),"seed":a.seed,
            "numpy":np.__version__,"scipy":model.scipy.__version__,
            "statsmodels":model.statsmodels.__version__}
    key=json.dumps(config,sort_keys=True)
    output={"config":config,"screen_B":a.screen,"validate_B":a.validate,"screen_only":a.screen_only,
            "budget":a.budget,"projects":{},"portfolio":{}}
    def save():
        temp=a.out.with_suffix(a.out.suffix+".tmp")
        temp.write_text(json.dumps(output,indent=2)+"\n")
        temp.replace(a.out)
    with sqlite3.connect(a.db) as db, ProcessPoolExecutor(max_workers=a.workers) as pool:
        db.execute("""CREATE TABLE IF NOT EXISTS fits
            (config TEXT,project TEXT,n INTEGER,trials INTEGER,loss REAL,beta REAL,
            stage INTEGER,phase INTEGER,b INTEGER,est REAL,z REAL,error TEXT,
            PRIMARY KEY(config,project,n,trials,loss,beta,stage,phase,b))""")
        db.commit()
        # Clearly distinguish full planned grid and incomplete output.
        for p in dict.fromkeys(a.projects):
            grid=a.grid or ([60,80,100,120,160,200,240] if p==PROJECTS[3]
                            else [40,60,80,100,120,160,200])
            designs=list(product(sorted(set(grid)),sorted(set(a.trials))))
            result={"designs":designs,"screen":[],"shortlist":[],"validation":[],
                    "frontiers":{},"complete":False}
            output["projects"][p]=result
            for n,t in designs:
                r=assess(db,pool,key,p,n,t,0,a.screen,a.seed)
                result["screen"].append(r)
                save()
                print(p,"screen",n,t,[c["power"]["rate"] for c in r["conditions"]],flush=True)
            result["shortlist"]=shortlist(result["screen"])
            save()
            if not a.screen_only:
                for n,t in result["shortlist"]:
                    r=assess(db,pool,key,p,n,t,1,a.validate,a.seed)
                    result["validation"].append(r)
                    save()
                    print(p,"validate",n,t,[(c["beta"],c["loss"],c["power"]["rate"],
                            c["qualified"]) for c in r["conditions"]],flush=True)
                result["frontiers"]={str(beta):frontier(result["validation"],beta)
                                     for beta in EFFECTS}
            result["complete"]=True
            save()
        if not a.screen_only:
            output["portfolio"]={str(beta):portfolio_frontier(output["projects"],beta,a.budget)
                                 for beta in EFFECTS}
            save()


if __name__=="__main__":
    main()
