"""Frozen P03 final runner. Only explicit CLI final mode accesses root 4404."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

import numpy as np
import scipy
from scipy.stats import beta
import yaml

PAPER = Path(__file__).resolve().parents[1]
REPO = PAPER.parents[1]
sys.path.insert(0,str(REPO/"scripts"))
import cp_pilot
from precision_qualification import precision
from full_qualification import reference, CELLS

ARTICLE = "article.yaml"
PLAN = "results/acceptance-e129.json"
PILOT = "results/full-qualification-e128.json"
SOURCE_NAMES = ("analysis/final_run.py","analysis/simulate.py","analysis/precision_qualification.py",
                "analysis/full_qualification.py","analysis/acceptance_e129.py",
                "../../scripts/cp_pilot.py",PLAN,PILOT)
TARGET = .05
PRIMARY = 1034
NAMES = ("persistent","last_step","area","restricted_return","censored")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_plan(plan):
    keys = ("ratio","delay","amplitude","sigma","nonlinear","asymmetry")
    if (plan["review"]!="GO_TO_E1.3_FREEZE_REVIEW_ONLY" or plan["owner_decision_date"]!="2026-12-31"
        or plan["primary_cell"]!=PRIMARY or plan["target"]!=TARGET or plan["final_seeds"]!="NOT_RUN"
        or plan["protocol_frozen"] is not False or len(plan["cells"])!=120):
        raise ValueError("incorrect accepted plan identity")
    if plan["proposed_final_seed"]!={"root":4404,"paper":3,"cell_ids":"1000..1119; deterministic cells use no RNG",
          "replica_ids":"0..R-1","stream":0,"spawn_key":"(3,cell_id,replica_id,0)",
          "allocation":"i%2 orientation; (i//2)%2 partner; (i//4)%2 sign"}:
        raise ValueError("incorrect final seed contract")
    for i,(row,spec) in enumerate(zip(plan["cells"],CELLS)):
        if type(row["cell"]) is not int or row["cell"]!=1000+i or tuple(row[k] for k in keys)!=spec:
            raise ValueError("incorrect cell inventory")
        if spec[3]==0:
            if row["mode"]!="deterministic" or row["R"] is not None or row["evaluations"]!=8 or row["seed"] is not None:
                raise ValueError("incorrect deterministic design")
        elif row["mode"]!="stochastic" or row["R"]!=1000 or row["per_stratum"]!=125:
            raise ValueError("incorrect stochastic allocation")
    if tuple(plan["cells"][PRIMARY-1000][k] for k in keys)!=(4,1,1.,.025,False,0.):
        raise ValueError("incorrect primary cell identity")
    if (plan["planned_stochastic_pairs"],plan["planned_deterministic_pairs"])!=(80000,320):
        raise ValueError("incorrect final budget")


def verify_receipt(expected_article_sha, paper=PAPER):
    """Exact externally supplied article digest plus its source/plan hash pins."""
    path = paper/ARTICLE
    if not expected_article_sha or digest(path)!=expected_article_sha:
        raise ValueError("expected canonical article SHA256 mismatch")
    article = yaml.safe_load(path.read_text(encoding="utf-8"))
    if (article["metadata"]["id"]!="MSC-CP-P03" or
        article["evidence"]["study"]["protocol_frozen"] is not True):
        raise ValueError("protocol not frozen in canonical article")
    frozen = json.loads(article["roadmap"]["results_plan"])
    if (frozen["freeze"]!="E1.3" or frozen["owner_decision_date"]!="2026-12-31" or
        frozen["primary_cell"]!=PRIMARY or frozen["final_root"]!=4404 or frozen["target_mcse"]!=TARGET
        or frozen["stochastic_pairs"]!=80000 or frozen["deterministic_pairs"]!=320
        or set(frozen["sha256"])!=set(SOURCE_NAMES)):
        raise ValueError("invalid freeze scope or missing hash pins")
    for name,value in frozen["sha256"].items():
        if digest(paper/name)!=value:
            raise ValueError("frozen hash mismatch: "+name)
    plan=json.loads((paper/PLAN).read_text(encoding="utf-8"))
    validate_plan(plan)
    return plan,frozen


def verify_committed(paper=PAPER):
    """Reject local-only premature freeze and dirty frozen bytes."""
    repo=paper.parents[1]
    paths=[paper/ARTICLE,*[paper/name for name in SOURCE_NAMES]]
    head=subprocess.check_output(["git","-C",str(repo),"rev-parse","HEAD"],text=True).strip()
    for path in paths:
        path=path.resolve()
        rel=path.relative_to(repo.resolve()).as_posix()
        committed=subprocess.check_output(["git","-C",str(repo),"show",head+":"+rel])
        if hashlib.sha256(committed).hexdigest()!=digest(path):
            raise ValueError("frozen file differs from committed HEAD: "+rel)
    return head


def fixed_arm_interval(values):
    """Conservative simultaneous stratified binomial bounds for two arm risks."""
    bounds=[]
    alpha=.05/16  # 2 arms x 8 independent strata; Bonferroni tolerates dependence within pair.
    for arm in (0,1):
        strata=values[:,arm].reshape(-1,8)
        m=len(strata)
        intervals=[]
        for k in strata.sum(axis=0).astype(int):
            intervals.append((float(beta.ppf(alpha/2,k,m-k+1)) if k else 0.,
                              float(beta.ppf(1-alpha/2,k+1,m-k)) if k<m else 1.))
        bounds.append(np.mean(intervals,axis=0).tolist())
    return dict(arm_ci95=bounds,difference_ci95=[bounds[0][0]-bounds[1][1],bounds[0][1]-bounds[1][0]])


def summarize_pairs(pairs,deterministic):
    x=np.asarray(pairs,float)
    if x.ndim!=3 or x.shape[1:]!=(2,5) or not np.isfinite(x).all():
        raise ValueError("invalid endpoint pairs")
    d=x[:,0]-x[:,1]
    summaries={}
    for j,name in enumerate(NAMES):
        contrast=float(d[:,j].mean())
        result=dict(arm_means=x[:,:,j].mean(axis=0).tolist(),difference=contrast)
        if deterministic:
            result.update(stratum_differences=d[:,j].tolist(),mcse=None,mc_interval95=None)
        else:
            p=precision(d[:,j])
            mcse=p["mcse"] if p["within_stratum_variance"]>0 else None
            result.update(stratum_differences=p["stratum_means"],within_stratum_variance=p["within_stratum_variance"],
                          mcse=mcse,mc_interval95=[contrast-1.96*mcse,contrast+1.96*mcse] if mcse is not None else None)
            if j in (0,1,4):
                result.update(fixed_arm_interval(x[:,:,j]))
        summaries[name]=result
    summaries["area"]["precision_met"]=None if deterministic else (
        summaries["area"]["mcse"] is not None and summaries["area"]["mcse"]<=TARGET)
    return summaries


def run_cell(cell,model,noise_rng,n=None):
    """Paired technical execution; runs an explicitly bounded development subset in tests."""
    deterministic=cell["mode"]=="deterministic"
    expected=8 if deterministic else (cell["R"] if n is None else n)
    if expected%8 or expected<8 or (not deterministic and expected<16):
        raise ValueError("invalid balanced replica count")
    pairs=[];attempted=0
    delay=cell["delay"];nl=cell["nonlinear"];asym=cell["asymmetry"]
    try:
        # Generate the paired disturbances in canonical replica order. Deterministic
        # controls never call the RNG. Vector reference avoids redundant replay loops.
        ids=np.arange(expected)
        rs=np.log(cell["ratio"])*np.where(ids%2,1,-1)
        impulses=np.zeros((expected,2))
        impulses[ids,(ids//2)%2]=cell["amplitude"]*np.where(ids//4%2,1,-1)
        noises=np.zeros((expected,30,2)) if deterministic else np.array([
            noise_rng(cell["cell"],i).normal(0,cell["sigma"],(30,2)) for i in range(expected)])
        refs=[reference(r,delay,impulses,noises,nl,asym) for r in (rs,np.zeros(expected))]
        if any(y.shape!=(expected,31,2) or not np.isfinite(y).all() for y in refs):
            raise ValueError("invalid vector reference")
        # Keep each completed pair, neither skip nor replace a failing replica.
        for i in range(expected):
            attempted=i+1
            row=[]
            for arm,rr in enumerate((rs[i],0.)):
                x=model.rollout(rr,delay,impulses[i],noises[i],nl,asym)
                y=refs[arm][i]
                if x.shape!=(31,2) or not np.isfinite(x).all() or np.max(np.abs(x-y))>1e-10:
                    raise ValueError("trajectory mismatch")
                endpoint=np.asarray(model.extended_endpoints(x),float)
                peak=np.max(abs(y),axis=1)
                excess=peak>.2
                hits=[t for t in range(27) if not excess[t:t+5].any()]
                independent=np.array([(excess[21:].sum()>=8),excess[-1],
                                      np.maximum(peak-.2,0).sum(),hits[0] if hits else 31,int(not hits)])
                if endpoint.shape!=(5,) or not np.isfinite(endpoint).all() or not np.array_equal(endpoint[[0,1,3,4]],independent[[0,1,3,4]]) or abs(endpoint[2]-independent[2])>1e-10:
                    raise ValueError("endpoint mismatch")
                row.append(endpoint.tolist())
            pairs.append(row)
        summary=summarize_pairs(pairs,deterministic)
        return dict(cell=cell["cell"],status="OK",expected=expected,attempted=attempted,
                    failures=0,unrun=0,pairs=pairs,summary=summary)
    except (ValueError,FloatingPointError,OverflowError,TypeError,RuntimeError,IndexError) as err:
        return dict(cell=cell["cell"],status="FAILED_TECHNICAL",expected=expected,attempted=attempted,
                    failures=attempted-len(pairs),unrun=expected-attempted,pairs=pairs,summary=None,
                    error=str(err))


def execute(plan,model,noise_rng,checkpoint=lambda row:None):
    rows=[]
    for cell in plan["cells"]:
        if rows and rows[-1]["status"]!="OK":
            expected=8 if cell["mode"]=="deterministic" else cell["R"]
            row=dict(cell=cell["cell"],status="NOT_RUN",expected=expected,attempted=0,
                     failures=0,unrun=expected,pairs=[],summary=None)
        else:
            row=run_cell(cell,model,noise_rng)
        rows.append(row)
        checkpoint(row)
    complete=all(r["status"]=="OK" for r in rows)
    primary=next(r for r in rows if r["cell"]==PRIMARY)
    return dict(schema_version=1,paper="MSC-CP-P03",run_status="COMPLETE" if complete else "FAILED_TECHNICAL",
                primary_cell=PRIMARY,primary_precision_met=primary["summary"]["area"]["precision_met"] if complete else None,
                all_stochastic_precision_met=all(r["summary"]["area"]["precision_met"] is True
                    for r,c in zip(rows,plan["cells"]) if c["mode"]=="stochastic") if complete else None,
                endpoint_order=list(NAMES),arm_order=["asymmetric","symmetric"],cells=rows)


def validate_result(result,plan):
    rows=result["cells"]
    if len(rows)!=120 or result["primary_cell"]!=PRIMARY:
        raise ValueError("result inventory incomplete")
    failed=False
    for row,cell in zip(rows,plan["cells"]):
        expected=8 if cell["mode"]=="deterministic" else cell["R"]
        if row["cell"]!=cell["cell"] or row["expected"]!=expected:
            raise ValueError("result cell mismatch")
        if any(type(row[k]) is not int or row[k]<0 for k in ("attempted","failures","unrun")) or row["attempted"]!=len(row["pairs"])+row["failures"] or row["attempted"]+row["unrun"]!=expected:
            raise ValueError("result denominator mismatch")
        if failed:
            if row["status"]!="NOT_RUN" or row["attempted"] or row["summary"] is not None:
                raise ValueError("continued after integrity failure")
        elif row["status"]=="FAILED_TECHNICAL":
            if row["summary"] is not None:
                raise ValueError("invalid failure summary")
            failed=True
        elif row["status"]!="OK" or len(row["pairs"])!=expected or row["failures"] or row["unrun"] or row["summary"] is None:
            raise ValueError("partial result marked OK")
        elif row["summary"]!=summarize_pairs(row["pairs"],cell["mode"]=="deterministic"):
            raise ValueError("result summary mismatch")
    if result["run_status"]!=("FAILED_TECHNICAL" if failed else "COMPLETE"):
        raise ValueError("incorrect completion claim")
    primary=next(r for r in rows if r["cell"]==PRIMARY)
    expected_primary=primary["summary"]["area"]["precision_met"] if not failed else None
    expected_all=all(r["summary"]["area"]["precision_met"] is True for r,c in zip(rows,plan["cells"]) if c["mode"]=="stochastic") if not failed else None
    if result["primary_precision_met"] is not expected_primary or result["all_stochastic_precision_met"] is not expected_all:
        raise ValueError("incorrect precision claim")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode",required=True,choices=["final"])
    parser.add_argument("--article-sha256",required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    partial=args.output.with_name(args.output.name+".partial.jsonl")
    if any(p.exists() or p.is_symlink() for p in (args.output,partial)):
        raise FileExistsError("use new final output/checkpoint path; preserve earlier work")
    plan,frozen=verify_receipt(args.article_sha256)
    head=verify_committed()
    start=time.monotonic()
    # Final RNG is deliberately local to explicitly authorized final entry point.
    def final_noise(cell,i):
        return np.random.default_rng(np.random.SeedSequence(4404,spawn_key=(3,cell,i,0)))
    with partial.open("x",encoding="utf-8") as checkpoint:
        def save(row):
            checkpoint.write(json.dumps(row,separators=(",",":"),allow_nan=False)+"\n")
            checkpoint.flush()
            os.fsync(checkpoint.fileno())
        save(dict(type="freeze_checkpoint",article_sha256=args.article_sha256,committed_head=head,freeze=frozen))
        result=execute(plan,cp_pilot.load(3),final_noise,save)
    validate_result(result,plan)
    if verify_receipt(args.article_sha256)!=(plan,frozen) or verify_committed()!=head:
        raise ValueError("frozen files or committed revision changed during execution")
    result.update(article_sha256=args.article_sha256,committed_head=head,freeze=frozen,
                  final_root=4404,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                  elapsed_seconds=time.monotonic()-start)
    with args.output.open("x",encoding="utf-8") as out:
        json.dump(result,out,separators=(",",":"),allow_nan=False);out.write("\n")
        out.flush()
        os.fsync(out.fileno())
    if result["run_status"]!="COMPLETE":
        raise SystemExit(2)
    partial.unlink()


if __name__=="__main__":
    main()
