# Novelty falsification audit

## State

`SURVIVES_DOCUMENTED_SEARCH_BOUNDARY` with `HIGH` collision risk. This is the strongest honest state after the current search, not “proven novel”.

## Candidate DNA

- **Obstruction:** the audit sees a stream of evidence, not the latent control state; evidence can be incomplete or adversarially selected.
- **Technical object:** an ambiguity set over latent evidence-consistent paths plus an integrity-adjusted anytime certificate.
- **Mechanism:** separate statistical uncertainty from typed observability uncertainty and propagate both through a minimax sequential decision rule.
- **Algorithmic consequence:** PASS is disallowed when the worst-case admissible path is unsafe; invalid provenance yields INTEGRITY_BREACH rather than a silently widened interval.
- **Predicted property:** under declared budgets, false-PASS remains within the joint budget; under budget violation, the method abstains instead of preserving a false PASS.
- **Falsifier:** Huber-RCS or a simpler baseline achieves the same guarantee and operating frontier under the same information; then the proposed object is not a new method.

## Equivalence attacks performed

1. **Reparameterization:** replacing “observability envelope” by a robust confidence interval does not count as novelty.
2. **Module composition:** provenance verifier + e-process is rejected unless the coupled decision rule yields a new guarantee.
3. **Application-only:** a cyber-control simulator alone is not a contribution.
4. **Stronger backbone/compute:** no learned detector is allowed to explain the main result.
5. **Evaluation-only:** the Burnat–Davidson strategic-gaming benchmark is a close stress-test source; a new simulator alone would be weak.
6. **Theory padding:** the reduction theorem is necessary for consistency but is not sufficient novelty.

## Surviving gap statement

Within the documented search boundary, no materially equivalent work was located that jointly provides: (i) a time-uniform assurance decision for a latent cybersecurity control/business state, (ii) a typed ambiguity set covering missingness, delay and replay/coverage attacks, (iii) a fail-closed integrity state, and (iv) a matched Docker-reproducible benchmark that separates statistical false-PASS from evidence-integrity failure. This statement must be re-searched before experiment freeze and submission.

## Required redesign if the collision survives

- **MERGE:** use AOCCA as a robustness extension of AL-Q1-N01 and do not market as independent method paper.
- **RESCOPE:** publish an impossibility/boundary paper about when audit PASS is unidentifiable under strategic coverage.
- **DROP:** if no theorem or matched baseline separates it from Huber-RCS + provenance gate.

