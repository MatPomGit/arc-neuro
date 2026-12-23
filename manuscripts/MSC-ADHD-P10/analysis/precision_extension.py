"""Summarize the additional S03 N200 replications without altering T04."""
import argparse
import json
from pathlib import Path
from checkpoint_validation import validate_checkpoint
from summarize import summarize, paired_bias_contrast


def extend(base,directory):
    if not base["synthetic"] or not base["complete"]:
        raise ValueError("complete canonical grid required")
    cfg=json.loads((directory/"config.json").read_text())
    original=base["config"]
    if {**original,"replications":1500}!=cfg or original["replications"]!=1000:
        raise ValueError("extension must change only replication count")
    rows=[r for r in base["rows"] if r["scenario"]=="S03" and r["n"]==200]
    keys={(r["replication"],r["method"]) for r in rows}
    expected_methods={"1-KM","AJ","IPCW-AJ"}
    if keys!={(i,m) for i in range(1000) for m in expected_methods} or len(keys)!=len(rows):
        raise ValueError("invalid canonical complement")
    for p in sorted(directory.glob("S03-*.json")):
        part=validate_checkpoint(cfg,json.loads(p.read_text()))
        for r in part.values():
            k=(r["replication"],r["method"])
            if r["scenario"]!="S03" or r["n"]!=200 or k in keys:
                raise ValueError("unexpected/duplicate extension")
            keys.add(k)
            rows.append(r)
    if keys!={(i,m) for i in range(1500) for m in expected_methods}:
        raise ValueError("incomplete extension")
    return {"synthetic":True,"scope":"precision extension S03 N200 only; canonical 1000 retained unchanged",
            "summary":summarize(rows,1500),"paired_contrasts":paired_bias_contrast(rows,cfg["seed"])}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--collected",type=Path,required=True)
    p.add_argument("--directory",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    d=extend(json.loads(a.collected.read_text()),a.directory)
    a.out.write_text(json.dumps(d,indent=2)+"\n")
