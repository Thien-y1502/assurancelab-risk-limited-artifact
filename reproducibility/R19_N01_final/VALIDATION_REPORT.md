# Machine validation report

| Validator / check | Result |
|---|---|
| `validate_research_state.py research_state.json` | PASS |
| `validate_claim_ledger.py claim_ledger.json` | PASS with recorded contradiction warnings |
| `validate_novelty_ledger.py novelty_ledger.json` | PASS with residual-collision warning |
| `py -m pytest tests/test_anytime.py -q` | PASS — 5 passed |
| `py -m compileall -q src benchmarks tests/test_anytime.py` | PASS |
| local benchmark 2,000 replicates × 2 scenarios | EXECUTED |
| Docker compose benchmark | PASS — locked-wheel container reproduction |
| Azure ACI replication | PASS — independent cross-host bounded iid run |
| full repository pytest | PASS — all tests passed |

The warnings are preserved because a rigorous handoff must retain contradictory
evidence and unresolved novelty collisions rather than hide them.
