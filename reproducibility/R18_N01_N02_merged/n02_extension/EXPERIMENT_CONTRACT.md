# Frozen experiment contract (draft; freeze only after PI approval)

## RQs

1. Does AOCCA control time-uniform false-PASS under declared contamination, missingness, delay and replay budgets?
2. Does the coupled envelope outperform the serial composition B2+B4 on the false-PASS–abstention frontier at matched information and compute?
3. Does AOCCA fail closed when the declared evidence budget is exceeded or provenance becomes unverifiable?
4. What is the cost in detection delay, verification latency, memory and abstention for each guarantee?

## Independent unit

One complete simulator trajectory with an independent scenario seed and independent adversary seed. Rows/events within one trajectory are repeated measures, not independent samples.

## Primary estimands

- `FP_any`: probability of ever issuing PASS while the latent process is unsafe.
- `safe_coverage`: probability that a safe latent process is not incorrectly rejected when evidence contract holds.
- `abstention_rate`: fraction of trajectories ending UNKNOWN/INTEGRITY_BREACH under each attack cell.
- `frontier_area`: paired area under false-PASS versus abstention across prespecified attack severities.

## Prespecified cells

- contamination: `0, 0.01, 0.05, 0.10, 0.20`
- missingness: MCAR, MNAR-high-risk, schedule-selective
- replay: none, lag-1, lag-5, burst replay
- delay: bounded `Δ=0,1,5`, and contract violation `Δ>5`
- scenarios: access-control, backup/restore, payment continuity, incident-response
- seeds: minimum 50 independent trajectories per cell for development; final count determined by precision simulation before final run

## Negative controls

- safe stream with benign replay that must be detected as integrity issue but not counted as unsafe control failure;
- label-shuffled violation stream;
- chain break with no statistical degradation;
- adversary that intentionally exceeds the declared budget;
- clean evidence cell where AOCCA must reduce to N01 within numerical tolerance.

## Success and failure rules

The primary scientific claim fails if any valid-budget cell has a confidence interval for `FP_any` that exceeds the declared risk budget, or if safe coverage is below the frozen target. The method claim fails if B2+B4 matches AOCCA on all primary estimands and costs under matched information. A result with budget violation must be classified as `UNKNOWN`/`INTEGRITY_BREACH`, not as a successful detection claim.

## Statistics

Use Wilson or exact intervals for binary trajectory outcomes, paired bootstrap over trajectories for frontier differences, and report absolute effect sizes. Correct across the prespecified primary family. Do not bootstrap individual event rows.

## Reproducibility

Docker image digest, wheel hash, benchmark config hash, seed list, raw JSON trajectory outputs, environment metadata, and generated figure source data must be stored. Azure/cloud execution is optional later and must not be silently substituted for local evidence.

