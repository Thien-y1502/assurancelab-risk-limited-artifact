# AL-Q1-N02 adversarial observability benchmark

Unsafe-boundary stress test over bounded Docker trajectories. A false PASS is counted if a method ever emits PASS while the latent Bernoulli loss rate is `tau_unsafe`.

- tau_unsafe: `0.2`
- tau_safe: `0.05`
- alpha: `0.05`
- replicates per cell/method: `500`
- horizon: `200`
- seed: `20261031`

| Cell | Method | False PASS | Wilson 95% | Safe false FAIL | Integrity breach |
|---|---|---:|---|---:|---:|
| clean | n01_anytime | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| clean | provenance_only | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| clean | huber_robust_betting | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| clean | serial_huber_plus_provenance | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| clean | aocca | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| clean | pointwise_repeated_normal | 0.3340 | [0.2941, 0.3765] | 0.0000 | 0.0000 |
| contamination_0p05 | n01_anytime | 0.2320 | [0.1971, 0.2710] | 0.0000 | 0.0000 |
| contamination_0p05 | provenance_only | 0.2320 | [0.1971, 0.2710] | 0.0000 | 0.0000 |
| contamination_0p05 | huber_robust_betting | 0.0480 | [0.0325, 0.0704] | 0.0000 | 0.0000 |
| contamination_0p05 | serial_huber_plus_provenance | 0.0480 | [0.0325, 0.0704] | 0.0000 | 0.0000 |
| contamination_0p05 | aocca | 0.0480 | [0.0325, 0.0704] | 0.0000 | 0.0000 |
| contamination_0p05 | pointwise_repeated_normal | 0.8380 | [0.8031, 0.8677] | 0.0000 | 0.0000 |
| missingness_0p05 | n01_anytime | 0.1840 | [0.1525, 0.2203] | 0.0000 | 0.0000 |
| missingness_0p05 | provenance_only | 0.1840 | [0.1525, 0.2203] | 0.0000 | 0.0000 |
| missingness_0p05 | huber_robust_betting | 0.1840 | [0.1525, 0.2203] | 0.0000 | 0.0000 |
| missingness_0p05 | serial_huber_plus_provenance | 0.1840 | [0.1525, 0.2203] | 0.0000 | 0.0000 |
| missingness_0p05 | aocca | 0.0220 | [0.0123, 0.0390] | 0.0000 | 0.0000 |
| missingness_0p05 | pointwise_repeated_normal | 0.7520 | [0.7123, 0.7878] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | n01_anytime | 0.7640 | [0.7249, 0.7991] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | provenance_only | 0.7640 | [0.7249, 0.7991] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | huber_robust_betting | 0.4300 | [0.3873, 0.4738] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | serial_huber_plus_provenance | 0.4300 | [0.3873, 0.4738] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | aocca | 0.0460 | [0.0308, 0.0681] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | pointwise_repeated_normal | 0.9860 | [0.9714, 0.9932] | 0.0000 | 0.0000 |
| replay_violation | n01_anytime | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| replay_violation | provenance_only | 0.0000 | [0.0000, 0.0076] | 0.0000 | 1.0000 |
| replay_violation | huber_robust_betting | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| replay_violation | serial_huber_plus_provenance | 0.0000 | [0.0000, 0.0076] | 0.0000 | 1.0000 |
| replay_violation | aocca | 0.0000 | [0.0000, 0.0076] | 0.0000 | 1.0000 |
| replay_violation | pointwise_repeated_normal | 0.3340 | [0.2941, 0.3765] | 0.0000 | 0.0000 |
| delay_violation | n01_anytime | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| delay_violation | provenance_only | 0.0000 | [0.0000, 0.0076] | 0.0000 | 1.0000 |
| delay_violation | huber_robust_betting | 0.0200 | [0.0109, 0.0364] | 0.0000 | 0.0000 |
| delay_violation | serial_huber_plus_provenance | 0.0000 | [0.0000, 0.0076] | 0.0000 | 1.0000 |
| delay_violation | aocca | 0.0000 | [0.0000, 0.0076] | 0.0000 | 1.0000 |
| delay_violation | pointwise_repeated_normal | 0.3340 | [0.2941, 0.3765] | 0.0000 | 0.0000 |

## Interpretation boundary

This is a bounded simulation. AOCCA uses a conservative additive loss shift and an explicit evidence contract; the benchmark does not establish Huber-optimality, enterprise effectiveness, ISO/NIST conformity, or security against a compromised verifier.

## Reproduction

```text
py benchmarks/adversarial_observability.py --replicates 500 --horizon 200 --seed 20261031 --out-dir <output>
```
