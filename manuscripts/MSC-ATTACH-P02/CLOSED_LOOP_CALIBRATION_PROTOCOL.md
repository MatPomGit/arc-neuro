# M02: pilot of full closed-loop paired-loss interval calibration

Migration status: source code and compact historical outputs are now present in ARC Neuro. CI has tested the migrated code; the independent full calibration remains unexecuted.


Status: **implemented, not yet executed on the full intended grid**.
This is *prospective method-development work*, not preregistered confirmation.

The prior distribution-only study established that no generic confidence
interval reliably maintained nominal coverage across all illustrative
paired-loss shapes. The new procedure uses the **actual M02** simulator:
separate fit, validation and final trajectories; validation-RMSE model
selection; frozen competitor; independent final test; actual noise,
missingness, clipping and measurement transformations.

## Reproducible pilot (run from repository root)

```bash
python -m unittest discover -s manuscripts/MSC-ATTACH-P02/analysis -p "test_m02_closed_loop_calibration.py" -v
python manuscripts/MSC-ATTACH-P02/analysis/m02_closed_loop_calibration.py --output build/MSC-ATTACH-P02/m02-closed-loop-calibration --reference-n 200 --trials 20 --sample-n 20 --bootstraps 199
```

For Windows, use `.venv\\Scripts\\python.exe` instead of `python`.

The default is a **small resource-limited pilot**, not an adequate final
coverage audit. Cases are reference, heavy-tail and combined adversity,
with nominal generators P and PID. Each cell generates separate
large-reference and calibration-trial seed streams. The independent
reference mean is only a Monte Carlo **estimate** of the conditional paired
RMSE difference E[RMSE(known generator) − RMSE(best non-generator chosen on validation) | valid pair], and `reference_mc_se` explicitly records its
uncertainty. Apparent interval coverage against a noisy reference
cannot be treated as coverage against a known truth. Paired-loss calibration does not estimate nominal recovery; an independent recovery benchmark must count every attempted triad, treating failed fits as nonrecovery.

### Outputs

- `closed_loop_coverage.csv`: interval hit fraction against an estimated
  reference, evaluated trials, width, final-test failures, zero exclusion,
  and separate reference Monte Carlo standard error.
- `metadata.json`: source commit, config and output SHA-256 checksums,
  execution arguments and developmental-only status.
- Numerical results must not be inserted into Results until the script
  actually runs and their limitations are reviewed.

### Gates before any confirmatory run

1. Independently estimate reference means with error substantially smaller
   than the target confidence-interval widths; quantify that uncertainty
   in coverage acceptance criteria.
2. Increase calibration trials and bootstrap draws; preserve condition-
   specific fit failures, and assess false-equivalence decisions using
   candidate epsilon values fixed independently of favorable observations.
3. Design simultaneous uncertainty and multiplicity handling across the
   **preselected** primary contrast family. Do not silently select the
   family from observed calibration outcomes.
4. Freeze exact primary cells, comparator, eligibility, tie rules, epsilon,
   sample sizes, provenance and untouched confirmatory seed registry.
5. Register OSF snapshot **before** running the distinct final streams.

No assumption about validated human emotional or attachment mechanisms
follows from this numerical calibration.

## Calibration diagnostics (revision 2)

The calibration allocates disjoint ten-million seed blocks for each reference and trial within a run, avoiding overlaps when trial count reaches 2,000. The generator and observation substreams use offsets up to 5,029,998. Changing the grid or trial count changes the stream allocation; do not pool separate runs as independent without checking their allocations. Report interval validity, Wilson 95% uncertainty for coverage conditional on the estimated reference, median interval half-width and reference SE relative to that width. The fractions containing and overlapping the approximate reference uncertainty band provide sensitivity diagnostics, not exact coverage bounds or corrections. Output directories must be new. No confirmatory decision follows from these diagnostics alone.

## Exploratory equivalence diagnostics (revision 3)

Use the existing four epsilon values from the robustness configuration, without selecting a threshold based on observed calibration outcomes. For each interval method and epsilon, report strict interval-containment declarations, rates over valid and attempted trials, and pointwise Wilson uncertainty. Classify the approximate reference band as wholly inside, wholly outside, or ambiguous relative to the equivalence region. Report apparent false-equivalence rates only when the reference band is outside, and apparent detection rates only when it is inside; ambiguous cells remain undecided. These are conditional diagnostics against an estimated mean, not calibrated type-I error or power at a known population parameter. A bounded multicell CI smoke test exercises 4 cells with 12 reference attempts and 4 trials of 6 attempts each (144 triads total); it logs diagnostics solely to verify functionality. It cannot determine interval coverage or an optimal method.


