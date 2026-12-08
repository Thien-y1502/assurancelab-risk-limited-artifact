# Theory note

## 1. Claim semantics

Let `X_t in [0,1]` be a typed operational loss or violation observation and
`F_t` the evidence history available to the auditor. For an unacceptable loss
threshold `tau_u`, define

\[
\mathcal H_{unsafe}=\{P:E_P[X_t\mid\mathcal F_{t-1}]\geq\tau_u
\text{ for every monitored }t\}.
\]

A decision process is anytime-valid for false assurance at level `alpha` if

\[
\sup_{P\in\mathcal H_{unsafe}}
P_P(\exists t:D_t=\mathrm{PASS})\leq\alpha.
\]

This is stronger than controlling the error at each time separately.

## 2. Candidate leaf certificate

Set `Z_t = tau_u - X_t`. Under the unsafe null,
`E[Z_t | F_{t-1}] <= 0`. For a predictable nonnegative bet `lambda_t` chosen so
that every factor remains nonnegative,

\[
E_t=\prod_{i=1}^{t}(1+\lambda_i Z_i), \qquad E_0=1,
\]

is a candidate nonnegative supermartingale under the declared conditional-mean
null. Ville's inequality then gives

\[
P(\sup_t E_t\geq 1/\alpha)\leq\alpha.
\]

The engine may issue `PASS` only when `E_t >= 1/alpha`. The bet-selection rule
must be predictable and recorded. This simple construction is an initial proof
vehicle, not yet the final power-optimal method.

## 3. Abstaining semantics

Use two separated thresholds:

- `tau_s`: loss considered acceptably safe;
- `tau_u`: loss considered unacceptably high;
- `tau_s < tau_u`: indifference region.

One sequential process can accumulate evidence against the unsafe null and
another against the safe null. The engine returns:

- `PASS`: unsafe null rejected within its risk budget;
- `FAIL`: safe null rejected within its risk budget;
- `UNKNOWN`: neither boundary crossed;
- `CONFLICT`: both are crossed, assumptions change, or provenance is invalid;
- existing fail-closed states remain available for stale or malformed evidence.

`UNKNOWN` is not converted into `PASS` when a time or sample budget expires.

## 4. Business composition

Let a business objective be a preregistered monotone Boolean formula
`phi(C_1, ..., C_m)` over typed leaf claims. Allocate leaf risk budgets
`alpha_j` with `sum_j alpha_j <= alpha_B`. If every leaf confidence sequence is
simultaneously valid for all time, then evaluating `phi` on certified leaf
states cannot create a false business PASS unless at least one leaf certificate
is wrong. A union bound therefore provides the candidate global guarantee

\[
P(\exists t: B_t=\mathrm{PASS}\ \land\ \phi(C(t))=0)
\leq\sum_j\alpha_j\leq\alpha_B.
\]

This remains conservative under arbitrary cross-leaf dependence, including
shared telemetry. Power and budget allocation may later be optimized, but the
first implementation must preserve this simple auditable bound.

## 5. What is and is not mathematically new

The e-process, Ville bound, confidence-sequence duality, and union bound are
established mathematics. The candidate novelty is their typed compilation into
cyber-assurance PASS semantics and business-objective certificates, plus an
adversarial benchmark that measures lifetime false-PASS risk.

The separate proof audit is recorded in `THEORY_PROOF.md`. The mathematical
guarantee is marked `PASS UNDER DECLARED ASSUMPTIONS`; it is not a guarantee
against malformed evidence, a violated loss contract, or enterprise drift.

## 6. Boundary conditions that must be tested

1. Non-predictable tuning of `lambda_t` can invalidate the guarantee.
2. Reusing the same event as if it were independent evidence must not multiply
   wealth twice.
3. A changing threshold creates a new claim version; it cannot silently inherit
   the old certificate.
4. Missing or stale evidence cannot be imputed as zero loss.
5. Conditional-mean validity does not imply that a Docker simulator estimates a
   real enterprise's incident rate.
6. A direct business-outcome certificate and a control-level certificate answer
   different questions and must remain typed separately.

