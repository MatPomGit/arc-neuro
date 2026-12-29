# ARC-PAIN: in-silico reproducibility package

Python 3.10+; standard library only. **All observations here are simulated; no human data or calibrated psychological mechanisms.** The weights, feedback and parameter grids are explicitly stipulated.

From the arc-neuro repository root, verify the saved results without overwriting tracked artifacts:

```sh
(cd docs/arc-pain/legacy/simulations && python -m unittest discover -s tests -v)
python docs/arc-pain/legacy/scripts/verify_synthetic_baselines.py
```

To regenerate benchmark files, use an isolated checkout of the pinned source revision. In that checkout, enter `docs/arc-pain/legacy/simulations/` and run `python run_benchmarks.py`. This replaces the benchmark outputs, so do not run it in the canonical working tree during verification.

Outputs in `results/`: M02 generator/model recovery and held-out negative log-likelihood; M06 per-policy factorial rates of avoidable harm to innocent targets, sanctions of culpable agents, victim help and restitution; one stylized time series with recursively updated learned norms. These outputs are **sanity checks under the specified generating assumptions**, not estimates of human prevalence, model validation on human decisions, or independent evidence for SSD -> MH -> ISN -> OSI.

M02 uses four generating models (uncertainty, happiness-contingent loss, moral desert, nonmoral effort valuation) and 32 fully crossed synthetic contexts (two reward and effort levels, with independently manipulated uncertainty, anticipated happiness-related loss and moral-deservingness appraisal). We fit alternative models on 24 contexts and evaluate on eight previously unseen contexts. All models share fixed inverse temperature (1.25); the desert model has a fixed positive self-cost coefficient (0.75). Those restrictions assist identification and are not data-driven. Recovery success under this specification does not exclude recovery failure under weaker contrasts or parameter confounding.

M06 uses 32 factorial contexts, 80 draws per context and six policy baselines; each policy is evaluated with identical feasible action spaces. Conditions with culpable and nonculpable targets are mixed in the high-level summary, so `sanction_rate` is a frequency across both roles, **not** a conditional propensity to sanction an offender. Scarcity and mistaken attribution can induce avoidable innocent harm without suffering-transfer norms; the transfer coefficient is constructed to amplify transmission after observing hardship, so that association is expected by design. The dynamic trajectory contains stipulated positive-feedback rules, not empirically identified social learning.

**Publication gate:** report model definitions, fixed seeds, uncertainty from multiple repetitions, sensitivity to reward weights, observation error, alternative policies and indistinguishable models before making any claims beyond executable demonstrations. The present outputs should not appear under a heading implying behavioral or neural findings.

Do not replace scientific experiments with this simulation, do not infer intent/diagnoses for individuals and do not use the model to justify imposed hardship.

## Independent alternative-mechanism literature

Inzlicht, Shenhav, and Olivola (2018), DOI 10.1016/j.tics.2018.01.007, show why effort can have positive subjective value without moral self-punishment. Olivola and Shafir (2013), DOI 10.1002/bdm.767, document contexts in which effort or pain increases prosocial contributions. These are rival explanations. Furnham (2003), DOI 10.1016/S0191-8869(02)00072-7, reviews just-world beliefs, including victim derogation and coping, neither of which is identical to the proposed self-to-other deserved-suffering mechanism.

## Evidence provenance and protocols

- [M02 proposed methods and unresolved identification gates](../../../../manuscripts/MSC-PAIN-P02/protocol.yaml)
- [M06 agent policy protocol](../../../../manuscripts/MSC-PAIN-P06/protocol.yaml) and [ODD model description](../../../../manuscripts/MSC-PAIN-P06/ODD.md)
- [Evidence registry](../research/evidence_registry.yaml) labels existing results illustrative and not independently frozen.
- The new [static audit](../scripts/audit_research.py) checks paths and evidence classes; it does not regenerate model results.

## Research provenance tools

At the arc-neuro repository root, `python docs/arc-pain/legacy/scripts/verify_synthetic_baselines.py` compares the saved deterministic M02 and M06 toy outputs against their current Python generators. For a local file-integrity manifest, run `python docs/arc-pain/legacy/scripts/create_evidence_manifest.py`. It writes only to an ignored local folder and does not validate behavioral claims. See [the full result-artifact pipeline](../docs/result_artifact_pipeline.md).

## Networked toy extension

The M06 runner now also generates results/m06_population_rounds.json from 12 synthetic agents over 40 synchronous rounds. Agents observe a ring (or optionally a complete graph) of neighbors' previous actions, never same-round actions. Agent attributes and network links are deliberately stipulated rather than estimated. This is a minimal interacting-agent software benchmark, not a realistic calibrated social model.

Current acceptance and remaining reproduction requirements: [P02 ROADMAP](../../../../manuscripts/MSC-PAIN-P02/article.yaml) and [P06 ROADMAP](../../../../manuscripts/MSC-PAIN-P06/article.yaml). CI PR #117 passed manuscript tests and isolated compilation; a full independent replay of the archived exploratory runs is not established by this documentation update.
