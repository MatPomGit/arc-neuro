"""Reproduce the numeric comparison on two public EDF baseline recordings.

Use the original files from PhysioNet EEGMMIDB v1.0.0, ODC-By 1.0.
No source signals, per-channel spectra or participant-level outcomes are exported.
"""
import argparse
import hashlib
import json
from pathlib import Path

import mne
import numpy as np
from eeg_athenalyze.analysis.spectral import band_power, welch_psd


def benchmark(folder):
    rows = []
    for run, condition in (("01", "eyes_open"), ("02", "eyes_closed")):
        path = folder / f"S001R{run}.edf"
        raw = mne.io.read_raw_edf(path, preload=True, verbose="ERROR")
        data = raw.get_data(picks="eeg") * 1e6  # V to µV, identical input to both estimators
        rate = raw.info["sfreq"]
        assert rate == 160 and data.shape[0] == 64 and np.isfinite(data).all()
        ref, f = mne.time_frequency.psd_array_welch(
            data, sfreq=rate, n_per_seg=320, n_overlap=160, n_fft=512,
            window=np.hanning(320), remove_dc=True, average="mean", verbose="ERROR")
        alpha_mask = (f >= 8) & (f <= 13)
        max_psd = max_alpha = 0.
        for channel, values in enumerate(data):
            spectrum = welch_psd(tuple(values), rate)
            actual = np.asarray(spectrum.power_uv2_per_hz)
            np.testing.assert_array_equal(spectrum.frequencies_hz, f)
            np.testing.assert_allclose(actual, ref[channel], atol=1e-10, rtol=1e-10)
            alpha_ref = ref[channel, alpha_mask].sum() * (f[1]-f[0])
            alpha = band_power(spectrum, 8, 13)
            np.testing.assert_allclose(alpha, alpha_ref, atol=1e-10, rtol=1e-10)
            max_psd = max(max_psd, np.max(np.abs(actual-ref[channel])))
            max_alpha = max(max_alpha, abs(alpha-alpha_ref))
        rows.append(dict(file=path.name, condition=condition,
                         sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                         channels=data.shape[0], samples_per_channel=data.shape[1],
                         sampling_hz=rate, frequency_bins=len(f),
                         max_psd_error_uv2_per_hz=float(max_psd),
                         max_alpha_error_uv2=float(max_alpha)))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    print(json.dumps(benchmark(parser.parse_args().folder), indent=2))
