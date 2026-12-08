# Reviewer red-team before implementation

## Reviewer 1 — novelty

**Attack:** “Huber-robust confidence sequence plus provenance gate.”

**Blocking evidence needed:** a coupled ambiguity-set theorem and an ablation showing serial composition is not equivalent under the same information; otherwise `MERGE` or `DROP`.

## Reviewer 2 — theory

**Attack:** contamination, missingness and provenance budgets are unobservable, so the theorem is conditional on unverifiable numbers.

**Repair:** make budgets explicit contract inputs; issue INTEGRITY_BREACH when unverifiable; report sensitivity over misspecified budgets and never claim unconditional validity.

## Reviewer 3 — security domain

**Attack:** replay detection does not prove completeness of telemetry; a trusted chain can faithfully record a partial view.

**Repair:** coverage is a first-class state variable; missingness and selective coverage cells are primary, not an appendix.

## Reviewer 4 — statistics

**Attack:** event rows are treated as independent and attacker cells are tuned after inspection.

**Repair:** trajectory seed is the independent unit; freeze attack matrix and seeds before final evidence; use paired hierarchical analysis.

## Reviewer 5 — systems

**Attack:** the envelope is too conservative to be operationally useful.

**Repair:** report the full false-PASS/abstention/latency/cost frontier. A safe but unusably abstaining method is not a win.

## Reviewer 6 — artifact

**Attack:** baseline code is a semantic port and not source reproduction.

**Repair:** label source-faithful reproduction versus semantic port; store equations, implementation notes, version/hash and deviation log.

## Drop criteria

- The proof cannot be checked under a nontrivial, observable contract.
- AOCCA and B2+B4 are identical on the primary frontier.
- A budget violation can still yield PASS without an explicit user override.
- The main result is explained by stronger compute, extra latent truth or a privileged reference.
- The closest 2026 strategic-gaming work makes the claimed contribution only an evaluation port.

