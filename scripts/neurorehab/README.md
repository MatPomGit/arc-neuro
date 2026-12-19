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
