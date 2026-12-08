"""Reproducible bounded simulation for AL-Q1-N01.

The benchmark asks a narrow question: at a data-dependent stopping time, how
often does a method issue PASS when the Bernoulli loss rate is exactly the
declared unsafe threshold?  This is a calibration experiment, not evidence of
enterprise performance.  All generators, seeds, horizons, and methods are
recorded in the emitted JSON and Markdown files.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import statistics
import sys
import time
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from assurance_lab import AnytimeCertificate, AnytimeStatus  # noqa: E402
from assurance_lab.statistics import wilson_interval  # noqa: E402


TAU_UNSAFE = 0.20
TAU_SAFE = 0.05
ALPHA = 0.05
Z_ONE_SIDED = 1.6448536269514722


def bernoulli_stream(rng: random.Random, p: float, horizon: int):
    for _ in range(horizon):
        yield 1.0 if rng.random() < p else 0.0


def _pointwise_pass(samples: list[float], tau: float) -> int | None:
    """Naive repeated one-sided normal gate, checked after every sample."""
    total = 0.0
    for n, x in enumerate(samples, start=1):
        total += x
        if n < 20:
            continue
        p_hat = total / n
        se = math.sqrt(max(p_hat * (1.0 - p_hat), 1e-15) / n)
        upper = p_hat + Z_ONE_SIDED * se
        if upper < tau:
            return n
    return None


def _fixed_horizon_pass(samples: list[float], tau: float) -> int | None:
    n = len(samples)
    if n == 0:
        return None
    p_hat = sum(samples) / n
    se = math.sqrt(max(p_hat * (1.0 - p_hat), 1e-15) / n)
    return n if p_hat + Z_ONE_SIDED * se < tau else None


def _sprt_pass(samples: list[float], p_safe: float, p_unsafe: float, alpha: float) -> int | None:
    """Likelihood-ratio baseline with a single anytime threshold."""
    log_threshold = math.log(1.0 / alpha)
    log_lr = 0.0
    for n, x in enumerate(samples, start=1):
        if x == 1.0:
            log_lr += math.log(p_safe / p_unsafe)
        else:
            log_lr += math.log((1.0 - p_safe) / (1.0 - p_unsafe))
        if log_lr >= log_threshold:
            return n
    return None


def _anytime_pass(samples: list[float], alpha: float) -> int | None:
    cert = AnytimeCertificate(
        claim_id="AL-Q1-N01-benchmark",
        claim_version="sim-v1",
        tau_unsafe=TAU_UNSAFE,
        tau_safe=TAU_SAFE,
        alpha_pass=alpha,
        alpha_fail=alpha,
        lambda_pass=0.5,
        lambda_fail=0.5,
    )
    for n, x in enumerate(samples, start=1):
        update = cert.update_loss(x, evidence_id=f"e-{n}")
        if update.status is AnytimeStatus.PASS:
            return n
    return None


METHODS: dict[str, Callable[[list[float]], int | None]] = {
    "anytime_eprocess": lambda xs: _anytime_pass(xs, ALPHA),
    "pointwise_repeated_normal": lambda xs: _pointwise_pass(xs, TAU_UNSAFE),
    "fixed_horizon_normal": lambda xs: _fixed_horizon_pass(xs, TAU_UNSAFE),
    "likelihood_ratio": lambda xs: _sprt_pass(xs, TAU_SAFE, TAU_UNSAFE, ALPHA),
}


def run_scenario(*, scenario: str, p_loss: float, replicates: int, horizon: int, seed: int) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for method_name, method in METHODS.items():
        stopped: list[int | None] = []
        started = time.perf_counter()
        for replicate in range(replicates):
            rng = random.Random(seed + replicate)
            samples = list(bernoulli_stream(rng, p_loss, horizon))
            stopped.append(method(samples))
        elapsed = time.perf_counter() - started
        passes = [value for value in stopped if value is not None]
        low, high = wilson_interval(len(passes), replicates)
        rows.append(
            {
                "scenario": scenario,
                "p_loss": p_loss,
                "method": method_name,
                "replicates": replicates,
                "horizon": horizon,
                "seed": seed,
                "false_passes": len(passes),
                "false_pass_rate": len(passes) / replicates,
                "wilson_95": [low, high],
                "median_stop_time": statistics.median(passes) if passes else None,
                "mean_stop_time": statistics.mean(passes) if passes else None,
                "min_stop_time": min(passes) if passes else None,
                "max_stop_time": max(passes) if passes else None,
                "elapsed_seconds": elapsed,
            }
        )
    return rows


def _markdown(rows: list[dict[str, object]], *, args: argparse.Namespace) -> str:
    lines = [
        "# AL-Q1-N01 benchmark report",
        "",
        "This report is generated from bounded Bernoulli streams. The unsafe calibration scenario uses `p_loss = tau_unsafe`; the safe scenario uses `p_loss = tau_safe / 2`. A PASS is counted if it occurs at any time up to the frozen horizon.",
        "",
        f"- tau_unsafe: `{TAU_UNSAFE}`",
        f"- tau_safe: `{TAU_SAFE}`",
        f"- alpha: `{ALPHA}`",
        f"- replicates per scenario/method: `{args.replicates}`",
        f"- horizon: `{args.horizon}`",
        f"- seed base: `{args.seed}`",
        "",
        "| Scenario | Method | False PASS | Wilson 95% | Median stop |",
        "|---|---|---:|---|---:|",
    ]
    for row in rows:
        ci = row["wilson_95"]
        ci_text = f"[{ci[0]:.4f}, {ci[1]:.4f}]"
        median = "—" if row["median_stop_time"] is None else f"{row['median_stop_time']:.0f}"
        lines.append(f"| {row['scenario']} | {row['method']} | {row['false_pass_rate']:.4f} | {ci_text} | {median} |")
    lines += [
        "",
        "## Interpretation boundary",
        "",
        "The benchmark checks calibration and optional-stopping exposure only. It does not establish power under all alternatives, enterprise effectiveness, ISO/NIST conformity, or robustness to an adversary that violates the declared loss model.",
        "",
        "## Reproduction",
        "",
        "```text",
        f"py benchmarks/anytime_false_assurance.py --replicates {args.replicates} --horizon {args.horizon} --seed {args.seed} --out-dir <output>",
        "```",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--replicates", type=int, default=500)
    parser.add_argument("--horizon", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20261030)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "artifacts" / "al_q1_n01_benchmark")
    args = parser.parse_args()
    if args.replicates <= 0 or args.horizon <= 0:
        raise SystemExit("replicates and horizon must be positive")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    rows.extend(run_scenario(scenario="unsafe_boundary", p_loss=TAU_UNSAFE, replicates=args.replicates, horizon=args.horizon, seed=args.seed))
    rows.extend(run_scenario(scenario="safe", p_loss=TAU_SAFE / 2.0, replicates=args.replicates, horizon=args.horizon, seed=args.seed + 10_000))
    payload = {
        "experiment_id": "AL-Q1-N01-E1",
        "generator": "iid Bernoulli loss stream",
        "parameters": {
            "tau_unsafe": TAU_UNSAFE,
            "tau_safe": TAU_SAFE,
            "alpha": ALPHA,
            "replicates": args.replicates,
            "horizon": args.horizon,
            "seed": args.seed,
        },
        "rows": rows,
        "status": "EXECUTED",
        "interpretation": "bounded calibration evidence only",
    }
    (args.out_dir / "results.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    (args.out_dir / "report.md").write_text(_markdown(rows, args=args), encoding="utf-8")
    (args.out_dir / "command.txt").write_text(
        f"py benchmarks/anytime_false_assurance.py --replicates {args.replicates} --horizon {args.horizon} --seed {args.seed} --out-dir {args.out_dir}\n",
        encoding="utf-8",
    )
    print(json.dumps({"out_dir": str(args.out_dir), "rows": len(rows), "status": "EXECUTED"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

