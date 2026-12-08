# AL-Q1-N01 benchmark report

This report is generated from bounded Bernoulli streams. The unsafe calibration scenario uses `p_loss = tau_unsafe`; the safe scenario uses `p_loss = tau_safe / 2`. A PASS is counted if it occurs at any time up to the frozen horizon.

- tau_unsafe: `0.2`
- tau_safe: `0.05`
- alpha: `0.05`
- replicates per scenario/method: `2000`
- horizon: `1000`
- seed base: `20261030`

| Scenario | Method | False PASS | Wilson 95% | Median stop |
|---|---|---:|---|---:|
| unsafe_boundary | anytime_eprocess | 0.0305 | [0.0238, 0.0390] | 64 |
| unsafe_boundary | pointwise_repeated_normal | 0.4490 | [0.4273, 0.4709] | 43 |
| unsafe_boundary | fixed_horizon_normal | 0.0535 | [0.0445, 0.0642] | 1000 |
| unsafe_boundary | likelihood_ratio | 0.0540 | [0.0449, 0.0648] | 27 |
| safe | anytime_eprocess | 1.0000 | [0.9981, 1.0000] | 38 |
| safe | pointwise_repeated_normal | 1.0000 | [0.9981, 1.0000] | 20 |
| safe | fixed_horizon_normal | 1.0000 | [0.9981, 1.0000] | 1000 |
| safe | likelihood_ratio | 1.0000 | [0.9981, 1.0000] | 18 |

## Interpretation boundary

The benchmark checks calibration and optional-stopping exposure only. It does not establish power under all alternatives, enterprise effectiveness, ISO/NIST conformity, or robustness to an adversary that violates the declared loss model.

## Reproduction

```text
py benchmarks/anytime_false_assurance.py --replicates 2000 --horizon 1000 --seed 20261030 --out-dir <output>
```
