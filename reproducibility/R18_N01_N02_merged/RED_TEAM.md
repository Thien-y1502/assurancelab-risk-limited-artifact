# Adversarial prerelease review

## Pass A — statistics/theory reviewer

### Attack A1: this is only e-processes applied to a new noun

**Assessment:** serious. The mathematical building blocks are established.

**Required repair:** the paper must contribute a precise false-PASS estimand,
typed assurance contract, auditable composition semantics, and falsification
benchmark. If implementation reduces to a one-line e-process wrapper, kill the
paper.

### Attack A2: reversing the null is mathematically trivial

**Assessment:** valid criticism.

**Required repair:** novelty cannot rest on null reversal. It must demonstrate
that conventional monitoring optimizes false alarms while assurance needs a
different error direction, abstention rule, evidence typing, and business-level
risk budget. Compare against correctly reversed strong sequential baselines.

### Attack A3: conditional-mean assumptions are hidden

**Assessment:** critical.

**Required repair:** encode the filtration, boundedness, predictability, evidence
deduplication, and sampling contract in the certificate. Any violated assumption
must invalidate or downgrade the certificate.

### Attack A4: composition is a union bound, not a theorem

**Assessment:** correct.

**Required repair:** describe it as a conservative compiler guarantee derived
from established results. A stronger theorem is optional; no novelty claim is
attached to the union bound itself.

### Attack A5: simulations cannot prove type-I control

**Assessment:** correct.

**Required repair:** mathematical proof establishes the guarantee; simulation
tests implementation consistency, power, and failure outside assumptions.

## Pass B — cyber audit/domain/reproducibility reviewer

### Attack B1: operational telemetry is not audit evidence by default

**Assessment:** critical.

**Required repair:** every stream needs scope, provenance, observation coverage,
metric validity, and an explicit link to a claim. Standard/control crosswalks do
not create this link automatically.

### Attack B2: a low simulated loss rate is not ISO/NIST compliance

**Assessment:** correct.

**Required repair:** the paper makes no certification or standard-conformance
claim. Standards motivate assessment and continuous monitoring only.

### Attack B3: a Docker range is too artificial for enterprise claims

**Assessment:** correct.

**Required repair:** claim only bounded simulator validity. Enterprise
generalization remains future work for the user's cloud lab.

### Attack B4: repeated evidence can manufacture confidence

**Assessment:** critical.

**Required repair:** unique evidence IDs, replay rejection, claim-version binding,
and a benchmark mutation that deliberately duplicates evidence.

### Attack B5: strategic auditees can shape the sampling process

**Assessment:** serious.

**Required repair:** include predictable adaptive collection and at least one
missing-not-at-random or off-audit strategy. Claims outside the sampling contract
must become `UNKNOWN/INVALID`, not `PASS`.

## Review decision

`CONDITIONAL_PASS_TO_PI_REVIEW`.

The candidate is worth implementing only if the PI approves the narrow claim
boundary. It is not yet Q1-ready. The dominant residual risk is novelty collapse
into an application of existing sequential inference.

