# AL-Q1-N02 targeted MNAR rerun — evidence reproducibility bundle

Status: `CONDITIONAL_PASS_TARGETED_EVIDENCE_PACKAGE`

This package implements the locked follow-up contract supplied with
`AL_N01_N02_Targeted_Rerun_Plan_And_Runner.zip`. It does not overwrite the
historical N01/N02 results. The added arm compares the old shifted AOCCA with a
pathwise `ExactEnvelope`, Huber, serial Huber+provenance, and imputation
controls on the same trajectories.

## Executed evidence

- Host: 2,000 trajectories per scenario and latent regime; seed `20261101`;
  140,000 method-trajectory rows; five scenarios; `T=200`.
- Docker: 500 trajectories per scenario and latent regime; independent seed
  `20261102`; 35,000 method-trajectory rows; `--network none`; image digest
  `python@sha256:6b25cbe6577518889d553cdd5a5da97d259348d8f6e45b527dd731caaba27a07`.
- Deterministic runner smoke: PASS.
- Integrity audit: PASS (late replay, late delay, budget breach, silent slot
  disappearance).
- Docker was stopped after execution.

## Scientific status

The exact envelope materially lowers unsafe `FP_any` under selective missingness
and contamination+missingness, while retaining safe-side PASS in the simulated
safe regime. The result supports the targeted MNAR mechanism hypothesis under
the locked trusted-schedule and bounded-corruption contract. It is not evidence
of enterprise security, ISO/NIST conformity, or a universal adversary result.

The exact envelope's favorable-side theorem is conditional on a trusted slot
schedule and declared corruption/missingness caps. The symmetric fail-side
calculation is explicitly diagnostic. The unobserved contract failure
probability (`eta_C`) is not set to zero by this simulation.

See `RESULTS_REPORT.md` for the claim-by-claim interpretation and `input_plan/`
for the original locked contract.

