"""Summarize only completed P02 checkpoint cells; never impute pending fits."""
import argparse
import json
from pathlib import Path
from cp_checkpoint import FAMILIES, CHANNELS, STARTS, validate_key, validate_record, read_sqlite


def summarize(data):
    families=FAMILIES
    n=data["replicas_per_family"]
    if type(n) is not int or not 1<=n<=200 or data["starts"]!=STARTS:
        raise ValueError("invalid checkpoint configuration")
    if not isinstance(data["records"],dict):
        raise ValueError("invalid checkpoint records")
    rows=[]
    for key,row in data["records"].items():
        truth,replica=row["truth"],row["replica"]
        validate_key((truth,replica,CHANNELS[0],families[0],0),n)
        if key!=f"{truth}:{replica}" or not set(row["channels"])<=set(CHANNELS):
            raise ValueError("invalid checkpoint row")
        channels={}
        for channel in CHANNELS:
            raw=row["channels"].get(channel,{})
            if not set(raw)<=set(families):
                raise ValueError("invalid checkpoint family")
            for family,records in raw.items():
                indices=set()
                for record in records:
                    idx=record["start"]
                    validate_key((truth,replica,channel,family,idx),n)
                    validate_record(record["result"],record["seconds"])
                    if idx in indices:
                        raise ValueError("duplicate checkpoint start")
                    indices.add(idx)
            complete=all({r["start"] for r in raw.get(f,[])}==set(range(STARTS)) for f in families)
            best={}
            for f in families:
                converged=[x["result"] for x in raw.get(f,[]) if x["result"] is not None]
                best[f]=min((x["bic"] for x in converged),default=None)
            label=None
            if complete and all(v is not None for v in best.values()):
                order=sorted(best,key=best.get)
                if best[order[1]]-best[order[0]]>=2:
                    label=order[0]
            channels[channel]=dict(complete=complete,selected=label,correct=(label==row["truth"]) if complete else None,
                                   best_bic=best,starts_completed=sum(len(v) for v in raw.values()),
                                   converged=sum(sum(x["result"] is not None for x in v) for v in raw.values()))
        rows.append(dict(key=key,truth=row["truth"],channels=channels,
                         paired_complete=all(v["complete"] for v in channels.values())))
    paired=[r for r in rows if r["paired_complete"]]
    result=dict(rows=rows,paired_complete=len(paired),target=len(families)*data["replicas_per_family"],
                starts_completed=sum(v["starts_completed"] for r in rows for v in r["channels"].values()),
                paired_joint_correct=sum(r["channels"]["joint"]["correct"] for r in paired),
                paired_choice_correct=sum(r["channels"]["choice"]["correct"] for r in paired),
                status="SMOKE_ONLY",primary_contrast="NOT_RUN",
                elapsed_seconds=data["elapsed_seconds"])
    if "checkpoint_schema" in data:
        result.update(elapsed_kind=data["elapsed_kind"],provenance={
            k:v for k,v in data.items() if k not in ("records","elapsed_seconds","elapsed_kind")})
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("checkpoint",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    if a.checkpoint.resolve()==a.output.resolve():
        p.error("output must not overwrite checkpoint")
    data=read_sqlite(a.checkpoint) if a.checkpoint.suffix==".sqlite" else json.loads(a.checkpoint.read_text())
    a.output.write_text(json.dumps(summarize(data),indent=2,allow_nan=False)+"\n")
