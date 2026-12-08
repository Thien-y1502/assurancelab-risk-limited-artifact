# Manuscript map for the writing agent

## Proposed paper structure

1. **Problem and risk semantics** — explain why repeated cyber-audit PASS
   decisions create a lifetime false-assurance estimand; separate operational
   loss from control existence and from ISO/NIST conformity.
2. **Closest work and gap** — e-processes, fairness auditing, multi-stream
   sequential tests, continuous compliance, and assurance cases. State the
   contribution as a typed cyber-assurance compiler/benchmark, never as a new
   e-value theorem.
3. **Formal contract** — filtration, bounded loss, unsafe/safe thresholds,
   risk allocations, abstention, and immutable claim version.
4. **Certificate algorithm** — show exact update equations, boundary crossing,
   duplicate rejection, temporal ordering, and business formula composition.
5. **Proof** — reproduce the leaf supermartingale/Ville argument and the finite
   union-bound composition proof, with all assumptions visible.
6. **Implementation and threat model** — source layout, evidence identity,
   malformed evidence, replay, threshold mutation, and what the simulator does
   not model.
7. **Experiments** — frozen generator and baselines; report unsafe-boundary
   false-PASS counts, Wilson intervals, safe stopping times, and the exact seed.
8. **Limitations and follow-up** — Docker execution, drift, MNAR missingness,
   cross-stream dependence, adversarial evidence, independent replication, and
   venue-specific literature refresh.
9. **Conclusion** — bounded calibration result and practical next gate, without
   an enterprise claim.

## Figures and tables

- Figure 1: `results/false_pass_calibration.png` — unsafe boundary vs safe
  scenario with Wilson intervals.
- Table 1: method contract and mathematical guarantee.
- Table 2: unsafe-boundary raw counts from `results/results.json`.
- Table 3: assumption/falsifier ledger from `ASSUMPTION_LEDGER.json`.
- Appendix: exact commands, wheel hash, Docker recipe, and manifest.

## Required reviewer-facing sentence

“The empirical campaign is a bounded calibration study; the anytime guarantee
is a conditional theorem whose assumptions are audited explicitly and are not
established for arbitrary enterprise telemetry.”
