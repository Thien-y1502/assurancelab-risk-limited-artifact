"""Deterministic proof/code audit for AL-Q1-N02.

The audit checks executable consequences of the stated mathematical objects;
it does not replace a human proof review.  The Huber checks are restricted to
the bounded iid total-variation contamination model of Wang--Ramdas (2023,
Theorem 6, Equation (42)).  AOCCA checks are contract/reduction checks.
"""

from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timedelta, timezone
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from assurance_lab import (  # noqa: E402
    AdversarialObservabilityCertificate,
    AnytimeCertificate,
    AnytimeStatus,
    HuberRobustBettingCertificate,
    ObservabilityEvent,
    ObservabilityStatus,
)


TAU_UNSAFE = 0.20
TAU_SAFE = 0.05
ALPHA = 0.05
TOL = 1e-12


def _huber_factor(lam: float, x: float, m: float, epsilon: float) -> float:
    return 1.0 + lam * (x - m) - epsilon * abs(lam)


def _check_factor_nonnegative() -> dict[str, object]:
    worst = float("inf")
    arg = None
    for eps, lam, x, m in product(
        (0.0, 0.01, 0.05, 0.10, 0.20),
        (-1.0, -0.5, 0.5, 1.0),
        (0.0, 0.25, 0.5, 0.75, 1.0),
        (0.05, 0.20),
    ):
        if abs(lam) > 1.0 / (1.0 + eps):
            continue
        value = _huber_factor(lam, x, m, eps)
        if value < worst:
            worst, arg = value, (eps, lam, x, m)
    return {
        "name": "huber_factor_nonnegativity",
        "status": "PASS" if worst >= -TOL else "FAIL",
        "worst_factor": worst,
        "argmin": arg,
        "scope": "bounded_x_in_[0,1], lambda_bound",
    }


def _check_expectation_supermartingale() -> dict[str, object]:
    # Bernoulli P/Q are an exact finite check of the expectation inequality.
    # For the unsafe null use lambda < 0 and p >= m; for the safe null use
    # lambda > 0 and p <= m.  Every q with |q-p| <= epsilon is enumerated.
    max_unsafe = -float("inf")
    max_safe = -float("inf")
    arg_unsafe = arg_safe = None
    grid = [i / 100.0 for i in range(101)]
    for eps in (0.0, 0.01, 0.05, 0.10, 0.20):
        for p in grid:
            q_values = [q for q in grid if abs(q - p) <= eps + TOL]
            for q in q_values:
                if p >= TAU_UNSAFE:
                    lam = -0.5
                    expectation = (1.0 - q) * _huber_factor(lam, 0.0, TAU_UNSAFE, eps) + q * _huber_factor(lam, 1.0, TAU_UNSAFE, eps)
                    if expectation > max_unsafe:
                        max_unsafe, arg_unsafe = expectation, (eps, p, q)
                if p <= TAU_SAFE:
                    lam = 0.5
                    expectation = (1.0 - q) * _huber_factor(lam, 0.0, TAU_SAFE, eps) + q * _huber_factor(lam, 1.0, TAU_SAFE, eps)
                    if expectation > max_safe:
                        max_safe, arg_safe = expectation, (eps, p, q)
    return {
        "name": "huber_expectation_supermartingale_grid",
        "status": "PASS" if max_unsafe <= 1.0 + 1e-10 and max_safe <= 1.0 + 1e-10 else "FAIL",
        "max_unsafe_expectation": max_unsafe,
        "max_safe_expectation": max_safe,
        "argmax_unsafe": arg_unsafe,
        "argmax_safe": arg_safe,
        "scope": "Bernoulli finite grid proxy for bounded iid TV contamination",
    }


def _make_clean_events(n: int = 64) -> list[ObservabilityEvent]:
    t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
    return [
        ObservabilityEvent(
            evidence_id=f"e-{i}",
            loss=1.0 if i % 7 == 0 else 0.0,
            event_time=t0 + timedelta(seconds=i),
            ingest_time=t0 + timedelta(seconds=i + 1),
        )
        for i in range(n)
    ]