## Larger development calibration: quantitative planning (2026-12-24)

Status: **planned, NOT_RUN**. This next-stage sizing illustration uses the
[pinned pilot CSV](results/m02_calibration_pilot_pinned/closed_loop_coverage.csv)
(blob `61f85b9a5d528d97d259e3eee92938f6f0568ff1`) and retains all six
condition/generator cells and all three existing interval methods. It does
not select a method or epsilon from observed coverage or equivalence results.

For each cell, let `n_r` be the number of successful reference triads,
`q_r` the largest pilot ratio of reference MCSE to median interval
half-width across the three methods, and `L_r` the pointwise 95% Wilson
lower bound on the reference success fraction. An illustrative engineering
target is `q_r <= 0.10`. Assuming comparable conditional variance and
interval width at the same sample size, the required successful reference
count is `ceil(n_r * (q_r / 0.10)^2)`. Divide by `L_r` and round up to
obtain an attempted-reference budget. This is a conservative planning proxy,
not a confidence guarantee; the proxy can fail if the variance or validity
fraction changes. For k successes in n attempts, use p=k/n and
`L(k,n) = (p + z*z/(2*n) - z*sqrt(p*(1-p)/n + z*z/(4*n*n))) / (1 + z*z/n)`.

For pointwise coverage reporting, the worst-case Wilson half-width is
`z / (2 * sqrt(n + z*z))` at p=0.5. With z=1.959963984540054 and an
illustrative target 0.05, 380 valid trials give 0.0500198 and 381 give
0.0499548. Use 381 as the planning minimum for each method. Divide by the
smallest pointwise 95% Wilson lower bound on each method's valid-trial
fraction in that cell, and round up. The denominator is valid intervals,
not subject count or attempted triads.

| Cell | Reference successful / attempted | Largest MCSE ratio | Required reference successes | Reference attempt proxy | Minimum valid trials / attempted | Trial attempt proxy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| reference / P | 200/200 | 0.375724 | 2824 | 2879 | 20/20 | 455 |
| reference / PID | 200/200 | 0.172421 | 595 | 607 | 20/20 | 455 |
| heavy_tail / P | 200/200 | 0.232041 | 1077 | 1098 | 20/20 | 455 |
| heavy_tail / PID | 200/200 | 0.306199 | 1876 | 1913 | 20/20 | 455 |
| combined / P | 63/200 | 0.212151 | 284 | 1116 | 14/20 | 793 |
| combined / PID | 68/200 | 0.191909 | 251 | 904 | 17/20 | 596 |

The worst reference and trial proxies are respectively 2879 and 793.
Round upward to a common fixed budget of 3200 reference attempts and
800 calibration trials per cell, retaining 20 attempted pairs per trial.
Use 999 bootstrap draws as a development setting; evaluate bootstrap
quantile stability separately. The smallest pilot Wilson lower bound
for trial validity is 0.481027; 800 trials correspond to 384.82 expected
valid intervals at that lower-bound fraction. The minimum valid count
is not guaranteed. Total cost in simulator units: 115200 attempted triads
(345600 trajectories), including failed attempts. Benchmark resource use
before scheduling the full stage. Do not select smaller budgets from
favorable simulated outcomes.

