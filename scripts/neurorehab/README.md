# Neurorehabilitation GLMM calibration and sensitivity

## Provenance

The E1.18 source is archived unchanged. Its SHA-256 is
75608fa31e4dddde623abc09f8acf7230034a0fdd137332cce10f77e9e8ddff2.
The author supplied the full calibration JSON and console report on 2026-12-18.
calibration_e118.json transcribes all 15 configurations and recomputes exact
binomial confidence intervals; the original SQLite checkpoint was not supplied.
The reported execution used Python 3.13, NumPy 2.2.6, SciPy 1.15.3 and
statsmodels 0.14.5, seed 20261218, effect 0.4. Fifteen configurations x three
phases x 10,000 replicates = 450,000 reported fits, zero reported failures.

| Manuscript | Analysable N | Reported power | Reported alpha | Recruitment candidate at 15% loss |
|---|---:|---:|---:|---:|
| MSC-APH-P02 | 60 | 0.9011 | 0.0530 | 80 |
| MSC-AGN-P01 (arc-xr) | 60 | 0.8764 | 0.0442 | 80 |
| MSC-AD-P01 | 60 | 0.8917 | 0.0478 | 80 |
| MSC-STROKE-P02 | 120 | 0.8813 | 0.0527 | 160 |

The candidates round N/0.85 up to the next multiple of 20. The separate
proposed pilot of 20 per clinical manuscript is excluded from power and
must not be treated as confirmatory data.

## Execute

From this directory, with Python 3.13 and the versions above:

    python -m pip install numpy==2.2.6 scipy==1.15.3 statsmodels==0.14.5
    python glmm_e118.py --workers 16 --replications 10000 --db calibration.sqlite --out calibration.json
    python glmm_e119_sensitivity.py --workers 16 --replications 10000 --db sensitivity.sqlite --out sensitivity.json

Run the sensitivity command again with the same arguments to resume. Outputs
and databases are local, not participant data. Do not mix checkpoint files
with unrelated experiments. The sensitivity runner keys checkpoints by code
and calibration hashes, software versions, seed, project, scenario and phase.
It evaluates fixed E1.18 critical values on new null and alternative streams.
The primary response to changed type-I error is recalibration, not adjusting
a threshold using alternative results.

Each project has its first qualifying N held fixed. One-factor scenarios
change beta, participant or item SD, number of trials, or MCAR trial loss.
AGN additionally varies observable interface failure; the joint adverse
scenario combines several deviations. Participant dropout is accounted for
in the recruitment calculation, not simulated in this runner. Missingness
dependent on outcome, random slopes, period carryover, fatigue and actual
transfer endpoints require additional generators. The conditional
logit contrast and marginal risk difference are distinct estimands.

## Verification and interpretation

sensitivity_smoke.json records 12 replicates per null and alternative in
three scenarios across four projects (288 fits; no fit failures). Its
estimates are smoke-test outputs only, not qualified power or calibration.
The smoke run used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, statsmodels
0.14.5. A separate all-scenario smoke run (all_scenarios_smoke.json) executed 37 project/scenario combinations with two replicates per null and alternative (148 fits, zero failures). The two smoke runs overlap in their seed streams and must not be pooled as independent evidence. Checkpoint replay with a different worker count reproduced the 12-replicate JSON byte for byte. The author reported completion of all 37 combinations on Andromeda on 2026-12-19 (37 combinations x two phases x 10,000 = 740,000 fits).
The design is prospective; no participant data or clinical effects are
claimed. Do not apply these thresholds to the other four manuscripts.

## E1.20 full sensitivity console report

The author provided the terminal output, retained in sensitivity_e119_console.txt. Run `python summarize_sensitivity_console.py` in this directory to reconstruct the exact Clopper–Pearson intervals in sensitivity_e119_console.json. Of 37 combinations, 31 meet the alpha interval criterion, 21 meet the power interval criterion and 18 meet both. The four reference combinations meet both. This is a rate-only evaluation: the raw JSON and SQLite were not provided, so fit failures, runtime hashes and final qualification flags remain unknown. The reported rates already use the conservative failure accounting of the runner if the archived source was executed unchanged.

At beta 0.3 or 0.2, none reaches the power criterion at the current N and 20 trials. Forty trials at beta 0.4 produce power above 0.99 for each project, but the fixed stroke threshold fails the alpha interval gate. Do not extrapolate to 40 trials at smaller effects without new simulations. Recalibrate independent null threshold per N and trial count; validate on independent null and alternative streams, including loss and adverse scenarios. Keep recruitment candidates unchanged pending this work and assessment of fatigue and session burden.

## E1.21 design optimization

The original author-provided E1.18 file is archived as
`calibration_e118_author.json` (SHA-256
`b79f9bce70267dde2e1183c214dd906373eaa49376af0594b00ca76bbd5ffe70`).
All 15 rows and the configuration match the reconstructed report; the
maximum difference in confidence-interval endpoints is 1.06e-15.
All reported E1.18 fit failures are zero. Keep the reconstructed file in
place to preserve E1.19 checkpoint provenance. The E1.19 raw sensitivity
JSON is a different file and remains outstanding.