def _n01_status(events: list[ObservabilityEvent]) -> tuple[str, float, float]:
    cert = AnytimeCertificate(
        claim_id="proof-n01",
        claim_version="audit",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        lambda_pass=0.5,
        lambda_fail=0.5,
    )
    for event in events:
        cert.update_loss(event.loss, evidence_id=event.evidence_id, event_time=event.event_time, ingest_time=event.ingest_time)
    return cert.status.value, cert.pass_wealth, cert.fail_wealth


def _check_zero_budget_reduction() -> dict[str, object]:
    events = _make_clean_events()
    n01_status, n01_pass, n01_fail = _n01_status(events)
    cert = AdversarialObservabilityCertificate(
        claim_id="proof-aocca",
        claim_version="audit",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        contamination_budget=0.0,
        missingness_budget=0.0,
        expected_events=len(events),
        max_delay_seconds=2.0,
    )
    for event in events:
        cert.update(event)
    exact = (
        cert.status.value == n01_status
        and abs(cert.inner.pass_wealth - n01_pass) <= TOL
        and abs(cert.inner.fail_wealth - n01_fail) <= TOL
    )
    return {
        "name": "aocca_zero_budget_reduces_to_n01",
        "status": "PASS" if exact else "FAIL",
        "n01_status": n01_status,
        "aocca_status": cert.status.value,
        "pass_wealth_delta": cert.inner.pass_wealth - n01_pass,
        "fail_wealth_delta": cert.inner.fail_wealth - n01_fail,
    }


def _check_integrity_latch() -> dict[str, object]:
    events = _make_clean_events(16)
    events.insert(
        8,
        ObservabilityEvent(
            evidence_id="e-replay",
            loss=0.0,
            event_time=events[7].event_time,
            ingest_time=events[7].ingest_time,
            replay=True,
        ),
    )
    cert = AdversarialObservabilityCertificate(
        claim_id="proof-integrity",
        claim_version="audit",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        contamination_budget=0.0,
        missingness_budget=0.0,
        expected_events=len(events),
        max_delay_seconds=2.0,
    )
    for event in events:
        cert.update(event)
    status = cert.status
    return {
        "name": "integrity_latch_blocks_final_pass",
        "status": "PASS" if status is ObservabilityStatus.INTEGRITY_BREACH else "FAIL",
        "final_status": status.value,
        "pass_allowed": status is ObservabilityStatus.PASS,
    }


def main() -> int:
    checks = [
        _check_factor_nonnegative(),
        _check_expectation_supermartingale(),
        _check_zero_budget_reduction(),
        _check_integrity_latch(),
    ]
    status = "PASS" if all(item["status"] == "PASS" for item in checks) else "FAIL"
    payload = {
        "audit_id": "AL-Q1-N02-PROOF-AUDIT",
        "status": status,
        "checks": checks,
        "theorem_scope": "Huber Theorem 6 Equation (42): bounded iid observations under total-variation epsilon contamination; AOCCA reduction/integrity checks are separate contract properties.",
        "human_review_required": True,
    }
    out_dir = ROOT / "artifacts" / "al_q1_n02_proof_audit"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "proof_audit.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    lines = ["# AL-Q1-N02 proof/code audit", "", f"Status: **{status}**", "", "| Check | Status | Details |", "|---|---|---|"]
    for item in checks:
        details = ", ".join(f"{key}={value}" for key, value in item.items() if key not in {"name", "status"})
        lines.append(f"| {item['name']} | {item['status']} | {details} |")
    lines += ["", "This deterministic audit supports implementation consistency; it is not a substitute for a formal human proof review.", "", payload["theorem_scope"], ""]
    (out_dir / "proof_audit.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"out_dir": str(out_dir), "status": status, "checks": len(checks)}, indent=2))
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

