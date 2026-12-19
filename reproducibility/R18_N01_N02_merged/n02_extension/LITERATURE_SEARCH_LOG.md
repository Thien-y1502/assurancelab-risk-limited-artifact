# Literature and terminology audit

Search date: 2026-10-31 (Asia/Bangkok). The search was refreshed through the current date. Sources were publisher pages, official standards/guidance pages, PMLR, ACM/IEEE records, arXiv primary records and the existing AssuranceLab reproducibility bundle. Preprints are labeled as preprints and are not treated as peer-reviewed proof.

## Query matrix

| Family | Queries / terms | Purpose |
|---|---|---|
| Problem | `continuous auditing evidence integrity cybersecurity`, `continuous control monitoring audit evidence tampering` | establish operational obstruction |
| Robust inference | `Huber robust confidence sequences`, `robust sequential testing contamination`, `non-exchangeable conformal risk control` | find mathematical equivalents |
| Online validity | `e-values online multiple testing arbitrary dependence`, `anytime-valid e-process audit` | distinguish from N01 and multiple-testing methods |
| Provenance | `message authentication provenance verification audit ICS`, `tamper evident audit logs replay`, `control-flow attestation` | find integrity-side prior art |
| Strategic adversary | `strategic auditee gaming continuous compliance`, `adversarial evidence reporting audit` | search selective reporting and gaming |
| Assurance cases | `probabilistic assurance case evidence dependency`, `security assurance confidence evidence` | search evidence composition and dependency |
| Cyber effectiveness | `cybersecurity control effectiveness causal audit`, `business resilience assurance` | avoid overlap with causal and plan-outcome candidates |

## Retained primary/relevant works

1. Wang & Ramdas, **Huber-Robust Confidence Sequences**, AISTATS 2023 / arXiv:2301.09573. Robust time-uniform mean inference under a known Huber contamination fraction; this is the closest mathematical baseline, not a cyber-audit system.
2. Xu & Ramdas, **Online multiple testing with e-values**, AISTATS 2024, PMLR 238. Online FDR control under arbitrary dependence; relevant for multi-control scheduling, not latent telemetry integrity.
3. Grünwald, Henzi & Lardy, **Anytime-Valid Tests of Conditional Independence under Model-X**, JASA 2024. Sequential e-statistics and optional stopping; different object and model-X access assumptions.
4. Vovk & Wang, **True and false discoveries with independent and sequential e-values**, Canadian Journal of Statistics 2024. E-value merging under independence/sequential assumptions; not evidence provenance.
5. **Non-Exchangeable Conformal Risk Control**, arXiv:2310.01262. Distribution-drift-aware risk control; does not model typed replay/missingness/provenance semantics.
6. Esiner et al., **Message Authentication and Provenance Verification for Industrial Control Systems**, ACM Transactions on Cyber-Physical Systems 2023. Cryptographic provenance and replay/order binding; no statistical assurance certificate.
7. **Continuous Auditing and Continuous Certification of Cloud Services in MEDINA — Security Auditor’s View**, 2024. Operational evidence integrity and continuous certification concerns; no minimax sequential uncertainty object.
8. Institute of Internal Auditors, **GTAG Continuous Auditing and Monitoring, 3rd edition**, effective 2025. Practice guidance for ongoing assurance; not a theorem or executable statistical method.
9. Burnat & Davidson, **A Benchmark for Strategic Auditee Gaming Under Continuous Compliance Monitoring**, arXiv:2605.06340, 2026. Formalizes delay, drift, cherry-pick, attrition and schedule-aware strategies in a synthetic continuous-compliance benchmark; no robust e-process or cyber-control latent-state certificate.
10. **TRACE: Runtime Governance, Containment, and Evidence for Autonomous AI Agent Operations**, IEEE Access 2026. Signed policy bundles, independent telemetry and tamper-evident chains; explicitly reports instrument-validity and cross-platform limitations, and does not solve robust statistical audit inference.
11. **TRACE: Tamper-Resistant Accountability and Cryptographic Evidence for Multi-Agent AI Systems**, IEEE BigDataSecurity 2026. Provenance graph, Merkle commitments and attribution; system accountability rather than control-effectiveness assurance.
12. **It’s a Feature, Not a Bug: Secure and Auditable State Rollback for Confidential Cloud Applications**, IEEE S&P 2026. Handles authorized rollback and tamper-evident state transitions; not an audit inference method.
13. **Optimized Post-Quantum Attribute-Based Logging for Real-Time and Tamper-Evident Cloud Forensics**, IEEE Transactions on Cloud Computing 2026. Integrity/authorization/log verification; no statistical false-PASS guarantee.
14. Bader et al., **Managing security evidence in safety-critical organizations**, Journal of Systems and Software 2024. Interview evidence that organizational evidence management is immature; motivates typed evidence but does not provide the method.
15. **Control-flow attestation: Concepts, solutions, and open challenges**, Computers & Security 2025. Runtime behavior attestation survey; relevant to independent evidence sources.
16. Woods & Seymour, **Evidence-based cybersecurity policy? A meta-review of security control effectiveness**, Journal of Cyber Policy 2024. Shows implementation quality and causal interpretation are unresolved; relevant domain motivation.
17. Slapničar et al., **Effectiveness of cybersecurity audit**, International Journal of Accounting Information Systems 2022. Measures audit effectiveness with survey data; not sequential or adversarial evidence inference.
18. **Empirically evaluating the effect of security precautions on cyber incidents**, Computers & Security 2023. Instrumental-variable study of security precautions; informs domain validity and causal confounding, not our method.
19. **Confidence in Assurance 2.0 Cases**, arXiv:2409.10665. Logical/probabilistic/dialectical confidence in assurance cases; evidence aggregation differs from time-uniform latent-state inference.
20. **Increasing the Confidence in Security Assurance Cases using Game Theory**, ARES 2024. Runtime game-theoretic assurance case extension; no contamination/missingness certificate.
21. **Risk-limiting Financial Audits via Weighted Sampling without Replacement**, arXiv:2305.06884. Statistical risk-limiting audit construction; a cross-domain baseline for bounded audit risk.
22. **Sequential Audit Sampling with Statistical Guarantees**, arXiv:2604.06116. Sequential audit sampling with ex-ante error control; financial audit scope and no cyber telemetry integrity channel.
23. **A Benchmark for Strategic Auditee Gaming...** forward/backward neighborhood. The 2026 benchmark is the strongest current collision on strategic reporting, so it must be included as a stress-test comparator rather than ignored.

## Negative evidence found

- Provenance systems alone do not establish that the telemetry represents the complete or relevant population.
- Robust confidence sequences assume a specified contamination model and known or bounded contamination level; the guarantee is not automatic when coverage is strategic or the budget is unknown.
- Continuous-auditing guidance emphasizes evidence quality and ownership but does not provide a formal time-uniform certificate.
- Strategic-gaming benchmarks can show evasion of static audit schedules, but the benchmark itself is not a proof that an adaptive statistical certificate is sound.
- The existing internal p1–p5 artifacts cover validity, causal controls, drift, plan/outcome alignment and transferability; they do not contain a theorem for adversarial observability.

## Search boundary and residual risk

The search covered the listed terminology families, primary records and 2022–2026 frontier sources plus foundational e-value/provenance work. It did not include paywalled full-text inspection for every result, proprietary GRC products, or every security-assurance standard implementation. Novelty therefore remains a documented search-boundary statement, not a claim of priority.