Run from this directory on Andromeda:

    python glmm_e121_optimize.py --workers 8 --screen 200 --validate 10000 --budget 600 --db optimize_e121.sqlite --out optimize_e121.json

To run only the initial screen, add `--screen-only`; remove that flag to
resume and independently validate the shortlisted designs. Keep the same
DB, code and seed. The full grid defaults to N=40,60,80,100,120,160,200
for APH, AGN and AD, and N=60,80,100,120,160,200,240 for STROKE.
Both 20 and 40 total trials per person are considered. For a custom
grid use e.g. `--grid 40 60 80 100 120 --trials 20 40`.

For each design, use the same generator and VB-GLMM as E1.19. Independently
estimate the 95th percentile of the absolute test statistic under the null
and evaluate type-I error on new null samples. Reuse that null result for
beta 0.20, 0.30 and 0.40, rather than recalibrating for each alternative.
Screen 56 designs with 200 replicates in five streams (56,000 fits).
For each effect select up to two candidates: minimum N and minimum planned
main-trial workload, among candidates meeting heuristic screen criteria.
If none meets the screen criteria, validate the largest observed power
candidate as a fallback; it has no implied qualification.
A finalist has nine independent validation streams of 10,000 fits each:
one calibration, two null and six alternatives across MCAR loss 0 and 0.15.
Every finalist uses its own threshold; the no-loss threshold is also
stress-tested at 15% trial loss. No recalibration on alternative data.

Qualification requires zero fit failures, alpha 95% exact interval inside
[0.04,0.06], and lower 95% power bound >=0.80 in both loss conditions.
The screen is only a heuristic; the final Pareto frontier covers validated
finalists, not the entire grid. A missing frontier does not prove that no
feasible design exists. Independent reconfirmation of the chosen design
with a new seed is recommended after selection.

Report candidate recruitment as N/0.85 rounded up to 20; add a separate
20-person pilot per study. Minimize recruitment and trials per person
without collapsing them into an arbitrary weighted score. The portfolio
frontier also minimizes total recruited people and scheduled main trials
subject to a 600-person cap for the four modeled studies, including pilots.
This is a planning assumption, not a confirmed allocation for all eight
manuscripts. Participant attrition and within-person MCAR are distinct.
The model does not simulate fatigue, random slopes, informative dropout or
clinical minimum important effects; beta values are hypothetical.
Do not freeze a clinical protocol or guarantee adequacy from simulations.

Local smoke evidence: eight screened designs and seven independently validated finalists at B=4 in each stream, 412 actual VB-GLMM fits, zero failures. All four projects exercised. Replay using 2 instead of 8 workers produced byte-identical JSON. No configuration is qualified at B=4. Two separate numerical orchestration tests with mocked GLMM fits also pass; they test seed separation, checkpointing, Pareto selection and recruitment budget only.


### E1.21 process-pool recovery (Windows)

An abrupt worker exit reported on Andromeda produced BrokenProcessPool after
seven completed screening designs. The native/OS cause has not been established.
The scheduler now limits outstanding tasks, commits every 16 results, flushes
partial batches on exceptions, and recycles the pool after at least 1,024 completed
fits. A broken pool is restarted at half the workers (minimum one) with at
most four retries per batch. Only results not yet yielded are retried; the
GLMM, random streams, threshold and qualification rules are unchanged.

For the existing pre-recovery SQLite database, back it up while the runner
is stopped and use:

    python glmm_e121_optimize.py --workers 8 --screen 200 --validate 10000 --budget 600 --resume-e121 --db optimize_e121.sqlite --out optimize_e121.json

Keep the same seed and NumPy/SciPy/statsmodels versions. The explicit legacy
resume flag accepts exactly one matching database configuration, with source
hashes checked against archived LF/CRLF variants. JSON records both the
executing code configuration and the checkpoint configuration. Use the same
flag on future restarts of this legacy DB; omit it for a fresh database.
Do not delete the previous DB if the compatibility check fails.
The completed screening lines may be printed again from the checkpoint;
they do not imply recomputation. Uncommitted/in-flight fits may be retried.

Local verification: five orchestration tests pass, including a real abrupt
worker exit using the spawn start method (4 workers reduced to 2, all 24
results delivered in order), partial-batch persistence, and legacy key
validation. Replay of a copy of the archived 412-fit smoke database produced
identical project and portfolio results with no extra database rows.
An additional fresh 28-fit VB-GLMM smoke run had zero recorded failures.
This does not validate the full 10,000-fit runs on Windows or establish power.


### E1.21.2 full-process supervision

The author reported 14 completed APH screening designs and one full
validation at N=40, 40 trials. The console returned without the remaining
projects. This is not a complete E1.21 result. The cause of the exit is unknown.

Stop the previous runner before starting the supervisor. Keep the existing
SQLite file and back it up while no process writes to it. Run:

    python run_e121.py --workers 4

