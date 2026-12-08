# Closest-work forensic matrix

| Work | Object / access model | What it guarantees or measures | Collision class | Exact differentiator required for AOCCA |
|---|---|---|---|---|
| Wang & Ramdas 2023 | Huber-contaminated iid stream; robust confidence sequence | time-uniform mean coverage under known contamination | theoretical-extension risk | typed cyber evidence channel, missingness/replay/coverage semantics, fail-closed audit decision and reduction to N01 |
| Xu & Ramdas 2024 | online e-values with arbitrary dependence | online FDR control | objective/guarantee collision | false-PASS control for latent control state, not FDR; prove which dependence and evidence assumptions are needed |
| Grünwald et al. 2024 | model-X conditional independence; sequential e-values | anytime-valid conditional-independence testing | e-process collision | no model-X assumption; observable provenance and business-control loss; different estimand |
| Esiner et al. 2023 F2-Pro | cryptographic provenance path for ICS messages | source/path authenticity and replay/order resistance | mechanism adjacency | convert integrity metadata into a statistical observability budget and abstention semantics |
| MEDINA 2024 | cloud continuous certification evidence | operational evidence validation and tamper concerns | system-level overlap | formal ambiguity set and time-uniform risk guarantee |
| GTAG 2025 | practice guidance for continuous audit/monitoring | ongoing risk/control assessment | application/practice overlap | executable mathematical certificate with falsifiable calibration |
| Burnat & Davidson 2026 | synthetic auditee–auditor temporal game | strategic delay/drift/attrition/schedule evasion | problem/evaluation collision | cyber control telemetry, latent-state ambiguity, robust certificate; use their probes as adversarial stress cells |
| TRACE IEEE Access 2026 | signed policy, independent telemetry, containment and evidence chains | runtime governance and reconstruction | system architecture overlap | statistical assurance of control/business outcome, not agent runtime containment |
| TRACE BigDataSecurity 2026 | provenance graph + Merkle commitments + attribution | tamper-evident forensic reconstruction | provenance overlap | certificate for residual uncertainty despite valid-but-incomplete evidence |
| Rebound IEEE S&P 2026 | authenticated state transitions and authorized rollback | rollback integrity | integrity mechanism adjacency | assurance over observed control effectiveness under missing/replayed evidence |
| Assurance 2.0 / Confidence in Assurance Cases | probabilistic and logical assurance-case confidence | evidence/argument confidence aggregation | representation overlap | sequential latent-state set and explicit adversarial observation contract |
| Internal p1 validity | evidence-to-outcome validity and adversarial cases | calibration/false assurance in bounded simulator | internal overlap | p1 is an outcome-validity study; AOCCA must introduce a distinct robust inference object and theorem |
| Internal AL-Q1-N01 | anytime e-process for clean evidence | lifetime false-PASS control | direct parent method | `ε=μ=η=0` reduction, plus nontrivial adversarial regime where N01 is invalid or overconfident |

## Reviewer-2 collision statement

> “This is Huber-robust confidence sequences plus a provenance check applied to cyber audit.”

This criticism is currently credible. It is the main reason the candidate is not yet approved for implementation. The method can proceed only if the formal object is more than a serial composition: the ambiguity set, decision rule, and theorem must expose a property unavailable to either component alone, and the benchmark must include matched Huber-RCS and provenance-only baselines.

