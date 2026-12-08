# Paper-writer brief — AL-Q1-N01

## One-sentence contribution boundary

This study compiles a typed cybersecurity loss contract and a preregistered
business formula into an abstaining, anytime-valid PASS gate, then tests the
lifetime false-PASS estimand against repeated pointwise and likelihood-ratio
baselines in a bounded seeded simulation.

## Suggested research questions

1. Does the proposed e-process preserve a declared lifetime false-PASS budget
   under optional stopping at the unsafe boundary?
2. How large is the inflation produced by repeatedly reusing a pointwise gate?
3. Can finite leaf risk allocations compose a business PASS decision without
   assuming leaf independence?

## Claims the draft may make

- The leaf theorem and its assumptions, with proof in `THEORY_PROOF.md`.
- The finite union-bound composition theorem under the frozen formula contract.
- The observed calibration numbers in `artifacts/al_q1_n01_benchmark_final`.
- The implementation-level safeguards for duplicate evidence and backward event
  time.

## Claims the draft must defer

- Enterprise effectiveness, generalization to real incident rates, or standard
  conformity.
- Robustness to adaptive adversaries that violate the loss/filtration contract.
- Superiority over all sequential auditing or fairness-auditing work.
- Independent reproducibility or Docker execution until those gates are run.

## Required manuscript evidence map

| Section | Required artifact |
|---|---|
| Introduction | RQ and lifetime false-PASS obstruction in `README.md` |
| Related work | `LITERATURE_LEDGER.md`, `NOVELTY_MATRIX.md` |
| Formal method | `THEORY_PROOF.md`, `FORMULA_CODE_MAP.json` |
| Implementation | `src/assurance_lab/anytime.py`, unit tests |
| Experiments | `EXPERIMENT_CONTRACT.md`, `results.json`, `report.md` |
| Results | `false_pass_calibration.png`, exact raw counts and intervals |
| Limitations | bounded synthetic generator, broader drift/adversarial cells pending, novelty residual risk |
| Reproducibility | `REPRODUCTION.md`, Docker recipe, hashes |

## Falsification paragraph to include

The proposed guarantee is conditional. It is invalidated if the loss is outside
`[0,1]`, the unsafe null is misspecified, the betting rule uses the current
observation, duplicate evidence is counted, or claim thresholds are changed
without a new version. The current campaign does not test these violations; it
records them as follow-up falsifiers rather than silently extrapolating.