The supervisor launches the unchanged optimizer with 200 screening and
10,000 validation replicates, a 600-person budget and the legacy resume flag.
It logs output and exit codes to optimize_e121.json.log. A premature
successful exit or native crash triggers a bounded restart with fewer
workers. A normal Python error or user interruption stops the supervisor.
It checks that a new report contains all four completed projects and their
portfolio results before reporting success. It does not change statistical
qualification rules. Do not start multiple runners against the same DB.
For a new checkpoint configuration only, use --fresh.

Local process tests: four passed, including a real subprocess that exits
early after a SQLite commit, then resumes at half the workers. Additional
tests cover native exit code classification, retry limits and incomplete
reports. These tests run with the standard library only. Windows native
crash diagnosis and full simulation remain outstanding.


## E1.22 interim Pareto evaluation (23 December 2026 snapshot)

The author supplied [the partial E1.21 report](optimize_e121_partial_20261223.json),
archived as a JSON reserialization. It reports 22 screened designs and three
full APH validations (292,000 planned fit attempts represented by the completed
report entries). APH has finished its three finalists. AGN has eight of 14
screen designs; AD and STROKE are absent. The global portfolio is empty.
The SQLite checkpoint was subsequently audited in E1.22.1; see below.

All 168 recorded exact binomial confidence intervals were recomputed with
SciPy (maximum absolute endpoint difference 9.44e-16). All 18 full-validation
condition qualification flags agree with the unchanged E1.21 rule.

For beta 0.40, APH has two nondominated validated designs: N=40 with 40
total trials (60 recruits plus 20 pilot; 2400 scheduled main trials), and
N=80 with 20 total trials (100 recruits plus 20 pilot; 2000 scheduled main
trials). Their worst-case lower 95% power bounds are 0.9136 and 0.9212.
Neither qualifies for beta 0.20 or 0.30. At N=120 with 40 trials, power for
beta 0.20 is 0.8980 without loss and 0.8446 with 15% MCAR trial loss.
Nevertheless this design fails the unchanged zero-failure rule: five
calibration failures, two failures in each independent null stream, and
12 failures across the six alternative streams. Do not repair these by
dropping failed replications or silently changing the qualification rule.

This is an interim appraisal of the reported synthetic results, not a
decision on recruitment, clinical estimand or protocol. The baseline
candidate and study decisions remain unchanged. Continue the existing
checkpoint on Andromeda; rerun the full optimizer with its existing seed,
model sources and environment. Investigate recorded error classes before
changing numerical estimation. A fresh confirmation and actual protocol
mapping are required before a final choice. The archived dated snapshot
does not overwrite the live optimizer output or SQLite database.


### E1.22.1 checkpoint reconstruction and deterministic VB diagnostic

The author supplied the SQLite snapshot dated 23 December. Its SHA-256 is
`b1ac622abbdf9aed2a6589fa22f9217cbf6088e1c9a03d1174dfe9cb4cd09c3b`.
The read-only audit found 292,176 rows under one configuration, passed SQLite
quick_check, and reconstructed all 25 complete report designs, including
the APH frontiers. The extra 176 records are the unfinished AGN N=120,
20-trial screening calibration. There are 33 original errors (21 APH
validation, 12 APH screening), all with the same generic error string.
The raw database remains with the author; do not commit it.
The report and full failure identifiers are in [audit_e122.json](audit_e122.json).

Run the read-only audit with the author snapshot and original JSON:
```
python audit_e122.py --db optimize_e121.sqlite --report optimize_e121_partial_20261223.json --out audit_local.json --replay --workers 4
```

The optimizer's original data streams are deterministic, but statsmodels
0.14.5 defaults to a random initialization of VB log standard deviations
using NumPy's global RNG. A data seed alone does not determine that start.
With fixed initialization (mean zero, SD exp(-0.5)), all 33 failed data
seeds were re-estimated successfully by BFGS and L-BFGS-B on Linux, using
Python 3.12.16 and the same NumPy/SciPy/statsmodels versions. Maximum
absolute gradient was 8.8521e-6 for BFGS and 0.3651 for L-BFGS-B; maximum
absolute fixed-effect difference between methods was 0.000161. These
targeted replays are diagnostic, not replacement results or proof of
why each historical fit failed. Prefer the fixed-start BFGS route for
a new independently calibrated run.

Opt-in fixed initialization in the optimizer leaves the legacy resume
path available and uses an explicit configuration key. Never reuse
legacy estimates for the deterministic method. Use a new seed, database
and output:
```
python glmm_e121_optimize.py --deterministic-vb --seed 20261230 --workers 4 --screen 200 --validate 10000 --budget 600 --db optimize_e122.sqlite --out optimize_e122.json
```
Use the same command for subsequent resumes of the new DB. Do not pass
--resume-e121. Keep the existing legacy database and output unchanged.
Six orchestration tests pass. Two fresh smoke runs (28 fits each, one
and two workers) produced identical JSON with zero fit failures.
These are not full calibration or power evidence. The full four-project
10,000-replication run is still outstanding; no portfolio allocation or
clinical protocol decision is made.
