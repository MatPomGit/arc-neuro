"""Summarize only completed P02 checkpoint cells; never impute pending fits."""
import argparse
import json
from pathlib import Path


def summarize(data):
    families=("null","threshold","valuation","both","start")
    rows=[]
    for key,row in data["records"].items():
        channels={}
        for channel in ("joint","choice"):
            raw=row["channels"].get(channel,{})
            complete=all(len(raw.get(f,[]))==data["starts"] for f in families)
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
    return dict(rows=rows,paired_complete=len(paired),target=len(families)*data["replicas_per_family"],
                starts_completed=sum(v["starts_completed"] for r in rows for v in r["channels"].values()),
                paired_joint_correct=sum(r["channels"]["joint"]["correct"] for r in paired),
                paired_choice_correct=sum(r["channels"]["choice"]["correct"] for r in paired),
                status="SMOKE_ONLY",primary_contrast="NOT_RUN",
                elapsed_seconds=data["elapsed_seconds"])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("checkpoint",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    a.output.write_text(json.dumps(summarize(json.loads(a.checkpoint.read_text())),indent=2,allow_nan=False)+"\n")
