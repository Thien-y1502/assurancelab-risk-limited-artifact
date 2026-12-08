# Proposed library and Docker architecture

Status: design only; no implementation exists yet.

## Reused AssuranceLab modules

| Existing module | Role in AL-Q1-N01 |
|---|---|
| `contracts` | Bind claim, threshold, business scope, evidence schema, and validity period |
| `engine` | Integrate certificate state into existing fail-closed decision semantics |
| `semantics` | Keep operational outcome, control evidence, and standard mapping as different types |
| `provenance` / `ledger` | Record unique evidence IDs, lineage, certificate updates, and claim versions |
| `replay` | Recompute a certificate from a frozen stream and verify deterministic state transitions |
| `trusted_time` | Define event time, ingestion time, stopping time, and stale-evidence behavior |
| `telemetry` / `adapters` | Convert Docker observations into typed bounded losses without deciding PASS |
| `faults` | Inject drift, missingness, replay, burst failures, and common-cause faults |
| `baselines` | Host matched fixed-window, sequential, Bayesian, and warning-only comparators |
| `benchmark` / `statistics` | Run seeded campaigns and calculate replicate-level estimands |

## Proposed modules

### `assurance_lab.anytime`

- `BettingEProcess`
- `BernoulliMixtureEProcess` or an audited equivalent
- `ConfidenceSequence`
- `PredictableBetPolicy`
- serialization and replay checks

### `assurance_lab.certificates`

- `LossContract`
- `AssuranceThresholds`
- `AnytimeCertificate`
- `CertificateDecision`
- `CertificateProvenance`

### `assurance_lab.risk_budget`

- immutable global budget;
- leaf allocation;
- spending ledger;
- rejection of budget reuse or silent claim-version inheritance.

### `assurance_lab.business_formula`

- parsed monotone formula over typed claims;
- leaf-to-business trace;
- global PASS only from certified leaves;
- explicit handling of shared evidence without independence multiplication.

### `benchmarks.anytime_false_assurance`

- synthetic generator;
- Docker scenario runner;
- optional-stopping adversary;
- evidence replay/duplication mutator;
- baseline harness;
- frozen scorer and replicate-level result schema.

## Intended user flow

```python
contract = LossContract(
    claim_id="checkout.rto",
    metric="rto_breach",
    safe_threshold=0.01,
    unsafe_threshold=0.03,
    risk_budget=0.01,
)

certificate = AnytimeCertificate.from_contract(contract)

for event in checkout_events:
    certificate.update(event)
    if certificate.decision.is_terminal:
        break
```

The example is an API sketch only. Thresholds are illustrative and not a
recommended enterprise policy.

## Docker module contract

Each Docker experimental module must emit:

- scenario ID and immutable configuration digest;
- seed and replicate ID;
- event and ingestion timestamps;
- bounded operational outcome;
- evidence ID and provenance;
- ground-truth scenario class used only by the benchmark scorer;
- method decision at each monitored time;
- stopping reason and certificate digest.

No Docker label is treated as proof of real-enterprise effectiveness.

