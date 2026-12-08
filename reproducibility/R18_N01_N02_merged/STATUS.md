# Status ledger

| Item | State | Evidence |
|---|---|---|
| Candidate generation | COMPLETE | Seven candidate families considered |
| Negative-result preservation | COMPLETE | Rejected families listed in `NOVELTY_MATRIX.md` |
| Foundational literature | SEARCHED | `LITERATURE_LEDGER.md` |
| Recent literature through 2026-10-30 | SEARCHED WITH DOCUMENTED BOUNDARY | `LITERATURE_LEDGER.md` |
| Closest-work method inspection | COMPLETE FOR PRERELEASE | Fairness betting, multi-stream audit, sequential audit sampling, continuous compliance, evidence mutation |
| Mathematical equivalence audit | CONDITIONAL_PASS | Residual application-only risk remains |
| Theory | PASS UNDER DECLARED ASSUMPTIONS | `THEORY_PROOF.md` |
| Code | PASS | source snapshot, `tests/test_anytime.py` |
| Local experiment | PASS | `artifacts/al_q1_n01_benchmark_final/results.json` |
| Docker experiments | PASS FOR BOUNDED IID TIER | `docker_status/`, `docker_results/` |
| Independent Azure replication | PASS FOR BOUNDED IID TIER | `azure_results/` |
| Results/statistics | PASS FOR BOUNDED IID TIER | raw JSON, Wilson intervals, figure |
| Venue | PROVISIONAL_ONLY | Must be checked after results and at submission date |
| Q1 readiness | NOT_READY | Critical implementation, proof, experiment, and novelty gates remain |
| Handoff gate | CONDITIONAL_PASS | ready for an agent to draft and red-team a manuscript |

## Reproduction result

In the 2,000-replicate unsafe-boundary simulation (`p_loss = tau_unsafe =
0.20`, horizon 1,000, alpha 0.05), the proposed e-process produced 61 false
PASS events (3.05%, Wilson 95% CI 2.38–3.90%). The repeated pointwise normal
baseline produced 898 (44.90%, CI 42.73–47.09%); the fixed-horizon normal
baseline produced 107 (5.35%, CI 4.45–6.42%); and the likelihood-ratio baseline
produced 108 (5.40%, CI 4.49–6.48%). These are finite-simulation observations,
not a proof of the theorem. The safe scenario used `p_loss = 0.025` and all
methods reached PASS in this bounded horizon.

The Docker recipe was executed on this host with the locked wheel. The result is
container-specific evidence for the bounded iid tier, not enterprise deployment
evidence.

An independent Azure ACI run reproduced the 500-replicate Docker counts exactly
and its temporary resource group was deleted after logs were saved. This closes
the cross-host replication gate for the bounded iid tier.

