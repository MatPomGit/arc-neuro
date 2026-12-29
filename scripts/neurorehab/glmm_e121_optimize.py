"""Screen N/trial designs, then independently calibrate and validate finalists.

Synthetic data only. Reuses the unchanged E1.19 generator and VB-GLMM.
"""
import argparse
import json
import sqlite3
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from itertools import islice
from itertools import product
from math import ceil
from pathlib import Path

import glmm_e119_sensitivity as model

np = model.np
PROJECTS = model.PROJECTS
EFFECTS = (.2, .3, .4)
LOSSES = (0., .15)
# Only scheduling/checkpoint transport changed. These are exact LF and CRLF
# hashes of the previous E1.21 code and its two unchanged model sources.
LEGACY_CODE = ("30a911f4b405cd05288590c2273cdf36b64b5bd1de263ee93a35cec411a9485c",
               "4169b45254ac1fd28f3451bbdd4b949d1f0b7437e59f17a0a833e95dbe219b44")
LEGACY_GENERATOR = ("11049856554f7d8cb14238c24b1eca4bcdd48a23142395eb33f1ca2962e3d478",
                    "b7e8323ebf49affe5dbf092b7d7a942402c5bb72320a335062d8d1d4889019d9")
LEGACY_BASELINE = ("75608fa31e4dddde623abc09f8acf7230034a0fdd137332cce10f77e9e8ddff2",
                   "e82b854a6c5a375f9ebae59b1808af8dc9161b3727abe493f35f8941ec20370e")


