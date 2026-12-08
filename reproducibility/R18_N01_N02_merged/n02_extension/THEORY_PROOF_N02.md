# AL-Q1-N02 theory and proof audit

The source-faithful Huber baseline implements Wang--Ramdas (2023), Theorem 6,
Equation (42): `1 + lambda (X-m) - epsilon |lambda|`, with bounded data and
`|lambda| <= 1/(1+epsilon)`. The guarantee is only for iid total-variation
contamination. Missingness, strategic coverage, replay, delay, and a
compromised verifier are outside that theorem.

The serial diagnostic baseline composes the Huber certificate with a
provenance/replay/delay gate. It is not claimed as a new theorem. The proof
audit in `n02_extension/proof_audit/` passes factor non-negativity, finite-grid
expectation inequalities, zero-budget reduction to N01, and integrity latching;
human proof review remains required.

Host parity is explicit: clean 3.05% for Huber/serial/AOCCA, contamination-only
5.25% for all three, missingness-only 23.20% for Huber/serial versus 3.25% for
AOCCA, and combined 43.90% for Huber/serial versus 5.35% for AOCCA. Therefore
the merged claim is typed coverage accounting plus fail-closed observability,
not generic Huber superiority.

