# Baseline ledger

Every baseline must receive the same stream, same attack budgets, same seeds, same stop policy and same evidence-access metadata. A baseline that receives clean latent truth is an oracle, not a fair comparator.

| ID | Role | Method | Required status |
|---|---|---|---|
| B0 | naive | pointwise fixed-horizon normal/Wald rule | implement locally |
| B1 | current parent | AL-Q1-N01 clean-evidence anytime certificate | run from locked wheel |
| B2 | strongest mathematical | Wang–Ramdas Huber-Robust Confidence Sequence, source-faithful bounded implementation | reproduce equations and test coverage |
| B3 | robust simple | median/trimmed or winsorized sequential bound with declared contamination budget | diagnostic only |
| B4 | provenance-only | hash-chain/replay/clock/coverage gate with no statistical robustification | isolate integrity effect |
| B5 | composition ablation | B2 followed by B4, but without coupled ambiguity-set rule | direct collision test |
| B6 | online multiplicity | e-LOND / Bonferroni or alpha-spending for multiple controls | multi-control familywise/FDR role |
| B7 | strategic stress policy | Burnat–Davidson probes or faithful port of Delay/Drift/Attrition/OffAuditDrift | adversarial evaluation, not a performance baseline |
| B8 | static AssuranceLab engine | current deterministic contract engine | operational baseline |

## Fairness requirements

- B2 must see the same declared contamination fraction and moment/range information as AOCCA.
- B4 must not use latent truth to identify missing events.
- B7 must disclose whether the schedule is public/private; no hidden schedule information.
- Any method requiring a clean reference must be labeled oracle or excluded from the primary comparison.
- Report verification cost, abstention, detection delay and memory, not only false-PASS.

