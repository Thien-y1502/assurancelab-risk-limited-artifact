# Literature ledger

Search boundary: foundational sequential inference; continuous compliance and
security assurance; sequential/fairness/ML auditing; accounting and election
sequential audits; evidence robustness; business and Boolean certification;
recent work through 2026-10-30. Preprints and products are marked explicitly.

| # | Work | Evidence type | Why it matters | Disposition |
|---:|---|---|---|---|
| 1 | NIST SP 800-137, *Information Security Continuous Monitoring* | Official guidance | Continuous visibility and control-effectiveness motivation | Foundation, not novelty |
| 2 | NIST SP 800-53A Rev. 5, *Assessing Security and Privacy Controls* | Official guidance | Assessment procedure and risk-tolerance context | Foundation |
| 3 | NIST SP 800-160 Vol. 1 Rev. 1, *Engineering Trustworthy Secure Systems* | Official guidance | Trustworthy systems and assurance reasoning boundary | Foundation |
| 4 | NISTIR 8477, *Mapping Relationships Between Documentary Standards...* | Official guidance | Crosswalks are concept mappings, not outcome proof | Scope control |
| 5 | Kellogg et al., *Continuous Compliance* (ASE 2020) | Peer-reviewed conference | Sound source-code verification on every code change | Closest deterministic compliance baseline |
| 6 | *Security assurance cases—state of the art of an emerging approach* (Empirical Software Engineering, 2021) | Peer-reviewed journal | Claims, evidence, arguments, dynamic cases | Foundation and scope boundary |
| 7 | *System security assurance: A systematic literature review* (Computer Science Review, 2022) | Peer-reviewed journal | Static/dynamic assurance landscape | Gap context |
| 8 | Hutchinson, Dekker, Rae, *Audit masquerade* (Safety Science, 2024) | Peer-reviewed journal | Documentation can create comfort without operational correction | Problem motivation |
| 9 | *Evidence-based cybersecurity policy? A meta-review of security control effectiveness* (2024) | Peer-reviewed journal | Sparse causal evidence on control effectiveness | Outcome/evidence boundary |
| 10 | Howard et al., *Time-uniform, nonparametric, nonasymptotic confidence sequences* (AOS, 2021) | Peer-reviewed journal | Core time-uniform statistics | Mathematical foundation; cannot be claimed new |
| 11 | Vovk and Wang, *E-values: Calibration, combination and applications* (AOS, 2021) | Peer-reviewed journal | e-values and merging | Mathematical foundation |
| 12 | Ramdas and Wang, *Hypothesis Testing with E-values* (2025/2026) | Research monograph | Unified e-value/e-process theory | Mathematical foundation |
| 13 | Chugg et al., *Auditing Fairness by Betting* (NeurIPS 2023) | Peer-reviewed conference | Anytime-valid sequential audit under adaptive collection and drift | Major closest work |
| 14 | Xu and Ramdas, *Online multiple testing with e-values* (AISTATS 2024) | Peer-reviewed conference | Multiple streams under arbitrary dependence | Composition baseline |
| 15 | Anaya-Quesada and Kountouris, *Sequential Hypothesis Testing for Black-Box Fairness Audits* (PMLR 2026) | Peer-reviewed conference | Tolerance-aware SPRT and audit reporting | Major closest work |
| 16 | Bharti, Pal, Sulam, *Global Sequential Testing for Multi-Stream Auditing* (2026) | Preprint | Test-martingale mergers and stopping time | Collision risk; inspect again before freeze |
| 17 | Kato and Nakagawa, *Sequential Audit Sampling with Statistical Guarantees* (2026) | Preprint | Finite-population sequential control testing | Closest traditional-audit method |
| 18 | *Risk-Limiting Audits by Stratified Union-Intersection Tests of Elections* | Peer-reviewed audit/statistics work | Risk-limited sequential certification | Conceptual ancestor |
| 19 | Ghuge, Moondra, Singh, *Stochastic Function Certification with Correlations* (accepted SODA 2027) | Peer-reviewed/accepted theory work | Cost-efficient correlated Boolean certification | Prevents an unsupported active-probing novelty claim |
| 20 | Campbell, *Adversarial Evidence-Plane Robustness for Bounded Agent Assurance* (Computers, 2026) | Peer-reviewed journal | Unsafe false establishment under deterministic mutations | Evidence-mutation collision and stress source |
| 21 | Burnat and Davidson, *A Benchmark for Strategic Auditee Gaming Under Continuous Compliance Monitoring* (2026) | Preprint | Adaptive auditee temporal gaming | Adversarial falsifier |
| 22 | *Audit-as-code: a policy-as-code framework for continuous AI assurance* (2026) | Peer-reviewed journal | Continuous gates and false-pass evaluation | Applied baseline/collision check |
| 23 | *AI in control: Rethinking cybersecurity compliance and auditing* (IST, 2026) | Peer-reviewed journal | Continuous AI audit authority/governance dimensions | Governance boundary |
| 24 | *ActiveEvidence: Decision-Focused Evidence Graphs with Verifiable Acquisition Gaps* (2026) | Preprint | Active evidence acquisition | Reason cost-aware scheduling was rejected |
| 25 | ValidAnytime documentation (2026) | Product/grey literature | Operational e-process monitoring product | Shows implementation feasibility; not academic novelty |
| 26 | AssuranceLab P1/P3/P4/P5 artifacts | Group prior work | Existing validity, drift, recovery, and transfer questions | New RQ must remain independent |

