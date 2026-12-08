# AL-Q1-N01 — Anytime-valid false-assurance control

## Milestone status

- Date of literature refresh: 2026-10-30.
- Decision: `CONDITIONALLY_READY_FOR_AGENT_MANUSCRIPT_DRAFTING`.
- Novelty status: `SURVIVES_DOCUMENTED_SEARCH_BOUNDARY` (not a priority claim).
- Implementation: `PASS` for the bounded leaf/composition kernel.
- Local experiment execution: `PASS` for the frozen iid calibration tier.
- Docker execution: `PASS` for the bounded iid container reproduction.
- Manuscript readiness: `NOT_READY_FOR_SUBMISSION`; this package is a complete
  evidence handoff for a writing/review agent.

The release label means the source, proof audit, benchmark, raw results, and
reviewer material are packaged for the next agent. It does not mean that the
method is proven in an enterprise, ISO/NIST conformant, Q1-ready, or
submission-ready.

## Working title

**Anytime-Valid Cyber Assurance: Controlling Lifetime False-PASS Risk under
Continuous Monitoring**

The title is provisional and must not be used to claim priority.

## Central research question

Can a continuous cybersecurity audit issue a `PASS` decision at any
data-dependent time while bounding the probability that it ever issues `PASS`
for an operationally unsafe control or business objective?

## Scientific obstruction

A fixed-horizon confidence interval, p-value, or threshold may be defensible at
one predeclared time. Reusing the same rule after every new observation creates
repeated opportunities to pass by chance. Continuous monitoring therefore needs
a lifetime false-assurance guarantee, not only a pointwise accuracy number.

The candidate studies the risk

\[
R_{FA}=\sup_{P\in\mathcal H_{unsafe}}
P_P\{\exists t: D_t=\mathrm{PASS}\},
\]

where `D_t` is the assurance decision after the evidence available at time `t`.

## Proposed technical object

An **Anytime Assurance Certificate (AAC)** consists of:

1. a typed operational loss or violation measure;
2. an unacceptable threshold and an optional safe threshold separated by an
   indifference region;
3. an e-process or equivalent confidence sequence valid under the declared
   filtration and sampling contract;
4. a predictable risk budget;
5. a decision state (`PASS`, `FAIL`, `UNKNOWN`, or `CONFLICT`);
6. provenance identifying the evidence, claim, threshold, assumptions, and
   stopping time;
7. an optional monotone business formula that composes leaf certificates under
   a global false-assurance budget.

## Intended contribution boundary

The paper must not claim to invent e-values, e-processes, confidence sequences,
sequential testing, fault trees, or assurance cases. The candidate contribution
is the cyber-assurance problem formulation, false-PASS semantics, typed
certificate/compiler, bounded composition rule, and a falsification benchmark
that stresses optional stopping, adaptive evidence collection, shared evidence,
drift, missingness, and evidence replay.

## Why this is independent from the existing AssuranceLab seed papers

- P1 asks whether decisions predict bounded business-resilience outcomes better
  than static compliance scores.
- P3 asks how quickly claims become stale under drift.
- P4 asks whether continuity-plan claims match executed recovery outcomes.
- AL-Q1-N01 asks whether the probability of **ever issuing an unsafe PASS** is
  bounded when evidence is monitored indefinitely and stopping is adaptive.

The new paper may reuse their Docker scenarios, but it has a different estimand,
null hypothesis, failure criterion, and mathematical mechanism.

## Handoff contents

- `THEORY_PROOF.md`: proof and falsifier audit for the exact implementation;
- `source_snapshot/` and `tests/test_anytime.py`: executable kernel and
  unit contracts;
- `results/`: 2,000-replicate raw JSON,
  generated report, command line, and figures;
- `docker_results/`: 500-replicate container output, image/run log, and figures;
- `azure_results/`: independent Azure ACI replication, logs, image digest, and
  cleanup record;
- `docker-compose.anytime.yml` and `Dockerfile.anytime`: container recipe and
  locked-wheel execution;
- `FINAL_STATUS.md`, `CLAIM_LEDGER_FINAL.json`, and the review ledgers: what
  can be written, what remains conditional, and what must not be claimed.

The next writing agent should use the observed results as a bounded calibration
study, refresh the closest-work audit at the target venue date, and retain the
explicit limitations on independent replication, drift, and enterprise scope.