class RecoveringPool:
    """Bound outstanding work and restart a damaged pool without changing seeds."""
    def __init__(self, workers, retries=4, recycle=1024, factory=ProcessPoolExecutor):
        self.workers = workers
        self.retries = retries
        self.recycle = recycle
        self.factory = factory
        self.pool = None
        self.completed = 0

    def close(self):
        if self.pool is not None:
            self.pool.shutdown(wait=True, cancel_futures=True)
            self.pool = None
        self.completed = 0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def map(self, fn, tasks, chunksize=4):
        source = iter(tasks)
        while True:
            pending = list(islice(source, max(1, self.workers*4)))
            if not pending:
                return
            failures = 0
            while pending:
                if self.pool is None:
                    self.pool = self.factory(max_workers=self.workers)
                try:
                    for result in self.pool.map(fn, tuple(pending),
                                                chunksize=min(chunksize,self.workers)):
                        pending.pop(0)
                        self.completed += 1
                        yield result
                except BrokenProcessPool as exc:
                    self.close()
                    self.workers = max(1,self.workers//2)
                    failures += 1
                    print(f"Process pool interrupted; restarting with {self.workers} workers "
                          f"({failures}/{self.retries} retries, {len(pending)} pending).",
                          flush=True)
                    if failures > self.retries:
                        raise RuntimeError("Repeated process loss; committed results retained. "
                                           "Restart with fewer workers.") from exc
                if self.completed >= self.recycle:
                    self.close()


def checkpoint_key(db, config, resume_legacy):
    if not resume_legacy:
        return json.dumps(config,sort_keys=True)
    if (config["generator"] not in LEGACY_GENERATOR
            or config["baseline"] not in LEGACY_BASELINE):
        raise ValueError("Archived model sources differ; legacy resume is unsafe")
    candidates = [json.dumps(dict(config,code=code),sort_keys=True)
                  for code in LEGACY_CODE]
    found = [key for key in candidates if db.execute(
        "SELECT 1 FROM fits WHERE config=? LIMIT 1",(key,)).fetchone()]
    if len(found)!=1:
        raise ValueError("Expected exactly one compatible E1.21 checkpoint. "
                         "Check seed, NumPy/SciPy/statsmodels versions and DB path.")
    return found[0]


def fit(task):
    project, n, trials, loss, beta, stage, phase, b, seed, *mode = task
    # Stage/phase/effect/loss/trial dimensions make streams disjoint.
    # Null streams have beta=0 and are reused across alternatives.
    derived = int(np.random.SeedSequence(
        [seed, trials, round(loss*100), round(beta*100), stage, phase]
    ).generate_state(1, dtype=np.uint64)[0])
    # Each worker runs tasks sequentially. Reuse the archived generator without
    # changing its source or its original scenario table on disk.
    model.SCENARIOS = {"design": (beta, .7, .4, trials, loss, .03)}
    replicate_task = (project, n, "design", int(beta != 0), b, derived)
    if not mode or not mode[0]:
        return model.replicate(replicate_task)
    # Statsmodels 0.14.5 otherwise draws its starting log-SD from the global RNG.
    # This opt-in numerical method requires fresh calibration and its own key.
    original = model.BinomialBayesMixedGLM.fit_vb
    def fixed_start(self, *args, **kwargs):
        size = self.k_fep + self.k_vcp + self.k_vc
        kwargs.update(mean=np.zeros(size), sd=np.full(size, np.exp(-0.5)))
        return original(self, *args, **kwargs)
    model.BinomialBayesMixedGLM.fit_vb = fixed_start
    try:
        return model.replicate(replicate_task)
    finally:
        model.BinomialBayesMixedGLM.fit_vb = original


def get_fits(db, pool, config, project, n, trials, loss, beta, stage, phase, B, seed, deterministic=False):
    prefix = (config, project, n, trials, loss, beta, stage, phase)
    where = ("config=? AND project=? AND n=? AND trials=? AND loss=? "
             "AND beta=? AND stage=? AND phase=?")
    done = {r[0] for r in db.execute("SELECT b FROM fits WHERE "+where, prefix)}
    tasks = ((project,n,trials,loss,beta,stage,phase,b,seed,deterministic)
             for b in range(B) if b not in done)
    batch = []
    try:
        for row in pool.map(fit, tasks, chunksize=4):
            batch.append((*prefix,*row))
            if len(batch) >= 16:
                db.executemany("INSERT INTO fits VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",batch)
                db.commit()
                batch.clear()
    finally:
        if batch:
            db.executemany("INSERT INTO fits VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",batch)
            db.commit()
    rows = db.execute("SELECT est,z,error FROM fits WHERE "+where+
                      " AND b<? ORDER BY b",(*prefix,B)).fetchall()
    if len(rows) != B:
        raise RuntimeError("incomplete checkpoint")
    return rows


def assess(db,pool,key,project,n,trials,stage,B,seed,deterministic=False):
    def run(loss,beta,phase):
        return get_fits(db,pool,key,project,n,trials,loss,beta,stage,phase,B,seed,deterministic)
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
    parser.add_argument("--resume-e121",action="store_true",
                        help="Use exact compatible checkpoint from pre-recovery E1.21")
    parser.add_argument("--deterministic-vb",action="store_true",
                        help="Fixed VB initialization; new calibration, seed and DB required")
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
    if a.deterministic_vb and (a.resume_e121 or a.seed==20261220 or a.db.name=="optimize_e121.sqlite" or a.out.name=="optimize_e121.json"):
        parser.error("Deterministic VB requires a new seed, separate DB/output and no legacy resume")
    path=Path(__file__).parent
    config={"code":model.digest(__file__),
            "generator":model.digest(path/"glmm_e119_sensitivity.py"),
            "baseline":model.digest(path/"glmm_e118.py"),"seed":a.seed,
            "numpy":np.__version__,"scipy":model.scipy.__version__,
            "statsmodels":model.statsmodels.__version__}
    if a.deterministic_vb:
        config["vb_initialization"]="fixed_zero_mean_log_sd_minus_0.5"
    output={"config":config,"screen_B":a.screen,"validate_B":a.validate,"screen_only":a.screen_only,
            "budget":a.budget,"projects":{},"portfolio":{}}
    def save():
        temp=a.out.with_suffix(a.out.suffix+".tmp")
        temp.write_text(json.dumps(output,indent=2)+"\n")
        temp.replace(a.out)
    with sqlite3.connect(a.db) as db, RecoveringPool(a.workers) as pool:
        db.execute("""CREATE TABLE IF NOT EXISTS fits
            (config TEXT,project TEXT,n INTEGER,trials INTEGER,loss REAL,beta REAL,
            stage INTEGER,phase INTEGER,b INTEGER,est REAL,z REAL,error TEXT,
            PRIMARY KEY(config,project,n,trials,loss,beta,stage,phase,b))""")
        db.commit()
        key=checkpoint_key(db,config,a.resume_e121)
        if a.deterministic_vb and db.execute("SELECT 1 FROM fits WHERE config<>? LIMIT 1",(key,)).fetchone():
            raise ValueError("Deterministic VB database contains a different configuration; use a separate DB")
        output["checkpoint_config"]=json.loads(key)
        # Clearly distinguish full planned grid and incomplete output.
        for p in dict.fromkeys(a.projects):
            grid=a.grid or ([60,80,100,120,160,200,240] if p==PROJECTS[3]
                            else [40,60,80,100,120,160,200])
            designs=list(product(sorted(set(grid)),sorted(set(a.trials))))
            result={"designs":designs,"screen":[],"shortlist":[],"validation":[],
                    "frontiers":{},"complete":False}
            output["projects"][p]=result
            for n,t in designs:
                r=assess(db,pool,key,p,n,t,0,a.screen,a.seed,a.deterministic_vb)
                result["screen"].append(r)
                save()
                print(p,"screen",n,t,[c["power"]["rate"] for c in r["conditions"]],flush=True)
            result["shortlist"]=shortlist(result["screen"])
            save()
            if not a.screen_only:
                for n,t in result["shortlist"]:
                    r=assess(db,pool,key,p,n,t,1,a.validate,a.seed,a.deterministic_vb)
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
