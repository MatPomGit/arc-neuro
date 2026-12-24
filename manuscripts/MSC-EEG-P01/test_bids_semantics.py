"""Controlled semantic fault injection in synthetic BrainVision EEG-BIDS.

Compare the installed official BIDS validator with a new source-relative
integrity check. Not a feature of the pinned Neurolyze release.
"""
import csv
import json
import math
import shutil
import tempfile
from pathlib import Path

import mne
import numpy as np
from eeg_athenalyze.archive import load_recording
from eeg_athenalyze.bids import export_bids, validate_bids
from eeg_athenalyze.experiments.eyes_open_closed import EyesOpenClosedConfig, run_eyes_open_closed
from eeg_athenalyze.recording import SyntheticConfig


def read_tsv(path):
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def finite_match(value, target, atol):
    try:
        return math.isclose(float(value), float(target), abs_tol=atol, rel_tol=0)
    except (ValueError, TypeError):
        return False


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
    sidecar = json.loads(next(dataset.rglob("*_eeg.json")).read_text(encoding="utf-8"))
    channels = read_tsv(next(dataset.rglob("*_channels.tsv")))
    if not finite_match(sidecar.get("SamplingFrequency"), source.sample_rate_hz, 1e-9):
        errors.append("sampling_metadata")
    if ([x.get("name") for x in channels] != list(source.channel_names)
            or any(x.get("type") != "EEG" for x in channels)):
        errors.append("channel_metadata")
    if any(x.get("units") not in {"µV", "μV", "uV"} for x in channels):
        errors.append("unit_metadata")
    if any(not finite_match(x.get("sampling_frequency"), source.sample_rate_hz, 1e-9)
           for x in channels):
        errors.append("channel_sampling_metadata")
    events = read_tsv(next(dataset.rglob("*_events.tsv")))
    truth = source.metadata["events"]
    if len(events) != len(truth):
        return errors + ["event_count"]
    if any(x["trial_type"] != t["condition"] for x,t in zip(events,truth)):
        errors.append("event_label")
    if any(not finite_match(x.get(k), t[k+"_seconds"], 1e-9)
           for x,t in zip(events,truth) for k in ("onset","duration")):
        errors.append("event_time")
    def sample_consistent(event):
        if "sample" not in event:
            return True
        try:
            onset = float(event["onset"])
            return math.isfinite(onset) and finite_match(
                event["sample"], onset*source.sample_rate_hz, 1e-6)
        except (ValueError, TypeError, KeyError):
            return False
    if not all(sample_consistent(x) for x in events):
        errors.append("event_sample")
    return errors


def mutate(dataset, fault):
    if fault == "amplitude_scale":
        header = next(dataset.rglob("*_eeg.vhdr")).read_text(encoding="utf-8")
        assert "BinaryFormat=IEEE_FLOAT_32" in header
        binary = next(dataset.rglob("*_eeg.eeg"))
        values = np.fromfile(binary, dtype="<f4")
        (values*1000).astype("<f4").tofile(binary)
    if fault in ("metadata_rate", "equivalent_json"):
        file = next(dataset.rglob("*_eeg.json"))
        contents = json.loads(file.read_text())
        if fault == "metadata_rate":
            contents["SamplingFrequency"] = 256
        file.write_text(json.dumps(contents, sort_keys=True), encoding="utf-8")
    if fault == "metadata_units":
        file = next(dataset.rglob("*_channels.tsv"))
        file.write_text(file.read_text().replace("µV", "mV"), encoding="utf-8")
    if fault == "rounding_control":
        binary = next(dataset.rglob("*_eeg.eeg"))
        values = np.fromfile(binary, dtype="<f4")
        # This specific header uses 0.1 µV per stored numeric unit.
        assert ",,0.1,µV" in next(dataset.rglob("*_eeg.vhdr")).read_text()
        (values+np.float32(.01)).astype("<f4").tofile(binary)
    if fault in ("label_swap", "time_shift", "event_sample", "nonfinite_time"):
        file = next(dataset.rglob("*_events.tsv"))
        with file.open(encoding="utf-8") as stream:
            reader = csv.DictReader(stream, delimiter="\t")
            fields = reader.fieldnames
            events = list(reader)
        if fault == "label_swap":
            for event in events:
                if event["trial_type"] in ("eyes_open","eyes_closed"):
                    event["trial_type"] = {"eyes_open":"eyes_closed","eyes_closed":"eyes_open"}[event["trial_type"]]
        elif fault == "event_sample":
            event=next(e for e in events if e["trial_type"]=="eyes_open")
            event["sample"]=str(int(event["sample"])+1)
        elif fault == "nonfinite_time":
            event=next(e for e in events if e["trial_type"]=="eyes_open")
            event["duration"]="NaN"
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
                                ("label_swap",["event_label"]),("time_shift",["event_time"]),
                                ("metadata_rate",["sampling_metadata"]),
                                ("metadata_units",["unit_metadata"]),
                                ("event_sample",["event_sample"]),
                                ("nonfinite_time",["event_time"]),
                                ("equivalent_json",[]),("rounding_control",[])):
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
        for row in report:
            expected_errors = int(row["fault"] == "nonfinite_time")
            assert row["validator_errors"] == expected_errors, row
            assert (row["validator_exit"] != 0) == bool(expected_errors), row
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    main()
