# T03: offline technical validation, 2026-12-03

Synthetic configuration only. No playback, physical measurement or participant exposure. The fixture parameters are engineering choices, not a clinical dose.

Digital acceptance: identical dimensions, even alternating channel assignments, exact integer sample markers, silence in C and between pulses, equal cumulative channel and total squared-sample energies in A/B within numerical tolerance, peak ratio sqrt(2), identical normalized single-pulse spectra. Verify both starting sides and reject malformed configuration. Sample markers are planned times, not measured playback timestamps.

Physical acceptance remains NOT_VERIFIED. Before any exposure: independent calibrated ear simulator/coupler appropriate for the headphones, documented calibration and uncertainty, device/OS/audio-route/configuration identification, measured per-ear equivalent and peak sound levels with stated weighting and duration, channel isolation, spectral comparison, level/dose limits and tolerances approved before measurement, independent synchronized acquisition of acoustic onset/offset and monotonic application markers, repeated latency/jitter/drift checks, failure/stop handling. No digital full-scale-to-SPL conversion without calibration. No physical PASS from missing values or a simulated recording. Subjective salience/tolerability requires a separate authorized feasibility procedure. No participant readiness until all applicable safety and ethics gates pass.

Run the fixture with Python and NumPy: python analysis/t03_audio_fixture.py from the manuscript directory. E2: add and run automated tests, then document exact evidence. T03 remains open.
