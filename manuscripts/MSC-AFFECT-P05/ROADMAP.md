# ROADMAP — MSC-AFFECT-P05

Konsolidacja treści Issues 63–70, 2026-11-30. [Projekt](study.md), [manuskrypt](main.tex). Issues pozostają źródłem bieżących statusów i dowodów; checklisty są migawką zakresu. Status NOT_VERIFIED; następne zadanie: pierwsze nieukończone po weryfikacji aktualnych komentarzy, PR i zgód. Historyczne odnośniki wyłącznie jako proweniencja; nowe raporty przy manuskrypcie, w results/, analizy w analysis/. Nie zmienia statusu naukowego.

## Zakres i bramki · [#63](https://github.com/MatPomGit/arc-neuro/issues/63)

**Publication track P05.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P05-hand-workload.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
Leap exact revision/version verified before integration; N=1–3 randomized motor-demand-matched tasks.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Verify Leap tracking software/hardware and permissions
- [ ] JRA-2: Implement feature extraction, quality and controlled tasks
- [ ] JRA-3: Run counterbalanced N-of-1 sessions
- [ ] JRA-4: Analyze motor confounds/uncertainty and manuscript

### Acceptance / G0–G4 publication gates
Incremental task-demand information above movement-only controls, cross-session tests and tracking failure analysis.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not close issue because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0 · [#64](https://github.com/MatPomGit/arc-neuro/issues/64)

### Paper milestone P05-M0 · Feasibility, novelty and evidence audit
**Parent issue:** [Issue 63](https://github.com/MatPomGit/arc-neuro/issues/63) · **Protocol:** [study.md](study.md)
**Scope:** movement-confound-controlled hand kinematics as task-demand proxy. **Prospective local participants:** Leap Motion N=1–3 staff only.
**Priority:** P0 critical foundation.

**Objective:** Audit Leap hardware pipeline and disentanglement gap.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Review hand kinematics, dual task and workload proxy literature
- [ ] Verify exact Leap hardware revision and compatible Ultraleap LeapC/Gemini software rights
- [ ] Identify motion intensity, task familiarity, hand dominance and tracking occlusion as confounds
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
docs/literature/P05-evidence.md + Leap access report. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Physical device usable under permitted SDK and novel confound-control hypothesis defensible.

### Dependencies
Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) device generation+SDK licence, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) human-study review, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) capture.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1 · [#65](https://github.com/MatPomGit/arc-neuro/issues/65)

### Paper milestone P05-M1 · Pre-registered experimental protocol
**Parent issue:** [Issue 63](https://github.com/MatPomGit/arc-neuro/issues/63) · **Protocol:** [study.md](study.md)
**Scope:** movement-confound-controlled hand kinematics as task-demand proxy. **Prospective local participants:** Leap Motion N=1–3 staff only.
**Priority:** P0 critical foundation.

**Objective:** Freeze motor-balanced within-person task protocol.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Design task pairs with matched movement count/path/gesture and differing cognitive instructions
- [ ] Randomize sequence; specify repeated days, optional N<=3 and negative motor-only control
- [ ] Choose primary incremental held-out task performance after controlling motion velocity/path
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and task scripts. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Counterbalancing, motor controls and appropriate proxy language predefined.

### Dependencies
Previous publication gate P05-M0 (tracked in this paper's epic). Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) device generation+SDK licence, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) human-study review, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) capture.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2 · [#66](https://github.com/MatPomGit/arc-neuro/issues/66)

**Publication:** [Issue 63](https://github.com/MatPomGit/arc-neuro/issues/63). **Milestone:** P05-M2, reproducible data/instrument layer. **Depends on:** [Issue 65](https://github.com/MatPomGit/arc-neuro/issues/65) (M1) and common [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) where relevant.

### Implementation (each checkbox a reviewable JRA)
- [ ] Verify precise Leap generation, compatible local SDK/firmware, rights and coordinate units before capture
- [ ] Create time-stamped hand-joint tracking, dropped-frame/occlusion/handedness QA and unit conversion checks
- [ ] Build matched-movement task markers and synthetic missing-joint tests
- [ ] Add user-run commands, reproducible QA and local tests to a focused PR

### Deliverables
Versioned code and test fixtures in `src/`, `tests/`, `configs/` or `apps/` and a results/QA design in `results/P05-data-qa.md`.

### Acceptance / go-no-go
Instrumented pipeline with real measured confidence/units and compliant local data minimization. Document provenance, measured (not assumed) sensor compatibility, time semantics and missingness. Only approved, licensed sources; N<=3 prospective staff; never commit sensitive raw signals. No paid dependencies. **Do not close with documentation alone where working software is required.**

## M3 · [#67](https://github.com/MatPomGit/arc-neuro/issues/67)

**Publication epic:** [Issue 63](https://github.com/MatPomGit/arc-neuro/issues/63). **Milestone:** P05-M3 (frozen engineering baselines). **Prerequisite:** [Issue 66](https://github.com/MatPomGit/arc-neuro/issues/66) (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/#3 audit.

### Work units
- [ ] Extract hand path length, velocity, gesture count and movement duration baselines
- [ ] Fit matched-condition task classifiers/regressors with day-held-out evaluation
- [ ] Quantify tracking dropout, motor confounding and uncertainty across sessions
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P05-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Baseline makes simple movement explanations testable before claiming cognitive information. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4 · [#68](https://github.com/MatPomGit/arc-neuro/issues/68)

**Publication epic:** [Issue 63](https://github.com/MatPomGit/arc-neuro/issues/63). **Milestone:** P05-M4 (original technical contribution). **Depends on:** [Issue 67](https://github.com/MatPomGit/arc-neuro/issues/67) (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement pose entropy, jerk and temporal-feature quantification using SI units
- [ ] Fit train-only adjustment for path length, speed, gesture identity and occlusion
- [ ] Test cross-task incremental prediction beyond matched motion-only controls
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P05-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** Incremental contribution measured without wrongly attributing kinematics to hidden cognition. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5 · [#69](https://github.com/MatPomGit/arc-neuro/issues/69)

**Publication epic:** [Issue 63](https://github.com/MatPomGit/arc-neuro/issues/63). **Milestone:** P05-M5 (validation, ablations and research gates). **Depends on:** [Issue 68](https://github.com/MatPomGit/arc-neuro/issues/68) (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/#2/#4 as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Run approved N=1–3 matched motor/cognitive condition sessions on multiple days
- [ ] Ablate jerk/pose entropy/velocity, test held-out task/day and tracking dropout
- [ ] Compare task label permutation and motor-only null, report session-level CIs
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P05-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** Evidence separates motor/task effects from any proposed workload proxy; no unsupported cognitive diagnosis. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6 · [#70](https://github.com/MatPomGit/arc-neuro/issues/70)

**Publication epic:** [Issue 63](https://github.com/MatPomGit/arc-neuro/issues/63). **Milestone:** P05-M6 (submission-ready artifact, not a submission claim). **Depends on:** [Issue 69](https://github.com/MatPomGit/arc-neuro/issues/69) (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Document Leap model/version, coordinate reference and per-joint tracking QA
- [ ] Publish counterbalanced protocol, motor controls, task/day held-out results and CIs
- [ ] Provide tests/reusable scripts, data access/privacy, novelty and journal-fit review
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P05-reproducibility.md`, `docs/literature/P05-evidence.md`.

**Acceptance:** Claim only measured motor-residual predictive utility, no latent workload diagnosis. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.
