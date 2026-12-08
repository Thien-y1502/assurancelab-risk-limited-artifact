# Targeted rerun adversarial review

## Resolved by execution

- Old shifted-AOCCA numbers were not reused for Exact Envelope.
- Methods consumed sanitized events without latent truth or attack labels.
- FP_any was separated from final status.
- Same trajectory IDs were used across methods; host and Docker seeds were not pooled.
- Huber/serial controls and impute-1 controls were included.
- Late replay, late delay, budget breach and silent slot disappearance were tested.

## Remaining blocking concerns

1. **Trusted schedule assumption:** the runner verifies a complete ID schedule
   offline; the experiment does not independently attest the schedule online.
2. **Unobserved contract failure:** no empirical estimate of `eta_C` is made;
   the theorem claim must remain conditional rather than setting it to zero.
3. **Synthetic population:** Bernoulli latent streams and hand-defined attacks
   are not enterprise telemetry or ISO/NIST validation.
4. **Symmetric fail side:** the fail-side envelope is diagnostic and must not be
   promoted to the same theorem status as the favorable-side argument without a
   separate proof.

These are scientific scope limits, not reasons to alter the observed numbers.

