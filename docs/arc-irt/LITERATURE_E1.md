# MSC-IRT: E1.0 literature audit

17 December 2026. Targeted search, not a systematic review. Selected sources verified at abstract/metadata level on 2026-12-17; novelty remains provisional. Ulitzsch DOI in initial table is an unverified candidate, not used in manuscripts.

| Paper | Prior art | Candidate contribution |
|---|---|---|
| P03 | Man et al. (2022), doi:10.1177/01466216221089344: joint accuracy, time and gaze counts; Ulitzsch et al. (2020), doi:10.1080/00273171.2019.1643699: response/omission modeling | Independently calibrated sensor-quality mixture likelihood, graceful fallback and sensitivity to informative sensor loss |
| P04 | Wang et al. (2013), doi:10.1214/12-AOAS608: dynamic IRT state-space models | Online separation of stable trait and transient within-session state, with explicit identifiability and latency evaluation |
| P06 | Makransky and Glas (2013), doi:10.1016/j.measurement.2013.06.020: group-specific DIF in CAT | Budget-matched transfer from 2D to XR using regularized interface-specific item shifts |
| P08 | Liu et al. (2026), doi:10.7333/2602-1301001: time-aware adaptive selection | Posterior variance reduction with uncertain cognitive state, workload constraints and pause/stop actions |

## Decisions
P03 owns sensor observation reliability; P04 owns temporal latent inference; P06 owns interface calibration; P08 owns sequential policy. No duplicate contribution claims. Compare P03 with ungated joint models and response-only fallback; P04 with existing dynamic IRT, not only static EAP; P06 with group DIF and separate calibration at identical XR calibration budget; P08 with time-aware CAT and identical constraints without state. All started tests enter policy evaluation. Synthetic truth is not empirical cognitive validity.

## Search record
Queries: item response theory eye tracking response time joint model measurement error missing data psychometrics; dynamic item response theory state space cognitive assessment Wang 2013; virtual reality computerized assessment measurement invariance differential item functioning Makransky Glas; computerized adaptive testing cognitive fatigue response time constrained item selection Bayesian.

Next: targeted XR-specific and state-aware CAT searches, full-text extraction, backward/forward citation tracing, overlap audit against ARC-NEURO and ARC-XR. No claim of first-ever method. No recruitment or results.

## E1 iteration 2
All four main.tex files now include related work, contribution boundaries and printed APA bibliographies. Verified sources: Man et al. 2022 (10.1177/01466216221089344), Holmqvist et al. 2012 (10.1145/2168556.2168563), van der Linden 2007 (10.1007/s11336-006-1478-z), Wang et al. 2013 (10.1214/12-AOAS608), Makransky and Glas 2013 (10.1016/j.measurement.2013.06.020), van der Linden 2008 (10.3102/1076998607302626), Liu et al. 2026 (publisher URL https://www.jcatpub.net/index.php/jcat/article/view/135). Liu DOI in initial table not independently confirmed; use publisher URL. Search also located XR/PC cognitive assessment comparison PMID 41056132, candidate for next iteration. Full-text systematic screening, internal ARC overlap and compilation remain pending. No empirical results.

## E1 iteration 3: internal overlap
Screened manuscript indexes of arc-neuro, arc-ai, arc-xr and arc-robo; read eight study plans. ARC-MUSIC excluded from changes and not screened in this iteration.

| IRT | Related project | Boundary |
|---|---|---|
| P03 | EYE-P02; AFFECT-P02; POLICY-P02 | EYE owns quality calibration; AFFECT owns supervised affect prediction; POLICY owns intervention-induced missingness bounds. IRT owns latent response likelihood and recovery. |
| P04 | FAT-P01; AFFECT-P03 | FAT owns empirical fatigue effects; AFFECT owns between-session supervised drift. IRT owns within-session latent trajectory identifiability. |
| P06 | AR-P27 | AR owns HUD watchdog and replay; IRT owns item calibration transfer and held-out response prediction. |
| P08 | POLICY-P01; ADHD-P07 | POLICY owns cross-domain abstention costs; ADHD owns randomized intervention effects. IRT owns sequential item selection and measurement precision. |

P08 must compare engagement-aware CAT (doi:10.1186/s40536-023-00177-5), not claim first use of engagement. Choe et al. (2018), doi:10.3102/1076998617723642, motivates exposure and overlap reporting. P06 must distinguish ecological validity from invariance: Miskowiak et al. (2022), doi:10.1016/j.jpsychires.2021.12.002. These sources verified via publisher abstracts. No duplicate data or results claims; shared infrastructure is not a second contribution. Screening is targeted, not exhaustive. Compilation and CI still require evidence.
