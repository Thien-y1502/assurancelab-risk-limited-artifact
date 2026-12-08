# Locked targeted contract: AL-Q1-N02 exact envelope and MNAR follow-up

## Single scientific question
Does a pathwise robust sequential certificate, calculated from the same information admitted to the old shifted AOCCA, preserve favorable-decision calibration under selective missingness without losing all safe-side usefulness?

## Independent unit, population and estimands
- One synthetic trajectory from a prespecified seed, length T=200.
- Latent unsafe Bernoulli(p=.20), latent safe Bernoulli(p=.025), treated as separate evaluation populations.
- Main endpoint: FP_any = I(exists t, status(t)=PASS), measured at event-time step, not final status.
- Secondary: safe PASS probability by T, first-PASS stopping time conditional on crossing, final state proportions, late breach after PASS, computational cost.

## Frozen mechanisms
- Exact envelope pass-side: g(y)=1+0.5(.20-y); missing slots y=1; up to floor(epsilon*T) received values set to y=1 in least-favorable calculation. Upper or latent-oracle information must not be seen at runtime.
- For safe-to-fail decision: h(y)=1+0.5(y-.05); missing slots y=0; up to floor(epsilon*T) received values set to y=0. This is a symmetric **diagnostic extension** of the pathwise argument; the main article's MNAR guarantee concerns the favorable side.
- Original shifted AOCCA unmodified, Huber and serial baselines unmodified; simple input-equal impute-1 controls.
- T=200, alpha=.05 per side, lambda=.5, (epsilon,mu) cells predeclared, host seed 20261101, R=2000 per cell and risk regime.
- Baseline information access: all accepted methods see the same sanitized event fields; `latent_loss` stored only by scorer.

## Protocol boundary
A trusted schedule enumerates each slot, including explicit missing records. Input count/IDs are checked offline by this harness. Independent online slot attestation is not established by this synthetic run. Corruption caps are declared and generated within bound; these stress tests do not measure real-world eta_C.

## Status
The accompanying runner has passed only a deterministic smoke test and a two-trajectory I/O integration check (not research evidence). The user runs the new locked experiment and returns the raw output ZIP. Any post-hoc algorithm/parameter change requires a separately identified exploratory run.
