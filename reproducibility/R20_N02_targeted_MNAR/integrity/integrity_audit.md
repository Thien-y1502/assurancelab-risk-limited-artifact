# Targeted MNAR integrity audit

Status: **PASS**

| Check | Status |
|---|---|
| late_replay_preserves_earlier_pass | PASS |
| late_delay_preserves_earlier_pass | PASS |
| missingness_budget_exceeded_fails_closed | PASS |
| silent_slot_disappearance_not_covered | PASS |

The audit distinguishes historical issuance (FP_any) from final status and marks an incomplete independent slot schedule NOT_COVERED.
