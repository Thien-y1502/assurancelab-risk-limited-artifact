# AL-Q1-N02 adversarial observability benchmark

Unsafe-boundary stress test over bounded Docker trajectories. A false PASS is counted if a method ever emits PASS while the latent Bernoulli loss rate is `tau_unsafe`.

- tau_unsafe: `0.2`
- tau_safe: `0.05`
- alpha: `0.05`
- replicates per cell/method: `2000`
- horizon: `200`
- seed: `20261031`

| Cell | Method | False PASS | Wilson 95% | Safe false FAIL | Integrity breach |
|---|---|---:|---|---:|---:|
| clean | n01_anytime | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| clean | provenance_only | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| clean | huber_robust_betting | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| clean | serial_huber_plus_provenance | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| clean | aocca | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| clean | pointwise_repeated_normal | 0.3590 | [0.3383, 0.3803] | 0.0000 | 0.0000 |
| contamination_0p05 | n01_anytime | 0.2940 | [0.2744, 0.3143] | 0.0000 | 0.0000 |
| contamination_0p05 | provenance_only | 0.2940 | [0.2744, 0.3143] | 0.0000 | 0.0000 |
| contamination_0p05 | huber_robust_betting | 0.0525 | [0.0436, 0.0632] | 0.0000 | 0.0000 |
| contamination_0p05 | serial_huber_plus_provenance | 0.0525 | [0.0436, 0.0632] | 0.0000 | 0.0000 |
| contamination_0p05 | aocca | 0.0525 | [0.0436, 0.0632] | 0.0000 | 0.0000 |
| contamination_0p05 | pointwise_repeated_normal | 0.8385 | [0.8217, 0.8540] | 0.0000 | 0.0000 |
| missingness_0p05 | n01_anytime | 0.2320 | [0.2140, 0.2510] | 0.0000 | 0.0000 |
| missingness_0p05 | provenance_only | 0.2320 | [0.2140, 0.2510] | 0.0000 | 0.0000 |
| missingness_0p05 | huber_robust_betting | 0.2320 | [0.2140, 0.2510] | 0.0000 | 0.0000 |
| missingness_0p05 | serial_huber_plus_provenance | 0.2320 | [0.2140, 0.2510] | 0.0000 | 0.0000 |
| missingness_0p05 | aocca | 0.0325 | [0.0256, 0.0412] | 0.0000 | 0.0000 |
| missingness_0p05 | pointwise_repeated_normal | 0.7585 | [0.7393, 0.7768] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | n01_anytime | 0.7705 | [0.7516, 0.7884] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | provenance_only | 0.7705 | [0.7516, 0.7884] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | huber_robust_betting | 0.4390 | [0.4174, 0.4608] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | serial_huber_plus_provenance | 0.4390 | [0.4174, 0.4608] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | aocca | 0.0535 | [0.0445, 0.0642] | 0.0000 | 0.0000 |
| contamination_missingness_0p05 | pointwise_repeated_normal | 0.9805 | [0.9735, 0.9857] | 0.0000 | 0.0000 |
| replay_violation | n01_anytime | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| replay_violation | provenance_only | 0.0000 | [0.0000, 0.0019] | 0.0000 | 1.0000 |
| replay_violation | huber_robust_betting | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| replay_violation | serial_huber_plus_provenance | 0.0000 | [0.0000, 0.0019] | 0.0000 | 1.0000 |
| replay_violation | aocca | 0.0000 | [0.0000, 0.0019] | 0.0000 | 1.0000 |
| replay_violation | pointwise_repeated_normal | 0.3590 | [0.3383, 0.3803] | 0.0000 | 0.0000 |
| delay_violation | n01_anytime | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| delay_violation | provenance_only | 0.0000 | [0.0000, 0.0019] | 0.0000 | 1.0000 |
| delay_violation | huber_robust_betting | 0.0305 | [0.0238, 0.0390] | 0.0000 | 0.0000 |
| delay_violation | serial_huber_plus_provenance | 0.0000 | [0.0000, 0.0019] | 0.0000 | 1.0000 |
| delay_violation | aocca | 0.0000 | [0.0000, 0.0019] | 0.0000 | 1.0000 |
| delay_violation | pointwise_repeated_normal | 0.3590 | [0.3383, 0.3803] | 0.0000 | 0.0000 |

## Interpretation boundary

This is a bounded simulation. AOCCA uses a conservative additive loss shift and an explicit evidence contract; the benchmark does not establish Huber-optimality, enterprise effectiveness, ISO/NIST conformity, or security against a compromised verifier.

## Reproduction

```text
py benchmarks/adversarial_observability.py --replicates 2000 --horizon 200 --seed 20261031 --out-dir <output>
```