## Primary links

- https://csrc.nist.gov/pubs/sp/800/137/final
- https://csrc.nist.gov/pubs/sp/800/53/a/r5/final
- https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final
- https://doi.org/10.6028/NIST.IR.8477
- https://homes.cs.washington.edu/~mernst/pubs/continuous-compliance-ase2020.pdf
- https://doi.org/10.1007/s10664-021-09971-7
- https://doi.org/10.1016/j.cosrev.2022.100496
- https://doi.org/10.1016/j.ssci.2023.106348
- https://doi.org/10.1080/23738871.2024.2335461
- https://doi.org/10.1214/20-AOS1991
- https://doi.org/10.1214/20-AOS2020
- https://arxiv.org/abs/2410.23614
- https://papers.neurips.cc/paper_files/paper/2023/hash/1338c277525011f20166cf740952bb47-Abstract-Conference.html
- https://proceedings.mlr.press/v238/xu24a.html
- https://proceedings.mlr.press/v350/anaya-quesada26a.html
- https://arxiv.org/abs/2602.21479
- https://arxiv.org/abs/2604.06116
- https://arxiv.org/abs/2604.02611
- https://doi.org/10.3390/computers15100655
- https://arxiv.org/abs/2605.06340
- https://doi.org/10.3389/frai.2026.1759211
- https://doi.org/10.1016/j.infsof.2026.108132
- https://arxiv.org/abs/2610.20532
- https://validanytime.com/docs

# Refresh recorded 2026-10-30

The post-implementation refresh found additional nearby work that narrows, but
does not erase, the proposed positioning:

- Alademehin, *Continuous Compliance: Turning Cyber Controls into Always-On,
  Verifiable Evidence* (2026 SSRN): continuous-compliance conceptualization;
  relevant to the systems motivation, not a lifetime false-PASS theorem.
- Anaya-Quesada & Kountouris, *Sequential Hypothesis Testing for Black-Box
  Fairness Audits* (ECDA 2026, PMLR 350): direct sequential-audit collision;
  the proposed work must not claim to invent sequential auditing.
- *Adaptive auditing of AI systems with anytime-valid guarantees* (arXiv
  2605.07002, 2026): direct anytime-valid auditing collision; the cyber
  assurance typing, business formula, and false-PASS benchmark must be
  distinguished explicitly.
- Xu & Ramdas, *Online multiple testing with e-values* (AISTATS 2024): online
  e-value composition baseline.
- *Global Sequential Testing for Multi-Stream Auditing* (arXiv 2602.21479,
  2026): multi-stream sequential testing collision; motivates the finite
  business-union bound as a deliberately conservative baseline.
- *Audit-as-code: a policy-as-code framework for continuous AI assurance*
  (2026): operational evidence and deterministic policy checks; adjacent
  systems work rather than the same statistical guarantee.

These works are incorporated into the residual-collision warning in
`NOVELTY_MATRIX.md`. The novelty status remains
`SURVIVES_DOCUMENTED_SEARCH_BOUNDARY`, never “first” or “proven novel”.

