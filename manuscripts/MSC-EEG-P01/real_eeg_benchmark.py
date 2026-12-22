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


ATOL = RTOL = 1e-10
EXPECTED_SHA256 = {
    "01": "4743b736131a7e147c150e8b37711029b6cda5e356c4b3e8261a03cdcaaf8b0c",
    "02": "31a95e0a880e6c3d89960d9d62c144f24cc4e9f5d7e93c7f864ef61cd49e847e",
}


def summarize_errors(actual, reference):
    error = np.abs(np.asarray(actual)-np.asarray(reference))
    fraction = error / (ATOL+RTOL*np.abs(reference))
    return dict(count=int(error.size), median_abs=float(np.median(error)),
                p95_abs=float(np.percentile(error, 95)),
                rmse=float(np.sqrt(np.mean(error**2))),
                max_abs=float(np.max(error)),
                max_tolerance_fraction=float(np.max(fraction)),
                outside_tolerance=int(np.count_nonzero(fraction > 1)))


def benchmark(folder):
    rows = []
    for run, condition in (("01", "eyes_open"), ("02", "eyes_closed")):
        path = folder / f"S001R{run}.edf"
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != EXPECTED_SHA256[run]:
            raise ValueError(f"Unexpected source checksum: {path.name}")
        raw = mne.io.read_raw_edf(path, preload=True, verbose="ERROR")
        data = raw.get_data(picks="eeg") * 1e6  # V to µV, identical input to both estimators
        rate = raw.info["sfreq"]
        assert rate == 160 and data.shape == (64, 9760) and np.isfinite(data).all()
        ref, f = mne.time_frequency.psd_array_welch(
            data, sfreq=rate, n_per_seg=320, n_overlap=160, n_fft=512,
            window=np.hanning(320), remove_dc=True, average="mean", verbose="ERROR")
        alpha_mask = (f >= 8) & (f <= 13)
        actual_psd = []
        actual_alpha = []
        reference_alpha = []
        for channel, values in enumerate(data):
            spectrum = welch_psd(tuple(values), rate)
            actual = np.asarray(spectrum.power_uv2_per_hz)
            np.testing.assert_array_equal(spectrum.frequencies_hz, f)
            np.testing.assert_allclose(actual, ref[channel], atol=ATOL, rtol=RTOL)
            alpha_ref = ref[channel, alpha_mask].sum() * (f[1]-f[0])
            alpha = band_power(spectrum, 8, 13)
            np.testing.assert_allclose(alpha, alpha_ref, atol=ATOL, rtol=RTOL)
            actual_psd.append(actual)
            actual_alpha.append(alpha)
            reference_alpha.append(alpha_ref)
        psd_errors = summarize_errors(actual_psd, ref)
        alpha_errors = summarize_errors(actual_alpha, reference_alpha)
        window = np.hanning(320)
        rows.append(dict(file=path.name, condition=condition,
                         sha256=digest,
                         channels=data.shape[0], samples_per_channel=data.shape[1],
                         sampling_hz=rate, frequency_bins=len(f),
                         window="symmetric_Hann", segment_samples=320,
                         overlap_samples=160, fft_samples=512,
                         detrend="constant", scaling="one-sided density", average="mean",
                         bin_spacing_hz=float(f[1]-f[0]),
                         enbw_hz=float(rate*np.sum(window**2)/np.sum(window)**2),
                         max_psd_error_uv2_per_hz=psd_errors["max_abs"],
                         max_alpha_error_uv2=alpha_errors["max_abs"],
                         psd_errors_uv2_per_hz=psd_errors, alpha_errors_uv2=alpha_errors))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    print(json.dumps(benchmark(parser.parse_args().folder), indent=2))
