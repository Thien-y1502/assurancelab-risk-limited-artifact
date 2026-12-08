# Final gate status — AL-Q1-N01

Release label: `CONDITIONALLY_READY_FOR_AGENT_MANUSCRIPT_DRAFTING`.

This is an evidence-traceable research handoff, not a declaration that a Q1
submission is ready. The package supports a writing agent with a concrete
question, audited mathematics, executable code, a frozen local experiment, raw
results, figures, baselines, and explicit limitations.

| Gate | Status | Evidence / remaining action |
|---|---|---|
| Research question and estimand | PASS | `README.md`, `EXPERIMENT_CONTRACT.md` |
| Literature and closest-work audit | CONDITIONAL_PASS | `LITERATURE_LEDGER.md`, `NOVELTY_MATRIX.md`; refresh at venue date |
| Formal leaf guarantee | PASS under assumptions | `THEORY_PROOF.md` |
| Business composition | PASS under finite union-bound contract | `THEORY_PROOF.md`, `tests/test_anytime.py` |
| Implementation | PASS | `src/assurance_lab/anytime.py` |
| Wheel build | PASS local | `wheel/assurance_lab-0.1.0a11-py3-none-any.whl`; SHA-256 `DC197BE5DD1FBF57BAC93A3512439C7593BE2AEC0AAE94C7A3CD4F0A55DD45D6` |
| Unit tests | PASS | `py -m pytest tests/test_anytime.py -q` → 5 passed |
| Full repository test suite | PASS | `py -m pytest -q` |
| Local calibration tier | PASS | 2,000 replicates/scenario in `artifacts/al_q1_n01_benchmark_final` |
| Baseline comparison | PARTIAL_PASS | four methods implemented; wider baseline plan is future work |
| Docker recipe | PRESENT | `Dockerfile.anytime`, `docker-compose.anytime.yml` |
| Docker execution | PASS FOR BOUNDED IID TIER | `docker_results/` and raw Docker log |
| Independent cross-host replication | PASS | Azure ACI run in `azure_results/` |
| Venue format and manuscript | NOT_STARTED | writing agent must select venue and draft |
| Q1 submission readiness | NOT_READY | no submission claim is authorized |

## Allowed result wording

“In the frozen iid Bernoulli calibration tier, the proposed fixed-bet
e-process produced an observed unsafe-boundary false-PASS rate of 3.05% (61/2000;
Wilson 95% CI 2.38–3.90%) at alpha = 0.05, whereas repeated pointwise normal
checking produced 44.90% (898/2000; CI 42.73–47.09%).”

## Prohibited wording

- “enterprise validated”, “ISO/NIST compliant”, or “production safe”;
- “the first anytime-valid cyber-audit method”;
- “the guarantee holds under arbitrary evidence corruption”;
- “Docker benchmark establishes enterprise effectiveness”;
- “Q1-ready” or “accepted”.
