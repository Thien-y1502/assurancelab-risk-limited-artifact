# Assumption ledger

| ID | Exact assumption | Why needed | Observable/testable? | Stress test | Failure action |
|---|---|---|---|---|---|
| A1 | latent loss is bounded or has declared moment bound | robust sequential bound | partly; contract input | heavy-tail and range violation | UNKNOWN / contract invalid |
| A2 | contamination fraction ≤ ε in the final evaluated window | robustness theorem | not fully observable | 0–20% and over-budget cells | INTEGRITY_BREACH |
| A3 | missingness budget ≤ μ and selection rule is in declared class | identify latent envelope | partly | MCAR/MNAR/selective coverage | UNKNOWN or integrity breach |
| A4 | event-time ordering and delay bound Δ are verifiable | avoid stale/replayed evidence | yes with trusted time metadata | clock skew and replay | INTEGRITY_BREACH |
| A5 | provenance residual risk ≤ η | joint error budget | only supplied/measured | tamper/forgery simulation | do not set η=0 |
| A6 | adversary cannot alter the auditor’s trusted verifier state | trust boundary | explicit architecture | verifier compromise cell | scope out; no PASS |
| A7 | contexts and control labels are fixed before final evaluation | prevent adaptive relabeling | yes | label drift / schema change | invalidate run |

No assumption may be introduced only after seeing favorable results.

