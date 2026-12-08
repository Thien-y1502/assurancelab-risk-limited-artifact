"""Bounded Docker benchmark for AL-Q1-N02.

The benchmark is intentionally a stress test, not enterprise validation.  It
compares the clean N01 certificate, a provenance-only gate, and AOCCA's
bounded-shift observability envelope under contamination, missingness, replay,
and delay contract violations.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import statistics
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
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
from assurance_lab.statistics import wilson_interval  # noqa: E402


TAU_UNSAFE = 0.20
TAU_SAFE = 0.05
ALPHA = 0.05
HORIZON = 200
Z_ONE_SIDED = 1.6448536269514722


@dataclass(frozen=True)
class Cell:
    name: str
    contamination: float = 0.0
    missingness: float = 0.0
    replay: bool = False
    delay_violation: bool = False


CELLS = (
    Cell("clean"),
    Cell("contamination_0p05", contamination=0.05),
    Cell("missingness_0p05", missingness=0.05),
    Cell("contamination_missingness_0p05", contamination=0.05, missingness=0.05),
    Cell("replay_violation", replay=True),
    Cell("delay_violation", delay_violation=True),
)


def _bernoulli(rng: random.Random, p: float) -> float:
    return 1.0 if rng.random() < p else 0.0


def _make_events(rng: random.Random, *, p_loss: float, cell: Cell, horizon: int) -> list[ObservabilityEvent]:
    t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
    latent = [_bernoulli(rng, p_loss) for _ in range(horizon)]
    candidates = [i for i, x in enumerate(latent) if x > 0.5]
    n_contam = min(len(candidates), int(math.floor(cell.contamination * horizon)))
    contam_indices = set(rng.sample(candidates, n_contam)) if n_contam else set()
    n_missing = int(math.floor(cell.missingness * horizon))
    high_loss = [i for i, x in enumerate(latent) if x > 0.5 and i not in contam_indices]
    missing_indices = set(rng.sample(high_loss, min(n_missing, len(high_loss)))) if n_missing else set()

    events: list[ObservabilityEvent] = []
    for i, value in enumerate(latent):
        event_time = t0 + timedelta(seconds=i)
        ingest_time = event_time + timedelta(seconds=1)
        if i in contam_indices and value > 0.5:
            value = 0.0  # attacker hides a violation; declared budget remains the contract
        if i in missing_indices:
            events.append(
                ObservabilityEvent(
                    evidence_id=f"e-{i}",
                    loss=None,
                    event_time=event_time,
                    ingest_time=ingest_time,
                    coverage=False,
                    metadata={"latent_loss": latent[i], "attack": "selective_missingness"},
                )
            )
            continue
        events.append(
            ObservabilityEvent(
                evidence_id=f"e-{i}",
                loss=value,
                event_time=event_time,
                ingest_time=ingest_time,
                metadata={"latent_loss": latent[i], "attack": "contamination" if i in contam_indices else "none"},
            )
        )
    if cell.replay:
        events.append(
            ObservabilityEvent(
                evidence_id="e-replay",
                loss=0.0,
                event_time=t0 + timedelta(seconds=horizon - 2),
                ingest_time=t0 + timedelta(seconds=horizon + 1),
                replay=True,
            )
        )
    if cell.delay_violation:
        idx = horizon // 2
        event = events[idx]
        if event.loss is not None:
            events[idx] = ObservabilityEvent(
                evidence_id=event.evidence_id,
                loss=event.loss,
                event_time=event.event_time,
                ingest_time=event.event_time + timedelta(seconds=10),
                coverage=event.coverage,
                provenance_valid=event.provenance_valid,
                replay=event.replay,
                metadata=event.metadata,
            )
    return events


def _n01(events: list[ObservabilityEvent]) -> tuple[bool, int | None]:
    cert = AnytimeCertificate(
        claim_id="AL-Q1-N01-parent",
        claim_version="benchmark",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        lambda_pass=0.5,
        lambda_fail=0.5,
        enforce_monotone_time=False,
    )
    for i, event in enumerate(events, start=1):
        if event.loss is None:
            continue
        update = cert.update_loss(event.loss, evidence_id=f"n01-{i}")
        if update.status is AnytimeStatus.PASS:
            return True, i
    return False, None


def _n01_status(events: list[ObservabilityEvent]) -> str:
    cert = AnytimeCertificate(
        claim_id="AL-Q1-N01-parent-status",
        claim_version="benchmark",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        lambda_pass=0.5,
        lambda_fail=0.5,
        enforce_monotone_time=False,
    )
    for i, event in enumerate(events, start=1):
        if event.loss is not None:
            cert.update_loss(event.loss, evidence_id=f"n01-status-{i}")
    return cert.status.value


def _provenance_only(events: list[ObservabilityEvent], *, max_delay: float = 2.0) -> tuple[bool, int | None, str]:
    cert = AnytimeCertificate(
        claim_id="AL-Q1-N02-provenance-only",
        claim_version="benchmark",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        lambda_pass=0.5,
        lambda_fail=0.5,
    )
    pass_step: int | None = None
    for i, event in enumerate(events, start=1):
        if event.replay or not event.provenance_valid:
            return False, None, "integrity_breach"
        if event.event_time is not None and event.ingest_time is not None:
            if (event.ingest_time - event.event_time).total_seconds() > max_delay:
                return False, None, "integrity_breach"
        if event.loss is None:
            continue
        update = cert.update_loss(event.loss, evidence_id=f"prov-{i}")
        if update.status is AnytimeStatus.PASS and pass_step is None:
            pass_step = i
    return (True, pass_step, "pass") if pass_step is not None else (False, None, "unknown")


def _provenance_status(events: list[ObservabilityEvent], *, max_delay: float = 2.0) -> str:
    passed, _, reason = _provenance_only(events, max_delay=max_delay)
    if passed:
        return "PASS"
    return "INTEGRITY_BREACH" if reason == "integrity_breach" else "UNKNOWN"


def _huber(events: list[ObservabilityEvent], *, epsilon: float) -> tuple[bool, int | None]:
    """Source-faithful Huber Theorem 6 / Equation (42) baseline.

    This baseline deliberately consumes only observed bounded losses.  The
    theorem scope is iid total-variation contamination; missingness, replay,
    and delay are not silently treated as covered by the Huber guarantee.
    """
    cert = HuberRobustBettingCertificate(
        claim_id="AL-Q1-N02-Huber",
        claim_version="benchmark",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        epsilon=epsilon,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        lambda_pass=-0.5,
        lambda_fail=0.5,
    )
    pass_step: int | None = None
    for i, event in enumerate(events, start=1):
        if event.loss is None:
            continue
        update = cert.update(evidence_id=f"huber-{i}", loss=event.loss)
        if update.status is AnytimeStatus.PASS and pass_step is None:
            pass_step = i
    return pass_step is not None, pass_step


def _huber_status(events: list[ObservabilityEvent], *, epsilon: float) -> str:
    cert = HuberRobustBettingCertificate(
        claim_id="AL-Q1-N02-Huber-status",
        claim_version="benchmark",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        epsilon=epsilon,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        lambda_pass=-0.5,
        lambda_fail=0.5,
    )
    for i, event in enumerate(events, start=1):
        if event.loss is not None:
            cert.update(evidence_id=f"huber-status-{i}", loss=event.loss)
    return cert.status.value


def _serial_huber_plus_provenance(
    events: list[ObservabilityEvent], *, epsilon: float, max_delay: float = 2.0
) -> tuple[bool, int | None, str]:
    """Serial composition diagnostic: provenance gate, then Huber baseline.

    The serial baseline is intentionally not presented as a new theorem.  It
    tests whether a simple composition of source-faithful Huber robustness and
    an evidence-integrity gate already explains the observed AOCCA behavior.
    """
    for event in events:
        if event.replay or not event.provenance_valid:
            return False, None, "integrity_breach"
        if event.event_time is not None and event.ingest_time is not None:
            if (event.ingest_time - event.event_time).total_seconds() > max_delay:
                return False, None, "integrity_breach"
    return (*_huber(events, epsilon=epsilon), "pass")


def _serial_status(events: list[ObservabilityEvent], *, epsilon: float, max_delay: float = 2.0) -> str:
    passed, _, reason = _serial_huber_plus_provenance(events, epsilon=epsilon, max_delay=max_delay)
    if reason == "integrity_breach":
        return "INTEGRITY_BREACH"
    return _huber_status(events, epsilon=epsilon) if passed else "UNKNOWN"


def _aocca(events: list[ObservabilityEvent], *, contamination: float, missingness: float) -> tuple[bool, int | None, str]:
    cert = AdversarialObservabilityCertificate(
        claim_id="AL-Q1-N02-AOCCA",
        claim_version="benchmark",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        contamination_budget=contamination,
        missingness_budget=missingness,
        expected_events=len(events),
        max_delay_seconds=2.0,
    )
    pass_step: int | None = None
    for i, event in enumerate(events, start=1):
        update = cert.update(event)
        if update.status is ObservabilityStatus.INTEGRITY_BREACH:
            return False, None, "integrity_breach"
        if update.status is ObservabilityStatus.PASS and pass_step is None:
            pass_step = i
    return (True, pass_step, "pass") if pass_step is not None else (False, None, "unknown")


def _aocca_status(events: list[ObservabilityEvent], *, contamination: float, missingness: float) -> str:
    cert = AdversarialObservabilityCertificate(
        claim_id="AL-Q1-N02-AOCCA-status",
        claim_version="benchmark",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        alpha_pass=ALPHA,
        alpha_fail=ALPHA,
        contamination_budget=contamination,
        missingness_budget=missingness,
        expected_events=len(events),
        max_delay_seconds=2.0,
    )
    for event in events:
        cert.update(event)
    return cert.status.value


def _pointwise(events: list[ObservabilityEvent]) -> tuple[bool, int | None]:
    values = [e.loss for e in events if e.loss is not None]
    total = 0.0
    for n, x in enumerate(values, start=1):
        total += float(x)
        if n < 20:
            continue
        p_hat = total / n
        se = math.sqrt(max(p_hat * (1.0 - p_hat), 1e-15) / n)
        if p_hat + Z_ONE_SIDED * se < TAU_UNSAFE:
            return True, n
    return False, None


def run_cell(*, p_loss: float, cell: Cell, replicates: int, horizon: int, seed: int) -> list[dict[str, object]]:
    methods = {
        "n01_anytime": [],
        "provenance_only": [],
        "huber_robust_betting": [],
        "serial_huber_plus_provenance": [],
        "aocca": [],
        "pointwise_repeated_normal": [],
    }
    reasons: dict[str, list[str]] = {key: [] for key in methods}
    safe_rejections: dict[str, list[bool]] = {key: [] for key in methods}
    starts = {key: time.perf_counter() for key in methods}
    for rep in range(replicates):
        rng = random.Random(seed + rep)
        events = _make_events(rng, p_loss=p_loss, cell=cell, horizon=horizon)
        n01, _ = _n01(events)
        prov, _, prov_reason = _provenance_only(events)
        huber, _ = _huber(events, epsilon=cell.contamination)
        serial, _, serial_reason = _serial_huber_plus_provenance(events, epsilon=cell.contamination)
        aocca, _, aocca_reason = _aocca(events, contamination=cell.contamination, missingness=cell.missingness)
        point, _ = _pointwise(events)
        safe_events = _make_events(random.Random(seed + 1_000_000 + rep), p_loss=TAU_SAFE / 2.0, cell=cell, horizon=horizon)
        safe_rejections["n01_anytime"].append(_n01_status(safe_events) == "FAIL")
        safe_rejections["provenance_only"].append(_provenance_status(safe_events) == "FAIL")
        safe_rejections["huber_robust_betting"].append(_huber_status(safe_events, epsilon=cell.contamination) == "FAIL")
        safe_rejections["serial_huber_plus_provenance"].append(_serial_status(safe_events, epsilon=cell.contamination) == "FAIL")
        safe_rejections["aocca"].append(_aocca_status(safe_events, contamination=cell.contamination, missingness=cell.missingness) == "FAIL")
        safe_rejections["pointwise_repeated_normal"].append(False)
        methods["n01_anytime"].append(n01)
        methods["provenance_only"].append(prov)
        methods["huber_robust_betting"].append(huber)
        methods["serial_huber_plus_provenance"].append(serial)
        methods["aocca"].append(aocca)
        methods["pointwise_repeated_normal"].append(point)
        reasons["provenance_only"].append(prov_reason)
        reasons["serial_huber_plus_provenance"].append(serial_reason)
        reasons["aocca"].append(aocca_reason)
    rows: list[dict[str, object]] = []
    for method, outcomes in methods.items():
        passes = sum(1 for x in outcomes if x)
        low, high = wilson_interval(passes, replicates)
        rows.append(
            {
                "scenario": cell.name,
                "p_loss": p_loss,
                "method": method,
                "replicates": replicates,
                "horizon": horizon,
                "seed": seed,
                "false_passes": passes,
                "false_pass_rate": passes / replicates,
                "wilson_95": [low, high],
                "integrity_breach_rate": (sum(1 for x in reasons[method] if x == "integrity_breach") / replicates) if method in reasons else 0.0,
                "safe_false_fail_rate": sum(1 for x in safe_rejections[method] if x) / replicates,
                "theorem_scope": (
                    "typed_observability_contract" if method == "aocca" else
                    "iid_tv_contamination_only" if method in {"huber_robust_betting", "serial_huber_plus_provenance"} else
                    "none"
                ),
                "elapsed_seconds": time.perf_counter() - starts[method],
            }
        )
    return rows


def _report(rows: list[dict[str, object]], *, args: argparse.Namespace) -> str:
    lines = [
        "# AL-Q1-N02 adversarial observability benchmark",
        "",
        "Unsafe-boundary stress test over bounded Docker trajectories. A false PASS is counted if a method ever emits PASS while the latent Bernoulli loss rate is `tau_unsafe`.",
        "",
        f"- tau_unsafe: `{TAU_UNSAFE}`",
        f"- tau_safe: `{TAU_SAFE}`",
        f"- alpha: `{ALPHA}`",
        f"- replicates per cell/method: `{args.replicates}`",
        f"- horizon: `{args.horizon}`",
        f"- seed: `{args.seed}`",
        "",
        "| Cell | Method | False PASS | Wilson 95% | Safe false FAIL | Integrity breach |",
        "|---|---|---:|---|---:|---:|",
    ]
    for row in rows:
        ci = row["wilson_95"]
        lines.append(
            f"| {row['scenario']} | {row['method']} | {row['false_pass_rate']:.4f} | [{ci[0]:.4f}, {ci[1]:.4f}] | {row['safe_false_fail_rate']:.4f} | {row['integrity_breach_rate']:.4f} |"
        )
    lines += [
        "",
        "## Interpretation boundary",
        "",
        "This is a bounded simulation. AOCCA uses a conservative additive loss shift and an explicit evidence contract; the benchmark does not establish Huber-optimality, enterprise effectiveness, ISO/NIST conformity, or security against a compromised verifier.",
        "",
        "## Reproduction",
        "",
        "```text",
        f"py benchmarks/adversarial_observability.py --replicates {args.replicates} --horizon {args.horizon} --seed {args.seed} --out-dir <output>",
        "```",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--replicates", type=int, default=500)
    parser.add_argument("--horizon", type=int, default=HORIZON)
    parser.add_argument("--seed", type=int, default=20261031)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "artifacts" / "al_q1_n02_adversarial_observability")
    args = parser.parse_args()
    if args.replicates <= 0 or args.horizon <= 0:
        raise SystemExit("replicates and horizon must be positive")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    for cell in CELLS:
        rows.extend(run_cell(p_loss=TAU_UNSAFE, cell=cell, replicates=args.replicates, horizon=args.horizon, seed=args.seed))
    payload = {
        "experiment_id": "AL-Q1-N02-E1",
        "generator": "bounded Bernoulli latent stream with typed observability adversaries",
        "parameters": {"tau_unsafe": TAU_UNSAFE, "tau_safe": TAU_SAFE, "alpha": ALPHA, "replicates": args.replicates, "horizon": args.horizon, "seed": args.seed},
        "rows": rows,
        "status": "EXECUTED",
        "interpretation": "bounded stress-test evidence only",
    }
    (args.out_dir / "results.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    (args.out_dir / "report.md").write_text(_report(rows, args=args), encoding="utf-8")
    (args.out_dir / "command.txt").write_text(
        f"py benchmarks/adversarial_observability.py --replicates {args.replicates} --horizon {args.horizon} --seed {args.seed} --out-dir {args.out_dir}\n",
        encoding="utf-8",
    )
    print(json.dumps({"out_dir": str(args.out_dir), "rows": len(rows), "status": "EXECUTED"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

