# Formal object (candidate, not yet proven)

## 1. State and access model

At event time `t`, the latent control loss is `Y_t ∈ [0,1]`. The auditor receives:

```text
X_t        observed loss/violation signal
O_t        coverage indicator (1 if event is observed)
D_t        delay metadata and event-time/receipt-time pair
R_t        replay/duplicate indicator from provenance verifier
A_t        authentication/integrity result
C_t        business context and control identifier
```

The source may be adaptive, but the attack budget must be explicit. A candidate contract is:

```text
sum_t (1-O_t) / n <= μ       missingness budget
sum_t 1{corrupted_t} / n <= ε       contamination budget
max_t delay_t <= Δ            bounded delay, or UNKNOWN if violated
P(undetected replay) <= η     provenance-verifier residual risk
```

The first implementation must keep `ε`, `μ`, `Δ` and `η` visible. They may not be inferred from a favorable trace after seeing results.

## 2. Ambiguity set

Let `U_t(ε, μ, Δ, η)` be the set of latent paths and observation channels consistent with the frozen contract, accepted provenance records, event-time ordering, and the four budgets above. The candidate assurance envelope is:

```text
Envelope_t = { latent risk path : path is compatible with accepted evidence
               and the declared observability budgets }
```

The central quantity is a worst-case conditional mean or risk functional over this set, not the mean of the received rows alone.

## 3. Candidate certificate

The proposed certificate is a robust sequential process `E_t^AOCCA` or its confidence-sequence dual. The construction is not frozen until the proof maps every term to code. The intended target is:

```text
under H_unsafe and the declared contamination/coverage/provenance contract,
P(there exists t: statistical PASS and integrity state ACCEPT)
    <= α_stat + η_prov
```

The theorem must make clear whether `η_prov` is a cryptographic assumption, a measured verifier error, or an externally supplied risk budget. It must not be silently called zero.

## 4. Decision rule

```text
if provenance invalid, replay unresolved, or budget exceeded:
    INTEGRITY_BREACH
elif worst-case lower/upper envelope cannot separate safe and unsafe thresholds:
    UNKNOWN
elif robust sequential certificate crosses safe threshold:
    PASS
elif robust sequential certificate crosses unsafe threshold:
    FAIL
else:
    UNKNOWN
```

`PASS` is therefore stronger than “the observed sample looks safe”. It means every admissible evidence-consistent latent state passes the frozen bound. If this requirement causes too much abstention, that is an explicit operating-point result, not a reason to weaken the rule after looking at outcomes.

## 5. Theorem targets

Only the following are candidate theorem targets:

1. **Time-uniform false-PASS bound.** Under the frozen observation contract, the probability of ever issuing unsafe PASS is bounded by the declared statistical plus residual provenance budget.
2. **Sound abstention.** If evidence budgets are violated or the ambiguity set contains both safe and unsafe paths, the decision cannot be PASS.
3. **Reduction to N01.** With `ε=μ=η=0`, no delay and valid evidence, AOCCA reduces to the N01 certificate (or a formally documented special case).
4. **Nontriviality.** For at least one adversarial regime, N01 issues a false PASS or must rely on an invalid assumption while AOCCA either abstains or remains calibrated.

Theorem 2 is a soundness property; it is not a theorem of usefulness. The experiment must still measure abstention and detection delay.

