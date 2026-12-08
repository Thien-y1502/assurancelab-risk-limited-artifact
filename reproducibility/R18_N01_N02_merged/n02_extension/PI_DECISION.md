# PI decision gate

## Decision requested

Approve or reject implementation of AL-Q1-N02 after reading the dossier.

## Recommended decision

`PENDING_PI_APPROVAL`

The candidate is scientifically significant and clearly connected to the AssuranceLab program, but the novelty collision with Huber-robust sequential inference, provenance verification, and the 2026 strategic-auditee benchmark is real. Approval should authorize only the frozen smoke/proof feasibility stage, not a claim of novelty or a large experiment.

## If approved, next execution gate

1. build a minimal `observability.py` module behind a feature branch;
2. implement a contract validator and four-state semantics;
3. reproduce B2 Huber-RCS on bounded data;
4. run a 20-seed smoke with clean, contamination, missingness and replay cells;
5. perform theorem/code consistency audit;
6. decide `PASS`, `REDESIGN`, `MERGE` or `DROP` before any large benchmark.

## If rejected or collision confirmed

Rescope to an impossibility/boundary paper on strategic coverage, or merge the robustness extension into AL-Q1-N01 instead of creating a separate manuscript.

