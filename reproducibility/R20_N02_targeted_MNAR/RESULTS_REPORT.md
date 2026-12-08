# Targeted MNAR rerun — results and claim audit

## Contract and provenance

The run follows the supplied locked contract: `T=200`, `tau_unsafe=0.20`,
`tau_safe=0.05`, `alpha=0.05`, `lambda=0.5`, host seed `20261101`, and five
predeclared scenarios. Each trajectory is the statistical unit; method rows
share the same sanitized event stream. Latent loss and attack labels were
retained only for scoring and were removed from method inputs.

## Unsafe population (`p=0.20`)

`FP_any` is the primary endpoint: any PASS at any event step, even if final
status later becomes UNKNOWN or INTEGRITY_BREACH.

| Scenario | N01 | Shifted AOCCA | Huber | Serial Huber | Exact Envelope |
|---|---:|---:|---:|---:|---:|
| clean | 3.10% | 3.10% | 3.10% | 3.10% | 3.10% |
| missingness 5% | 23.40% | 3.20% | 23.40% | 23.40% | 4.05% |
| contamination + missingness 5% | 76.85% | 5.25% | 43.80% | 43.80% | 0.75% |
| missing first 10 high losses | 86.85% | 56.65% | 86.85% | 86.85% | 4.05% |
| contamination 5% | 29.70% | 5.20% | 5.20% | 5.20% | 0.75% |

Host sample size is 2,000 trajectories per cell. Exact-minus-shifted paired
bootstrap intervals (trajectory-level, 1,000 resamples) were:

| Scenario | Paired difference | 95% interval |
|---|---:|---:|
| missingness 5% | +0.85 percentage points | [+0.15, +1.50] pp |
| contamination + missingness 5% | −4.50 pp | [−5.45, −3.60] pp |
| missing first 10 high losses | −52.60 pp | [−54.90, −50.50] pp |
| contamination 5% | −4.45 pp | [−5.30, −3.50] pp |

The clean paired difference was exactly 0, confirming the zero-budget reduction
on the tested trace family. The exact envelope is substantially more
conservative than shifted AOCCA under the targeted MNAR attacks.

## Safe population (`p=0.025`)

Every method had `safe_pass_rate=100%` in every host cell. This is a bounded
simulation observation, not a theorem replacement. First-PASS medians and final
status counts are preserved in `host/summary.json` and
`host/trajectory_metrics.csv`.

## Docker replication

The independent Docker seed `20261102` reproduced the ordering:

- contamination+missingness: Exact 0.80%, shifted AOCCA 4.80%, Huber/serial
  43.40%;
- missing-first: Exact 3.40%, shifted AOCCA 55.00%, Huber/serial 84.80%;
- clean: Exact, shifted, Huber and serial 2.40%.

Docker is a bounded reproducibility tier, not independent organizational
replication. Host and Docker samples were not pooled.

## Integrity and contract audit

The separate low-cost audit passed all four checks:

1. earlier PASS remains counted in `FP_any` after a late replay and final
   `INTEGRITY_BREACH`;
2. the same irreversibility holds for a late delay violation;
3. missingness beyond the declared budget fails closed;
4. silent slot disappearance is marked `NOT_COVERED`, not treated as valid
   evidence.

## Claim boundary

The favorable-side Exact Envelope claim is conditional on an independently
trusted event schedule and bounded corruption/missingness caps. The symmetric
fail-side envelope is diagnostic. The simulation does not estimate the
unobserved contract-failure probability `eta_C`, prove enterprise deployment,
or establish ISO/NIST compliance. These limitations must remain in the paper.

## Reproduction

```text
py source/targeted_mnar_runner.py --project-root <merged-handoff> --replicates 2000 --horizon 200 --seed 20261101 --save-traces --out-dir host
py source/targeted_integrity_audit.py --runner source/targeted_mnar_runner.py --project-root <merged-handoff> --out-dir integrity
```

Docker command and image metadata are recorded under `docker/`.

