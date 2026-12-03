# T03: offline technical validation, 2026-12-03

Synthetic configuration only. No playback, physical measurement or participant exposure. The fixture parameters are engineering choices, not a clinical dose.

Digital acceptance: identical dimensions, even alternating channel assignments, exact integer sample markers, silence in C and between pulses, equal cumulative channel and total squared-sample energies in A/B within numerical tolerance, peak ratio sqrt(2), identical normalized single-pulse spectra. Verify both starting sides and reject malformed configuration. Sample markers are planned times, not measured playback timestamps.

Physical acceptance remains NOT_VERIFIED. Before any exposure: independent calibrated ear simulator/coupler appropriate for the headphones, documented calibration and uncertainty, device/OS/audio-route/configuration identification, measured per-ear equivalent and peak sound levels with stated weighting and duration, channel isolation, spectral comparison, level/dose limits and tolerances approved before measurement, independent synchronized acquisition of acoustic onset/offset and monotonic application markers, repeated latency/jitter/drift checks, failure/stop handling. No digital full-scale-to-SPL conversion without calibration. No physical PASS from missing values or a simulated recording. Subjective salience/tolerability requires a separate authorized feasibility procedure. No participant readiness until all applicable safety and ethics gates pass.

Run the fixture with Python and NumPy: python analysis/t03_audio_fixture.py from the manuscript directory. Run tests from the analysis directory: python -m unittest -v test_t03_audio_fixture. T03 remains open.

## E4 local regression evidence (2026-12-03)

Python 3.13.5 / NumPy 2.3.5: 10 tests passed in 0.155 s. Local tested Git blob IDs: generator `3e190708992396f24b190badeb8c059f04f776dc`, tests `59ae0fec1fcdbb98f4ed08b5c89ecc95816727fc`, configuration `71517c562cb2ff77429b2fa8be22e242060d06fa`. Digital squared-sample energy per channel A/B approximately 35.9925, C zero; peak FS A 0.09997633537, B 0.07069394470. No hardware evidence. Input limits are computational guards, not safe listening thresholds.
