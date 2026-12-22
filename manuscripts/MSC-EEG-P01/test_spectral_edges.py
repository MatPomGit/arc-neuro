"""Additional E3.1 regression cases; no empirical EEG data."""
import unittest
import math
import cmath
import numpy as np
from scipy.signal import welch
from eeg_athenalyze.analysis.spectral import welch_psd, band_power, Spectrum


class SpectralEdges(unittest.TestCase):
    def test_reference_edges(self):
        for n in (8, 9, 128, 129, 256, 257, 513):
            t = np.arange(n) / 128
            for values in (np.ones(n), (-1.) ** np.arange(n),
                           np.sin(2*np.pi*8*t), np.sin(2*np.pi*13*t)):
                with self.subTest(n=n, signal=values[:3]):
                    m = min(n, 256)
                    f, p = welch(values, fs=128, window=np.hanning(m),
                                 nperseg=m, noverlap=m-m//2,
                                 nfft=1 << (m-1).bit_length(),
                                 detrend="constant", scaling="density")
                    actual = welch_psd(tuple(values), 128)
                    np.testing.assert_array_equal(actual.frequencies_hz, f)
                    np.testing.assert_allclose(actual.power_uv2_per_hz, p,
                                               atol=1e-10, rtol=1e-10)
                    self.assertTrue(np.all(np.asarray(actual.power_uv2_per_hz) >= 0))
                    np.testing.assert_allclose(band_power(actual, 8, 13),
                        p[(f >= 8) & (f <= 13)].sum()*(f[1]-f[0]),
                        atol=1e-10, rtol=1e-10)

    def test_inclusive_band(self):
        self.assertEqual(band_power(Spectrum((7.,8.,9.,13.,14.), (0.,2.,3.,5.,0.)), 8, 13), 10.)

    def test_invalid_inputs(self):
        for samples, rate in [([0.]*7,128), ([0.]*8,0), ([0.]*8,-1),
                              ([0.]*8,float("nan")), ([0.]*8,float("inf")),
                              ([0.]*7+[float("nan")],128),
                              ([0.]*7+[float("inf")],128)]:
            with self.subTest(rate=rate, samples=samples):
                with self.assertRaises(ValueError):
                    welch_psd(samples, rate)
        for duration in (0,-1,float("nan"),float("inf")):
            with self.assertRaises(ValueError):
                welch_psd([0.]*8,128,segment_seconds=duration)

def direct_dft_reference(values, rate):
    """Slow, independent two-sided DFT, folded into a one-sided spectrum.

    Also return the window-normalized time-domain power from Parseval.
    No FFT or scipy.signal.welch is used in this reference.
    """
    length = min(len(values), 2 * rate)
    nfft = 2 ** math.ceil(math.log2(length))
    hop = length // 2
    window = [math.sin(math.pi * j / (length - 1)) ** 2 for j in range(length)]
    weight = math.fsum(w * w for w in window)
    starts = list(range(0, len(values) - length + 1, hop))
    powers = [[] for _ in range(nfft // 2 + 1)]
    time_powers = []
    for start in starts:
        segment = values[start:start + length]
        center = math.fsum(segment) / length
        tapered = [(x - center) * w for x, w in zip(segment, window)]
        time_powers.append(math.fsum(x*x for x in tapered) / weight)
        two_sided = [
            abs(sum(x * cmath.exp(-2j * math.pi * k * j / nfft)
                    for j, x in enumerate(tapered))) ** 2 / (rate * weight)
            for k in range(nfft)
        ]
        for k, entries in enumerate(powers):
            mirror = (-k) % nfft
            entries.append(two_sided[k] if mirror == k
                           else two_sided[k] + two_sided[mirror])
    return ([rate * k / nfft for k in range(len(powers))],
            [math.fsum(entries) / len(starts) for entries in powers],
            math.fsum(time_powers) / len(starts))


class IndependentSpectralOracle(unittest.TestCase):
    def test_direct_dft_and_parseval(self):
        max_psd_error = max_power_error = 0.0
        count = 0
        for rate in (32, 64, 100):
            for n in (rate + 3, 2 * rate, 4 * rate + 5):
                t = [j / rate for j in range(n)]
                cases = {
                    "constant": [13.0] * n,
                    "nyquist": [(-1.0)**j for j in range(n)],
                    "impulse": [5.0 if j == n//3 else 0.0 for j in range(n)],
                    "mixed": [3.0*math.sin(2*math.pi*8*x)
                              + 2.0*math.cos(2*math.pi*13*x) + 0.1*x for x in t],
                }
                for name, values in cases.items():
                    with self.subTest(rate=rate, n=n, signal=name):
                        freq, ref, expected_power = direct_dft_reference(values, rate)
                        actual = welch_psd(values, rate)
                        np.testing.assert_array_equal(actual.frequencies_hz, freq)
                        np.testing.assert_allclose(actual.power_uv2_per_hz, ref,
                                                   atol=1e-10, rtol=1e-10)
                        full_power = math.fsum(actual.power_uv2_per_hz) * (freq[1]-freq[0])
                        self.assertTrue(math.isclose(full_power, expected_power,
                                                     abs_tol=1e-10, rel_tol=1e-10))
                        max_psd_error = max(max_psd_error, max(abs(a-r) for a,r in
                                             zip(actual.power_uv2_per_hz, ref)))
                        max_power_error = max(max_power_error, abs(full_power-expected_power))
                        count += 1
        self.assertEqual(count, 36)
        print(f"direct_dft_cases={count}; max_psd_error_uv2_per_hz={max_psd_error:.9e}; "
              f"max_parseval_error_uv2={max_power_error:.9e}")


if __name__ == "__main__":
    unittest.main()
