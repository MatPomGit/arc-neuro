"""Controlled semantic fault injection in synthetic BrainVision EEG-BIDS.

Compare the installed official BIDS validator with a new source-relative
integrity check. Not a feature of the pinned Neurolyze release.
"""
import csv
import json
import shutil
import tempfile
from pathlib import Path

import mne
import numpy as np
from eeg_athenalyze.archive import load_recording
from eeg_athenalyze.bids import export_bids, validate_bids
from eeg_athenalyze.experiments.eyes_open_closed import EyesOpenClosedConfig, run_eyes_open_closed
from eeg_athenalyze.recording import SyntheticConfig


def semantic_errors(dataset, source):
    raw = mne.io.read_raw_brainvision(next(dataset.rglob("*_eeg.vhdr")), preload=True, verbose="ERROR")
    errors = []
    expected = np.asarray(source.samples_uv).T
    actual = raw.get_data()*1e6
    if (actual.shape != expected.shape or raw.ch_names != list(source.channel_names)
            or raw.info["sfreq"] != source.sample_rate_hz):
        errors.append("geometry")
    elif not np.allclose(actual, expected, atol=.01, rtol=0):
        errors.append("sample_values")
    with next(dataset.rglob("*_events.tsv")).open(encoding="utf-8") as stream:
        events = list(csv.DictReader(stream, delimiter="\t"))
    truth = source.metadata["events"]
    if len(events) != len(truth):
        return errors + ["event_count"]
    if any(x["trial_type"] != t["condition"] for x,t in zip(events,truth)):
        errors.append("event_label")
    if any(abs(float(x[k])-t[k+"_seconds"]) > 1e-9
           for x,t in zip(events,truth) for k in ("onset","duration")):
        errors.append("event_time")
    return errors


def mutate(dataset, fault):
    if fault == "amplitude_scale":
        header = next(dataset.rglob("*_eeg.vhdr")).read_text(encoding="utf-8")
        assert "BinaryFormat=IEEE_FLOAT_32" in header
        binary = next(dataset.rglob("*_eeg.eeg"))
        values = np.fromfile(binary, dtype="<f4")
        (values*1000).astype("<f4").tofile(binary)
    if fault in ("label_swap", "time_shift"):
        file = next(dataset.rglob("*_events.tsv"))
        with file.open(encoding="utf-8") as stream:
            reader = csv.DictReader(stream, delimiter="\t")
            fields = reader.fieldnames
            events = list(reader)
        if fault == "label_swap":
            for event in events:
                if event["trial_type"] in ("eyes_open","eyes_closed"):
                    event["trial_type"] = {"eyes_open":"eyes_closed","eyes_closed":"eyes_open"}[event["trial_type"]]
        else:
            event=next(e for e in events if e["trial_type"]=="eyes_open")
            event["onset"]=str(float(event["onset"])+.125)
            event["duration"]=str(float(event["duration"])-.125)
            if "sample" in event and event["sample"] != "n/a":
                event["sample"]=str(int(event["sample"])+16)
        with file.open("w",encoding="utf-8",newline="") as stream:
            writer=csv.DictWriter(stream,fieldnames=fields,delimiter="\t",lineterminator="\n")
            writer.writeheader()
            writer.writerows(events)


def main():
    report = []
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        run=run_eyes_open_closed(root,config=EyesOpenClosedConfig(
            stabilization_seconds=.5,eyes_open_seconds=4,break_seconds=.5,eyes_closed_seconds=4,
            participant_id="sub001",session_id="session01",synthetic=SyntheticConfig(
                sample_rate_hz=128,seed=10,oscillations_uv=(),alpha_amplitude_uv=10,
                line_noise_amplitude_uv=0,noise_amplitude_uv=0,blink_rate_hz=0,muscle_burst_rate_hz=0)))
        source=load_recording(run.archive_path)
        base=export_bids(run.archive_path,root/"original")
        for fault, expected in (("none",[]),("amplitude_scale",["sample_values"]),
                                ("label_swap",["event_label"]),("time_shift",["event_time"])):
            dataset=root/fault
            shutil.copytree(base,dataset)
            mutate(dataset,fault)
            status=validate_bids(dataset)
            validator=json.loads((root/(dataset.name+".bids-validation.json")).read_text())
            issues=json.loads(validator["stdout"])["issues"]["issues"]
            semantic=semantic_errors(dataset,source)
            assert semantic==expected,(fault,semantic)
            report.append(dict(fault=fault,validator_exit=status,
                               validator_errors=sum(x["severity"]=="error" for x in issues),
                               validator_warnings=sum(x["severity"]=="warning" for x in issues),
                               semantic_errors=semantic))
        assert report[0]["validator_exit"]==0
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    main()