The 3200/800 budget above is historical planning, superseded before execution by the intermediate pilot revision below. Candidate seed allocation, after validating fresh seeds and resource
availability. The proposed development seed 6000000000 has block range
[6000000000, 54055029998] for six cells, disjoint from the saved pilot
range [4000000000, 5255029998]. Check all other archived seed ranges
before execution; this is not the confirmatory registry.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python manuscripts/MSC-ATTACH-P02/analysis/m02_closed_loop_calibration.py --output build/MSC-ATTACH-P02/m02-calibration-expansion --conditions reference heavy_tail combined --generators p pid --reference-n 4600 --trials 800 --sample-n 20 --bootstraps 999 --seed 6000000000 --coverage 0.95
```

Record actual reference MCSE ratios, valid/attempted counts, interval
half-widths, condition-specific failures and conditional coverage Wilson
intervals. If any target fails, retain that result as inconclusive. Do not
drop a cell or rerun selectively. This pointwise precision calculation
does not qualify simultaneous inference, recovery, parameter intervals,
human sample size, or true coverage against an exact reference. Keep all
previous gates; design the confirmatory family and untouched seed registry
separately. Arithmetic checked in the available JavaScript tool runtime
from the exact CSV, including integer rounding and boundary half-widths;
no Python simulation or timing benchmark was run for this expansion.


## Engineering feasibility check (2026-12-24)

Exact HEAD `b394cb2c28b3f0ff309ebbb0200a850ddb57e591` was verified by matching all 42 analysis Python/configuration/lock blobs to the local bytes. A single-thread Python 3.12.16 / NumPy 2.5.5 timing probe reused the first five already executed pilot streams per cell (seed 4000000000, original 20-trial block spacing, 12 reference and 4 x 6 trial attempts per cell). It only called `sample_stream`, not the interval or reporting stages. The 216 attempted triads took 1.392 s wall / 1.391 s process CPU on the cloud executor; per-cell success counts in protocol order were 36, 36, 36, 36, 12, 11 (49 failures, all in combined adversity). This is a timing subset of existing evidence, not a new independent calibration. In a separate attempt a 12-reference extension of the earlier CI smoke to combined adversity stopped with fewer than three valid reference pairs; that failed run provides no coverage result. The coarse linear estimate for 115200 triads is 742 s (about 12.4 min excluding interval generation with 999 bootstrap draws and IO). Actual runtime depends on condition mix, contention, and validity; allow additional time and record actual elapsed time. The larger run remains NOT_RUN.

The 14 current analysis configs and 13 preserved result config/metadata JSONs (including the migration manifest) at this exact HEAD were checked against Git blob identities. The earlier smoke reserves [731001000, 926030998] (4 cells x 5 blocks); the pilot and pinned replay share [4000000000, 5255029998]. The reviewed current configuration base seeds range from 99 to 17202600 and bootstrap seed 8820260, below those blocks. The candidate [6000000000, 54055029998] is disjoint from these observed development ranges. This check is restricted to the current archive, not evidence that omitted, remote or unpublished executions never used the candidate range; a complete registry is still required before full execution. No new method/epsilon/sample qualification, protocol freeze or empirical inference.

Prior exact-head and merge CI run [51499820617](https://github.com/MatPomGit/arc-neuro/actions/runs/51499820617) passed both 51-test suites and the manuscript PDF (jobs 159155430741 and 159155431140). New revision requires its own CI.

## Revised prospective budget using all 18 intermediate summaries (2026-12-24)

Recomputed the stated formula on all rows of the intermediate pilot CSV (500 attempts per cell). Reference attempted-count proxies (normal/percentile/studentized) and maximum trial-attempt proxy:

| Cell | Reference attempts | Trials (max) |
| --- | --- | ---: |
| reference/P | 579/672/242 | 406 |
| reference/PID | 565/637/504 | 406 |
| heavy_tail/P | 4148/4290/2434 | 406 |
| heavy_tail/PID | 4517/4535/2738 | 406 |
| combined/P | 524/634/212 | 478 |
| combined/PID | 2276/2945/799 | 466 |

Round to 4600 reference attempts per cell (maximum proxy 4535), retain 800 trials × 20 attempted triads and 999 bootstrap draws. The prior 3200 attempts cannot meet the heavy-tail/PID proxy even at perfect validity. This fixed development budget anticipates 123600 attempted triads (370800 trajectories; +7.29% vs 115200); linear wall estimate from 96 s/10200 ≈19.4 min, excluding scheduling variability. Use the candidate command above only following complete registry verification. Its seed ledger has 6 × 801 = 4806 blocks: cell c=0..5 ordered by condition then generator, stream s=0 reference, 1..800 trials; base seed 6000000000 + (801c+s) × 10000000, offsets through 5029998. Reserve [6000000000,54055029998], unchanged by reference count (<10000). Record every block, counts and failures, bootstrap SeedSequence [seed,ci,gi,trial,31], code/config hashes and environment; compare complete prior registry including remote/unpublished streams before execution. Observed archived intermediate range [60000000000,63655029998] is disjoint; full registry remains unverified. Do not select epsilon/method from pilot outcomes. Targets .10/.05 unchanged; no qualification or new run. If targets fail report inconclusive without dropping cells or selectively rerunning.
