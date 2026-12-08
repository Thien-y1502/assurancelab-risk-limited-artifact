# Frozen experiment contract — pre-implementation version

Status: `FROZEN / LOCAL_IID_TIER_EXECUTED / DOCKER_IID_TIER_EXECUTED`.

## RQ

Can an anytime-valid cyber-assurance gate control lifetime false-PASS risk under
continuous monitoring and adaptive stopping while retaining useful time-to-PASS
for genuinely safe systems?

## Confirmatory hypotheses

- **H1 (validity):** under every preregistered unsafe null scenario, the proposed
  gate's probability of ever issuing `PASS` is at most its declared `alpha`, up
  to the preregistered Monte Carlo tolerance; the mathematical claim is judged
  by proof, not simulation alone.
- **H2 (peeking failure):** at least one repeated fixed-horizon baseline exceeds
  its nominal false-PASS level under indefinite or long-horizon monitoring.
- **H3 (utility):** in safe scenarios separated from the unsafe threshold by the
  preregistered margin, the proposed gate reaches `PASS` in finite time with a
  practically acceptable median evidence cost.
- **H4 (composition):** a composed business certificate respects the global
  risk budget under shared evidence and cross-stream dependence.

## Experimental units

1. A vectorized synthetic stream with known Bernoulli or bounded conditional
   mean, used to validate statistical behavior at scale.
2. A seeded Docker episode that emits operational outcomes, evidence provenance,
   and a ground-truth scenario label.
3. A complete replicate is the unit for false-PASS and stopping-time analysis;
   repeated observations inside one replicate are not treated as independent
   replicates.

## Docker archetypes

- `checkout-continuity`: transaction success and RTO breach outcomes;
- `saas-access`: unauthorized-action prevention and availability outcomes;
- `backup-recovery`: restore success, integrity, and recovery-time outcomes.

The primary confirmatory paper may use one archetype plus two transfer checks.
It must not claim enterprise prevalence or effectiveness.

## Stress matrix

- safe stationary stream;
- boundary stream;
- unsafe stationary stream;
- abrupt degradation;
- gradual drift;
- burst failures;
- autocorrelation;
- cross-control common cause;
- adaptive sampling after good observations;
- optional stopping at the first favorable point;
- missing-not-at-random evidence;
- duplicate or replayed evidence;
- threshold or claim-version change;
- shared evidence used by multiple business leaves.

## Methods and baselines

1. Proposed one-sided betting e-process / confidence-sequence gate.
2. Repeated pointwise Wald interval.
3. Repeated pointwise Clopper-Pearson interval.
4. Rolling-window pass threshold.
5. Static full-window threshold at a preregistered horizon.
6. Wald SPRT with correctly matched simple hypotheses.
7. Beta-binomial Bayesian posterior pass threshold.
8. CUSUM/EWMA warning rule, clearly labeled as a detector rather than a
   false-PASS certificate.
9. Bonferroni simultaneous leaf certificates for the composition study.
10. Current deterministic AssuranceLab gate.

No baseline may be deliberately misconfigured. Fixed-horizon methods are
evaluated both at their valid declared horizon and under the repeated-use pattern
being challenged.

## Primary endpoint

For each unsafe scenario and method:

\[
\widehat R_{FA}=\frac{1}{R}\sum_{r=1}^{R}
1\{\exists t\leq T:D_{r,t}=\mathrm{PASS}\}.
\]

Report an exact binomial confidence interval across independent replicates,
alongside the theoretical bound where one exists.

## Secondary endpoints

- time and observations to `PASS` in safe scenarios;
- time to `FAIL` after degradation;
- abstention/UNKNOWN rate at budget exhaustion;
- false-FAIL rate;
- evidence and compute cost;
- sensitivity to margin and risk-budget allocation;
- global business false-PASS rate;
- fraction of states invalidated by provenance, replay, or version checks.

## Replication plan

- Synthetic tier: 2,000 independent seeded replicates per key null condition in
  this handoff. A 10,000-replicate campaign remains a recommended precision
  upgrade before submission if the venue requires narrower intervals.
- Docker confirmatory tier: 50 independent seeds per core cell, with the number
  of core cells limited before execution to keep the campaign bounded.
- Docker sensitivity tier: 20 seeds per secondary cell.
- Seeds, horizon, thresholds, and exclusions are frozen before the first
  confirmatory run.

The 2,000-replicate local count and 500-replicate Docker count are frozen for
this handoff. They expose the pointwise-peeking failure in the bounded
experiment, but they are not a license to claim universal calibration or
enterprise performance.

## Statistical reporting

- family-wise false-assurance budget for confirmatory claims;
- exact intervals for replicate-level proportions;
- median stopping time with bootstrap interval and survival curve when censored;
- paired comparisons only when methods consume the same frozen stream;
- effect sizes and uncertainty, not p-values alone;
- no post-hoc choice of the most favorable horizon, threshold, or seed subset.

## Kill criteria

The paper is stopped or redesigned if any of the following occurs:

1. the proof cannot be made valid under the evidence contract actually used;
2. the proposed method violates its risk limit under a valid null generator;
3. a strong sequential baseline provides the same guarantee and behavior with no
   meaningful difference;
4. business composition depends on unjustified independence;
5. the result is only a restatement of auditing-fairness or finite-population
   sequential sampling;
6. useful safe scenarios remain almost always `UNKNOWN` within the declared
   evidence budget;
7. Docker results are used to claim real-enterprise effectiveness.

