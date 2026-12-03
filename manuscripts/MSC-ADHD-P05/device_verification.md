# Muse S Athena research-device verification record

Status: initial verification dated 2026-09-28. Recheck immediately before acquisition implementation and again before participant recruitment.

## Verified from current official Muse sources

The current Muse S Athena product page states that the headband records real-time brainwave activity and uses seven EEG sensors.

The current official product listing indexed on 2026-09-28 reports:

- EEG sampling rate: 256 Hz;
- sample resolution: 14 bits/sample;
- seven EEG sensors.

Muse also describes Athena as combining EEG with fNIRS and other physiological/motion sensing. The EEG paper deliberately does not make fNIRS a primary measurement channel.

The official Muse developer page states that the Muse SDK can provide access to Muse sensor data and manages Bluetooth acquisition. It also explicitly instructs academic and clinical researchers to contact Muse Research Partners for the appropriate research tools and licenses.

## Do not infer from older Muse generations

The repository must not copy electrode names, channel count conventions, reference montage, packet format, quality metrics, or timestamp semantics from Muse S Gen 2 or Muse 2 and assume that they are identical for Athena.

Before implementation, obtain Athena-specific research documentation and freeze:

- raw EEG channel labels and physical locations;
- reference and ground scheme;
- exact raw EEG units and scale conversion;
- sampling/timestamp semantics;
- packet sequence/dropout representation;
- contact/quality indicators;
- accelerometer/gyroscope channels available with the research interface;
- Bluetooth buffering behavior;
- Android integration method;
- whether raw EEG and research timestamps are available directly on the target Athena firmware;
- permitted storage/export formats;
- license terms for academic research and publication.

## Current integration gate

No participant EEG data should be collected for this study until all items above are resolved in a versioned acquisition specification.

The public product and developer pages are sufficient to justify the study concept, but they are not sufficient to freeze an acquisition pipeline.


## Proposed bench acceptance procedure (T1, 2026-12-03)

This procedure is prospective, not a frozen acquisition specification or authorization to acquire data.

1. Record device firmware, SDK version, acquisition platform, channel mapping, reference, units and scale conversion from authorized documentation; verify against a known input where technically supported. Retain the documentation version and licensing decision.
2. Use independent reference events observable by both timing systems, with documented reference uncertainty. Record sample timestamps separately from host receipt timestamps. Distribute paired events over the intended session duration and repeat in independent sessions. Treat clock resets as separate segments; do not interpolate across resets.
3. Fit t_ref = alpha + beta * t_EEG on calibration pairs only; evaluate absolute residuals on disjoint validation pairs distributed throughout each segment. Report count, median, P95, maximum, offset and drift (beta - 1) * 1e6 ppm, along with reference uncertainty and residuals over elapsed time. Do not equate transport latency with sample-clock error.
4. Quantify expected and observed unique sample counts per channel and segment from documented counters and timestamp semantics. Report duplicates, reorderings, missing samples, missing packets where identifiable, gap durations and usable window coverage. Do not infer packet loss solely from arrival intervals or silently interpolate missing samples.
5. Before measurement, specify session duration, independent event count, uncertainty budget and numerical acceptance thresholds justified by the event timing resolution and recovery analysis. The existing synthetic 10 ms parameter is not a hardware acceptance threshold. Report all failures and unavailable metrics; do not tune thresholds after inspection.
6. Technical GO requires documented authorized access, units and timing semantics, completed independent bench measurements and all prespecified acceptance criteria met. Otherwise record PARTIAL/BLOCKED with reasons. Participant acquisition additionally requires separate applicable approvals.

Evidence record: device/interface versions; reference method and uncertainty; calibration/validation counts; timing and integrity metrics per session; threshold justification; test environment and exact analysis revision; decision. No participant identifiers or raw EEG in the public repository.

Current status: NOT_RUN (physical qualification); no numerical hardware acceptance thresholds are frozen. Existing synthetic tests are not repeated or promoted to device evidence.
