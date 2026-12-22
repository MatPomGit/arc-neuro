# Roadmap

| Task | Acceptance | Status |
| --- | --- | --- |
| E0.1 | Compare dynamic IRT (Wang et al. 2013, DOI 10.1214/12-AOAS608, sections 2–5) and joint speed/accuracy modeling (van der Linden 2007, DOI 10.1007/s11336-006-1478-z); conditional conceptual feasibility of within-session decomposition. | Drafted, not a validated state measure |
| E1 | Freeze primary contrast, simulation grid, known/estimated calibration regimes, sample precision and practical identifiability threshold. | Planned |
| E2 | Python reference filter; test normalization, prefix equivalence, null state and grid refinement. | Planned |
| E3 | Reproduce independent recovery and stress runs, coverage and error correlations. | Planned |
| E4–E8 | Review scientific interpretation, PDF and journal fit; empirical validation separate. | Planned |

Exploratory E2/E3 subset executed: 11,520 filter fits, prefix/missing-time/zero-state/refinement checks PASS. State RMSE nominal response-only 0.3936, time-only 0.2897, joint 0.2875; incorrect loading sign joint 0.6169; no-state joint false variation RMS 0.1746. Preserve time-only comparator and calibration stress.

Next: freeze independent computational validation and calibrate unknown parameters, including the direction of time loading. GO for concept development only; no human study authorized.
