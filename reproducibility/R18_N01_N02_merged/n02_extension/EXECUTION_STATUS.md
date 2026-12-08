# AL-Q1-N02 execution status — 2026-10-31

## Decision

`CONDITIONAL_PASS_FOR_BOUNDED_DOCKER_STRESS_TIER`

The experiment was run independently before any merge into AL-Q1-N01. The current evidence supports a bounded robustness result, not a Q1 submission claim.

## Executed checks

- `py -m pytest tests/test_observability.py -q` → 5 passed.
- Full repository suite `py -m pytest -q` → all tests passed.
- Local host benchmark: 2,000 trajectories per cell, 200 events per trajectory, six cells, fixed seed `20261031`.
- Docker benchmark: 500 trajectories per cell, network-isolated container, image digest recorded in `results/DOCKER_RUN_METADATA.json`.
- Wheel rebuilt and source-fidelity stage 330 passed after updating the current-wheel manifest.

## Main observed host result

At the unsafe boundary `p_loss = 0.20` and `alpha = 0.05`:

| Cell | N01 false-PASS | AOCCA false-PASS | AOCCA Wilson 95% |
|---|---:|---:|---|
| clean | 3.05% | 3.05% | 2.38–3.90% |
| contamination 5% | 29.40% | 5.25% | 4.36–6.32% |
| missingness 5% | 23.20% | 3.25% | 2.56–4.12% |
| contamination + missingness 5% | 77.05% | 5.35% | 4.45–6.42% |

The pointwise repeated normal baseline reached 98.05% false-PASS in the combined cell. Safe false-FAIL was 0% for the reported valid-budget cells. Replay and delay violations were converted to `INTEGRITY_BREACH` by AOCCA; they are not counted as successful PASS outcomes.

## Interpretation

The stress test supports the hypothesis that a typed observability contract can prevent the clean N01 certificate from silently treating corrupted or incomplete telemetry as valid evidence. It does not establish Huber-optimality, a universal adversary guarantee, enterprise effectiveness, ISO/NIST conformity, or security against a compromised verifier.

## Open gates before merge

1. Source-faithful reproduction of the Huber-Robust Confidence Sequence baseline.
2. Formal proof audit for the bounded-shift correction and the exact missingness relation.
3. A matched serial-composition baseline (robust statistic followed by provenance gate).
4. More adversary cells: unknown budget, burst contamination, partial verifier compromise and selective business-context omission.
5. Independent reviewer audit and literature refresh before manuscript freeze.

Until these gates pass, AL-Q1-N02 remains a separate conditional candidate. It must not yet be merged into AL-Q1-N01 as a final manuscript.

