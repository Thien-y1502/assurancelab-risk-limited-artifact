# Merged paper dossier — AL-Q1-N01 + AL-Q1-N02

## Working title

**Anytime-Valid and Adversarially Observable Cyber Assurance: Controlling Lifetime False-PASS Risk under Continuous Monitoring**

## Unified research question

Can a continuous cybersecurity audit issue a PASS at a data-dependent time while controlling lifetime false-PASS risk both when evidence is valid and when a declared bounded fraction of telemetry is corrupted or missing, and while refusing PASS when provenance, replay, clock or delay constraints are violated?

## Two-layer contribution

1. **AAC (N01):** an anytime-valid assurance certificate for clean, contract-valid evidence and a finite business formula.
2. **AOE/AOCCA (N02):** a typed observability contract and conservative bounded-shift envelope that protects the certificate from bounded contamination/missingness and converts replay/delay violations to `INTEGRITY_BREACH`.

The second layer is a robustness extension of the first, not a claim that the project invented e-values, confidence sequences, provenance, or sequential testing.

## Executed evidence

- N01: 2,000 local host replicates, 500 Docker replicates and one independent Azure ACI replication in the frozen IID tier.
- N02: 2,000 host trajectories per cell, six adversarial cells, 200 events per trajectory; 500 trajectories per cell in a network-isolated Docker container.
- Full repository test suite: all tests passed after rebuilding the current wheel and updating the local release manifest.

## Main bounded N02 result

At unsafe boundary `p_loss = 0.20`, `alpha = 0.05`:

| Cell | N01 false-PASS | AOCCA false-PASS | AOCCA Wilson 95% |
|---|---:|---:|---|
| clean | 3.05% | 3.05% | 2.38–3.90% |
| contamination 5% | 29.40% | 5.25% | 4.36–6.32% |
| missingness 5% | 23.20% | 3.25% | 2.56–4.12% |
| contamination + missingness 5% | 77.05% | 5.35% | 4.45–6.42% |

The Docker tier reproduced the same qualitative pattern: combined contamination/missingness produced N01 false-PASS 76.4% and AOCCA 4.6% over 500 trajectories. Replay and delay violations were converted to `INTEGRITY_BREACH` by AOCCA.

## Baseline parity and proof audit

The source-faithful Huber baseline implements the bounded-data factor from Wang and Ramdas, Theorem 6, Equation (42), with `|lambda| <= 1/(1+epsilon)`. The serial baseline applies the same Huber certificate after a provenance/replay/delay gate. Host results were: clean 3.05% for Huber/serial/AOCCA; contamination-only 5.25% for all three; missingness-only 23.20% for Huber/serial versus 3.25% for AOCCA; combined 43.90% for Huber/serial versus 5.35% for AOCCA. Docker reproduced the ordering (combined 43.0% versus 4.6%).

This parity result narrows the scientific claim: the observed AOCCA separation is attributable to typed coverage accounting and fail-closed observability semantics, not to generic Huber robustness. Huber's theorem is not being applied to missingness or strategic coverage. The deterministic proof/code audit passed factor non-negativity, a finite Bernoulli expectation check under the iid TV model, zero-budget reduction to N01, and integrity latching; a human proof review is still required.

## What can be claimed now

The merged artifact supports a bounded simulation claim: in the declared Docker evidence contract, the conservative observability envelope sharply reduced false-PASS relative to clean N01 under the tested contamination/missingness cells and failed closed on replay/delay violations.

## What cannot be claimed

- Huber-optimality or minimax optimality;
- arbitrary or unbounded evidence corruption;
- enterprise deployment, ISO/NIST conformity, or production safety;
- Q1-ready/submission-ready;
- universal superiority over all robust sequential baselines.

## Open gates before manuscript freeze

1. Human formal-proof review of the theorem mapping and missingness assumptions.
2. Unknown-budget, burst, selective-context and verifier-compromise cells.
3. Refreshed novelty search and reviewer red-team after baseline parity.
4. Venue-specific manuscript and artifact audit before any submission decision.

## Merge decision

`CONDITIONAL_PASS_MERGED_EVIDENCE_PACKAGE` — the N02 experiment is now attached to N01 as a single research direction, but the manuscript remains `NOT_READY` until the open gates are resolved.

