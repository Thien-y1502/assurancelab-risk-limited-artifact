# Gated implementation plan and completion record

## Gate 0 — PI approval

Status: `PASS`. The user approved AL-Q1-N01 and the claim boundary remains
bounded to synthetic/Docker evidence, with no enterprise or conformity claim.

## Gate 1 — proof and equivalence audit

1. Write formal definitions with filtration and sampling contract.
2. Prove the leaf risk bound.
3. Prove the conservative business-composition bound.
4. Test equivalence against fairness betting, global multi-stream auditing,
   sequential audit sampling, and risk-limiting audits.
5. Redesign or kill if the contribution is only a renamed known procedure.

Status: `CONDITIONAL_PASS`. The leaf and union-bound proofs are audited in
`THEORY_PROOF.md`; novelty remains a bounded positioning statement because
e-process and sequential-audit mathematics predate this project.

## Gate 2 — minimal implementation

1. Implement evidence deduplication and claim-version binding first.
2. Implement one audited e-process and one confidence-sequence representation.
3. Add deterministic replay and property-based tests.
4. Confirm analytic toy cases before Docker.

Status: `PASS` for the bounded kernel. Source: `src/assurance_lab/anytime.py`;
tests: `tests/test_anytime.py`.

## Gate 3 — baseline reproduction

Reproduce the fixed-horizon, rolling, SPRT, Bayesian, warning-only, and
simultaneous-sequential baselines in the same harness. Record any baseline that
cannot be reproduced and do not replace it silently.

Status: `PARTIAL_PASS`. The frozen calibration tier executes the proposed
e-process, repeated pointwise normal, fixed-horizon normal, and likelihood-ratio
baselines. The wider exploratory baseline list remains future work and must not
be implied by the current results.

## Gate 4 — frozen experiment execution

1. Run vectorized null calibration.
2. Run smallest Docker smoke.
3. Freeze the confirmatory seed/horizon/cell registry.
4. Execute the bounded Docker campaign.
5. Preserve failed runs and negative evidence.

Status: `PASS FOR BOUNDED IID TIER`. The local iid tier is executed with 2,000
replicates and the Docker reproduction with 500 replicates using the locked
wheel. Drift, missingness, replay, adaptive sampling, and adversarial cells
remain follow-up gates.

## Gate 5 — statistical and artifact audit

1. Analyze replicate-level false-PASS and stopping-time outcomes.
2. Verify theory-code-experiment consistency.
3. Re-run from a clean environment.
4. Produce machine-readable results, figures, tables, logs, and hashes.

Status: `PASS` for the local tier. Raw JSON, Markdown report, command line,
PNG/SVG figure, and source/tests are included in the final reproducibility bundle.

## Gate 6 — refreshed novelty and venue audit

Refresh literature to the execution date and inspect new closest work. Select a
Q1 journal based on actual contribution strength and current indexing at the time
of submission. Provisional fit targets are *Computers & Security* and, if the
theory and systems evidence are materially stronger, *IEEE Transactions on
Dependable and Secure Computing*. No quartile is assumed permanently.

## Gate 7 — paper candidate and reproducibility bundle ZIP

The reproducibility bundle ZIP is released for agent drafting with explicit conditional gates:

- complete manuscript in the selected venue format;
- source, Docker module, tests, baseline reproductions, frozen contracts;
- results, statistics, figures, tables, negative evidence;
- literature ledger, novelty matrix, reviewer red-team, and artifact audit;
- one evidence-traceable ZIP for another agent or reviewer.

Submission is not yet authorized: venue formatting, a second literature refresh
at submission time, the Docker run, and a manuscript review cycle remain open.

