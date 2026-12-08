#!/usr/bin/env python3
"""Public Security Telemetry MNAR Evaluation for J37 (Risk-Limited Cyber Assurance).

Downloads genuine public security/system telemetry streams without authentication:
  1. Loghub chronological operational/security logs (7 hosts x 2,000 events = 14,000 events):
     OpenSSH_2k.log, Linux_2k.log, Apache_2k.log, BGL_2k.log, Windows_2k.log,
     HDFS_2k.log, Proxifier_2k.log (70 disjoint 200-slot windows + 7 full 2,000-slot streams).
  2. NSL-KDD KDDTest+.txt network intrusion flow stream (22,544 records -> 112 disjoint
     200-slot windows).

Evaluates all seven procedures from the J37 protocol (exact_envelope, shifted_aocca, n01,
n01_missing_as_one, huber, serial_huber, huber_missing_as_one) across clean, random missingness,
random contamination, combined contamination+missingness, and targeted MNAR high-loss omission
(mu=0.05 and mu=0.10), alongside frozen Campaign 3 synthetic host benchmarks.

Raw downloaded files are staged in a temporary directory for SHA-256 provenance hashing and
deleted automatically on exit (zero bulky raw data caches retained).
"""
from __future__ import annotations

import bisect
import csv
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
import platform
import random
import statistics
import tempfile
import time
import urllib.request

import numpy as np


TAU_U = 0.20
TAU_S = 0.05
ALPHA = 0.05
LAMBDA = 0.50
MAX_DELAY = 2.0
WINDOW_LEN = 200
SEED_BASE = 20261208

METHODS = (
    "n01",
    "n01_missing_as_one",
    "shifted_aocca",
    "huber",
    "serial_huber",
    "huber_missing_as_one",
    "exact_envelope",
)

SCENARIOS = (
    ("clean", 0.0, 0.0),
    ("missingness_0p05", 0.0, 0.05),
    ("contamination_0p05", 0.05, 0.0),
    ("contamination_missingness_0p05", 0.05, 0.05),
    ("missing_first_high_0p05", 0.0, 0.05),
    ("missing_first_high_0p10", 0.0, 0.10),
)

LOGHUB_SOURCES = (
    (
        "OpenSSH_2k",
        "https://raw.githubusercontent.com/logpai/loghub/master/OpenSSH/OpenSSH_2k.log",
        lambda l: any(
            k in l
            for k in (
                "Invalid user",
                "Failed password",
                "authentication failure",
                "POSSIBLE BREAK-IN",
                "Did not receive identification",
            )
        ),
    ),
    (
        "Linux_2k",
        "https://raw.githubusercontent.com/logpai/loghub/master/Linux/Linux_2k.log",
        lambda l: any(
            k in l.lower()
            for k in ("authentication failure", "failed", "error", "invalid", "refused", "warning")
        ),
    ),
    (
        "Apache_2k",
        "https://raw.githubusercontent.com/logpai/loghub/master/Apache/Apache_2k.log",
        lambda l: "[error]" in l,
    ),
    (
        "BGL_2k",
        "https://raw.githubusercontent.com/logpai/loghub/master/BGL/BGL_2k.log",
        lambda l: not l.startswith("- "),
    ),
    (
        "Windows_2k",
        "https://raw.githubusercontent.com/logpai/loghub/master/Windows/Windows_2k.log",
        lambda l: ("ERROR" in l or "WARNING" in l or "Failed" in l),
    ),
    (
        "HDFS_2k",
        "https://raw.githubusercontent.com/logpai/loghub/master/HDFS/HDFS_2k.log",
        lambda l: ("WARN" in l or "ERROR" in l or "Exception" in l),
    ),
    (
        "Proxifier_2k",
        "https://raw.githubusercontent.com/logpai/loghub/master/Proxifier/Proxifier_2k.log",
        lambda l: ("error" in l.lower() or "could not" in l.lower() or "close" in l.lower()),
    ),
)

NSL_KDD_URL = "https://raw.githubusercontent.com/defcom17/NSL_KDD/master/KDDTest%2B.txt"


@dataclass(frozen=True)
class TelemetryEvent:
    evidence_id: str
    loss: float | None
    event_time: datetime
    ingest_time: datetime
    coverage: bool = True
    provenance_valid: bool = True
    replay: bool = False


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def wilson(k: int, n: int, z: float = 1.959963984540054) -> list[float]:
    if n <= 0:
        return [0.0, 1.0]
    p = k / n
    den = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / den
    span = z * math.sqrt(p * (1.0 - p) / n + z * z / (4.0 * n * n)) / den
    return [round(max(0.0, center - span), 6), round(min(1.0, center + span), 6)]


def write_json(path: Path, obj: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        raise ValueError(f"Empty rows for {path}")
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def fetch_to_temp(url: str, dest: Path) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
    dest.write_bytes(raw)
    return raw


def build_channel_events(
    latent: list[float], scenario: str, epsilon: float, mu: float, rng: random.Random
) -> list[TelemetryEvent]:
    """Apply controlled omission and corruption channels matching J37 Section V."""
    n = len(latent)
    t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)

    omitted_idx: set[int] = set()
    corrupt_idx: set[int] = set()

    if scenario in ("missing_first_high_0p05", "missing_first_high_0p10"):
        k_miss = math.floor(mu * n + 1e-10)
        for idx, val in enumerate(latent):
            if len(omitted_idx) < k_miss and val > 0.5:
                omitted_idx.add(idx)
    else:
        if mu > 0.0:
            k_miss = math.floor(mu * n + 1e-10)
            # Prefer omitting adverse slots when available within budget (adversarial worst-case)
            adv = [i for i, v in enumerate(latent) if v > 0.5]
            rng.shuffle(adv)
            rest = [i for i, v in enumerate(latent) if v <= 0.5]
            rng.shuffle(rest)
            omitted_idx = set((adv + rest)[:k_miss])
        if epsilon > 0.0:
            k_corr = math.floor(epsilon * n + 1e-10)
            avail_adv = [i for i, v in enumerate(latent) if v > 0.5 and i not in omitted_idx]
            rng.shuffle(avail_adv)
            corrupt_idx = set(avail_adv[:k_corr])

    events: list[TelemetryEvent] = []
    for idx, y in enumerate(latent):
        et = t0 + timedelta(seconds=idx)
        it = et + timedelta(seconds=0.5)
        if idx in omitted_idx:
            events.append(
                TelemetryEvent(
                    evidence_id=f"e-{idx}",
                    loss=None,
                    event_time=et,
                    ingest_time=it,
                    coverage=False,
                )
            )
        elif idx in corrupt_idx:
            # Concealment attack matching Campaign 3: attacker hides adverse loss (1 -> 0)
            events.append(
                TelemetryEvent(
                    evidence_id=f"e-{idx}",
                    loss=0.0,
                    event_time=et,
                    ingest_time=it,
                    coverage=True,
                )
            )
        else:
            events.append(
                TelemetryEvent(
                    evidence_id=f"e-{idx}",
                    loss=float(y),
                    event_time=et,
                    ingest_time=it,
                    coverage=True,
                )
            )
    return events


def evaluate_method(
    events: list[TelemetryEvent], method: str, epsilon: float, mu: float, horizon: int
) -> dict:
    """Self-contained exact evaluator matching J37 Equations (6)-(16) and Huber Theorem 6."""
    b_pass = 1.0 / ALPHA
    b_fail = 1.0 / ALPHA
    log_b = -math.log(ALPHA)

    first_pass = first_fail = first_breach = None
    status = "UNKNOWN"
    t0 = time.perf_counter()

    if method == "exact_envelope":
        cmax = math.floor(epsilon * horizon + 1e-10)
        mmax = math.floor(mu * horizon + 1e-10)
        g1 = math.log(1.0 + LAMBDA * (TAU_U - 1.0))
        h0 = math.log(1.0 + LAMBDA * (0.0 - TAU_S))
        g_obs = 0.0
        h_obs = 0.0
        g_pen: list[float] = []
        h_pen: list[float] = []
        missing = 0
        received = 0
        seen_ids: set[str] = set()
        last_et: datetime | None = None
        breached = False

        for step, e in enumerate(events, 1):
            if breached:
                status = "INTEGRITY_BREACH"
            elif (
                e.evidence_id in seen_ids
                or e.replay
                or not e.provenance_valid
                or (last_et is not None and e.event_time < last_et)
                or (e.ingest_time - e.event_time).total_seconds() > MAX_DELAY
            ):
                breached = True
                status = "INTEGRITY_BREACH"
            else:
                seen_ids.add(e.evidence_id)
                last_et = e.event_time
                if not e.coverage or e.loss is None:
                    missing += 1
                    if missing > mmax:
                        breached = True
                        status = "INTEGRITY_BREACH"
                else:
                    x = float(e.loss)
                    received += 1
                    lg = math.log(1.0 + LAMBDA * (TAU_U - x))
                    lh = math.log(1.0 + LAMBDA * (x - TAU_S))
                    g_obs += lg
                    h_obs += lh
                    bisect.insort(g_pen, g1 - lg)
                    bisect.insort(h_pen, h0 - lh)
                if not breached:
                    k = min(cmax, received)
                    pass_log = missing * g1 + g_obs + sum(g_pen[:k])
                    fail_log = missing * h0 + h_obs + sum(h_pen[:k])
                    hit_p = pass_log >= log_b
                    hit_f = fail_log >= log_b
                    status = (
                        "CONFLICT"
                        if (hit_p and hit_f)
                        else ("PASS" if hit_p else ("FAIL" if hit_f else "UNKNOWN"))
                    )
            if status == "PASS" and first_pass is None:
                first_pass = step
            if status == "FAIL" and first_fail is None:
                first_fail = step
            if status == "INTEGRITY_BREACH" and first_breach is None:
                first_breach = step

    elif method == "shifted_aocca":
        budget = epsilon + mu
        eff_u = TAU_U - budget
        eff_s = min(TAU_S + budget, eff_u - 1e-6)
        mmax = math.floor(mu * horizon + 1e-10)
        w_p = 1.0
        w_f = 1.0
        missing = 0
        seen_ids = set()
        last_et = None
        breached = False

        for step, e in enumerate(events, 1):
            if breached:
                status = "INTEGRITY_BREACH"
            elif (
                e.evidence_id in seen_ids
                or e.replay
                or not e.provenance_valid
                or (last_et is not None and e.event_time < last_et)
                or (e.ingest_time - e.event_time).total_seconds() > MAX_DELAY
            ):
                breached = True
                status = "INTEGRITY_BREACH"
            else:
                seen_ids.add(e.evidence_id)
                last_et = e.event_time
                if not e.coverage or e.loss is None:
                    missing += 1
                    if missing > mmax:
                        breached = True
                        status = "INTEGRITY_BREACH"
                else:
                    x = float(e.loss)
                    w_p *= max(0.0, 1.0 + LAMBDA * (eff_u - x))
                    w_f *= max(0.0, 1.0 + LAMBDA * (x - eff_s))
                    hit_p = w_p >= b_pass
                    hit_f = w_f >= b_fail
                    status = (
                        "CONFLICT"
                        if (hit_p and hit_f)
                        else ("PASS" if hit_p else ("FAIL" if hit_f else "UNKNOWN"))
                    )
            if status == "PASS" and first_pass is None:
                first_pass = step
            if status == "FAIL" and first_fail is None:
                first_fail = step
            if status == "INTEGRITY_BREACH" and first_breach is None:
                first_breach = step

    elif method in ("n01", "n01_missing_as_one"):
        w_p = 1.0
        w_f = 1.0
        for step, e in enumerate(events, 1):
            if e.loss is not None or method == "n01_missing_as_one":
                x = 1.0 if e.loss is None else float(e.loss)
                w_p *= max(0.0, 1.0 + LAMBDA * (TAU_U - x))
                w_f *= max(0.0, 1.0 + LAMBDA * (x - TAU_S))
                hit_p = w_p >= b_pass
                hit_f = w_f >= b_fail
                status = (
                    "CONFLICT"
                    if (hit_p and hit_f)
                    else ("PASS" if hit_p else ("FAIL" if hit_f else "UNKNOWN"))
                )
            if status == "PASS" and first_pass is None:
                first_pass = step
            if status == "FAIL" and first_fail is None:
                first_fail = step

    elif method in ("huber", "serial_huber", "huber_missing_as_one"):
        w_p = 1.0
        w_f = 1.0
        breached = False
        for step, e in enumerate(events, 1):
            if method in ("serial_huber", "huber_missing_as_one") and (
                breached
                or e.replay
                or not e.provenance_valid
                or (e.ingest_time - e.event_time).total_seconds() > MAX_DELAY
            ):
                breached = True
                status = "INTEGRITY_BREACH"
            elif e.loss is not None or method == "huber_missing_as_one":
                x = 1.0 if e.loss is None else float(e.loss)
                # Wang & Ramdas (2023) Theorem 6 Eq. (42) with lambda_pass=-0.5, lambda_fail=+0.5
                w_p *= max(0.0, 1.0 + (-LAMBDA) * (x - TAU_U) - epsilon * LAMBDA)
                w_f *= max(0.0, 1.0 + LAMBDA * (x - TAU_S) - epsilon * LAMBDA)
                hit_p = w_p >= b_pass
                hit_f = w_f >= b_fail
                status = (
                    "CONFLICT"
                    if (hit_p and hit_f)
                    else ("PASS" if hit_p else ("FAIL" if hit_f else "UNKNOWN"))
                )
            if status == "PASS" and first_pass is None:
                first_pass = step
            if status == "FAIL" and first_fail is None:
                first_fail = step
            if status == "INTEGRITY_BREACH" and first_breach is None:
                first_breach = step
    else:
        raise ValueError(method)

    return {
        "method": method,
        "ever_pass": int(first_pass is not None),
        "first_pass_step": first_pass,
        "ever_fail": int(first_fail is not None),
        "first_fail_step": first_fail,
        "first_breach_step": first_breach,
        "final_status": status,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 4),
    }


def classify_window(latent: list[float]) -> tuple[str, bool]:
    """Classify window true regime and check whether prefix slots 1..32 already satisfy tau_unsafe."""
    mean_y = sum(latent) / len(latent)
    if mean_y >= TAU_U:
        regime = "unsafe"
    elif mean_y <= TAU_S:
        regime = "safe"
    else:
        regime = "indifference"
    # Check if initial 32-slot prefix has enough losses to prevent trivial pre-burst crossing
    prefix_32_mean = sum(latent[:32]) / 32.0
    prefix_consistent = (regime != "unsafe") or (prefix_32_mean > 0.0)
    return regime, prefix_consistent


def main() -> None:
    t_start = time.perf_counter()
    base_dir = Path(__file__).resolve().parent
    results_dir = base_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    # Load frozen Campaign 3 host baseline read-only for side-by-side reference
    frozen_path = (
        base_dir.parent / "reproducibility" / "frozen_data" / "n02_targeted_host_summary.json"
    )
    frozen_ref = {}
    if frozen_path.is_file():
        frozen_json = json.loads(frozen_path.read_text(encoding="utf-8"))
        for row in frozen_json.get("summary", []):
            if row["latent_p"] == 0.2 and row["method"] in ("exact_envelope", "shifted_aocca", "n01", "huber"):
                frozen_ref[f"{row['scenario']}__{row['method']}"] = {
                    "ever_pass_count": row["ever_pass_count"],
                    "n": row["n"],
                    "ever_pass_rate": row["ever_pass_rate"],
                    "wilson_95": row["wilson_95"],
                }

    source_provenance: list[dict] = []
    windows_loghub: list[dict] = []
    windows_nslkdd: list[dict] = []
    full_streams: list[dict] = []

    with tempfile.TemporaryDirectory() as tmpdir_str:
        tmpdir = Path(tmpdir_str)

        # 1. Fetch & parse Loghub chronological security/system logs
        for name, url, pred in LOGHUB_SOURCES:
            raw = fetch_to_temp(url, tmpdir / f"{name}.log")
            lines = raw.decode("utf-8", errors="replace").splitlines()
            y = [1.0 if pred(l) else 0.0 for l in lines]
            arr = np.array(y, dtype=float)
            ac1 = float(np.corrcoef(arr[:-1], arr[1:])[0, 1]) if arr.std() > 0 else 0.0
            source_provenance.append({
                "cohort": "loghub_public_logs",
                "stream": name,
                "url": url,
                "events": len(y),
                "adverse_rate": round(float(arr.mean()), 6),
                "lag1_autocorr": round(ac1, 6),
                "raw_sha256": sha256_bytes(raw),
            })
            full_streams.append({"stream": name, "latent": y, "ac1": ac1})
            for wi, start in enumerate(range(0, len(y) - WINDOW_LEN + 1, WINDOW_LEN)):
                seg = y[start : start + WINDOW_LEN]
                regime, pref_ok = classify_window(seg)
                windows_loghub.append({
                    "cohort": "loghub_public_logs",
                    "stream": name,
                    "window_id": f"{name}_w{wi}",
                    "window_index": wi,
                    "horizon": len(seg),
                    "true_mean": round(sum(seg) / len(seg), 6),
                    "regime": regime,
                    "prefix_consistent": pref_ok,
                    "latent": seg,
                })

        # 2. Fetch & parse NSL-KDD KDDTest+ public network flow intrusion stream
        raw_kdd = fetch_to_temp(NSL_KDD_URL, tmpdir / "KDDTest+.txt")
        kdd_lines = raw_kdd.decode("utf-8", errors="replace").splitlines()
        kdd_y = [0.0 if l.split(",")[-2].strip() == "normal" else 1.0 for l in kdd_lines if l.strip()]
        kdd_arr = np.array(kdd_y, dtype=float)
        kdd_ac1 = float(np.corrcoef(kdd_arr[:-1], kdd_arr[1:])[0, 1]) if kdd_arr.std() > 0 else 0.0
        source_provenance.append({
            "cohort": "nslkdd_network_flows",
            "stream": "NSL_KDD_TestPlus",
            "url": NSL_KDD_URL,
            "events": len(kdd_y),
            "adverse_rate": round(float(kdd_arr.mean()), 6),
            "lag1_autocorr": round(kdd_ac1, 6),
            "raw_sha256": sha256_bytes(raw_kdd),
        })
        for wi, start in enumerate(range(0, len(kdd_y) - WINDOW_LEN + 1, WINDOW_LEN)):
            seg = kdd_y[start : start + WINDOW_LEN]
            regime, pref_ok = classify_window(seg)
            windows_nslkdd.append({
                "cohort": "nslkdd_network_flows",
                "stream": "NSL_KDD_TestPlus",
                "window_id": f"KDDTest_w{wi}",
                "window_index": wi,
                "horizon": len(seg),
                "true_mean": round(sum(seg) / len(seg), 6),
                "regime": regime,
                "prefix_consistent": pref_ok,
                "latent": seg,
            })
    # Temporary raw downloads deleted automatically here.

    window_rows: list[dict] = []
    all_windows = windows_loghub + windows_nslkdd
    for w_idx, w in enumerate(all_windows):
        for s_idx, (sc_name, eps, mu) in enumerate(SCENARIOS):
            rng = random.Random(SEED_BASE + w_idx * 100 + s_idx)
            events = build_channel_events(w["latent"], sc_name, eps, mu, rng)
            for method in METHODS:
                res = evaluate_method(events, method, eps, mu, w["horizon"])
                window_rows.append({
                    "cohort": w["cohort"],
                    "stream": w["stream"],
                    "window_id": w["window_id"],
                    "horizon": w["horizon"],
                    "true_mean": w["true_mean"],
                    "regime": w["regime"],
                    "prefix_consistent": w["prefix_consistent"],
                    "scenario": sc_name,
                    "epsilon": eps,
                    "mu": mu,
                    **res,
                })

    # Full 2,000-slot chronological stream evaluation (Loghub)
    full_rows: list[dict] = []
    for s_i, fs in enumerate(full_streams):
        y = fs["latent"]
        true_mean = round(sum(y) / len(y), 6)
        regime = "unsafe" if true_mean >= TAU_U else ("safe" if true_mean <= TAU_S else "indifference")
        for sc_i, (sc_name, eps, mu) in enumerate(SCENARIOS):
            rng = random.Random(SEED_BASE + 90000 + s_i * 100 + sc_i)
            events = build_channel_events(y, sc_name, eps, mu, rng)
            for method in METHODS:
                res = evaluate_method(events, method, eps, mu, len(y))
                full_rows.append({
                    "stream": fs["stream"],
                    "horizon": len(y),
                    "true_mean": true_mean,
                    "lag1_autocorr": round(fs["ac1"], 6),
                    "regime": regime,
                    "scenario": sc_name,
                    "epsilon": eps,
                    "mu": mu,
                    **res,
                })

    # Non-pooled cohort summaries
    cohort_summaries: dict[str, dict] = {}
    for cohort_name in ("loghub_public_logs", "nslkdd_network_flows"):
        c_rows = [r for r in window_rows if r["cohort"] == cohort_name]
        u_rows = [r for r in c_rows if r["regime"] == "unsafe"]
        u_pref = [r for r in u_rows if r["prefix_consistent"]]
        s_rows = [r for r in c_rows if r["regime"] == "safe"]
        by_sc_method: dict[str, dict] = {}
        for sc_name, _, _ in SCENARIOS:
            for method in METHODS:
                sub_u = [r for r in u_rows if r["scenario"] == sc_name and r["method"] == method]
                sub_up = [r for r in u_pref if r["scenario"] == sc_name and r["method"] == method]
                sub_s = [r for r in s_rows if r["scenario"] == sc_name and r["method"] == method]
                u_fp = sum(r["ever_pass"] for r in sub_u)
                up_fp = sum(r["ever_pass"] for r in sub_up)
                s_pass = sum(r["ever_pass"] for r in sub_s)
                s_steps = [r["first_pass_step"] for r in sub_s if r["first_pass_step"] is not None]
                by_sc_method[f"{sc_name}__{method}"] = {
                    "unsafe_n": len(sub_u),
                    "unsafe_ever_pass": u_fp,
                    "unsafe_fp_rate": round(u_fp / len(sub_u), 6) if sub_u else None,
                    "unsafe_fp_wilson95": wilson(u_fp, len(sub_u)) if sub_u else None,
                    "prefix_unsafe_n": len(sub_up),
                    "prefix_unsafe_ever_pass": up_fp,
                    "prefix_unsafe_fp_rate": round(up_fp / len(sub_up), 6) if sub_up else None,
                    "safe_n": len(sub_s),
                    "safe_ever_pass": s_pass,
                    "safe_miss_rate": round(1.0 - s_pass / len(sub_s), 6) if sub_s else None,
                    "safe_median_pass_step": statistics.median(s_steps) if s_steps else None,
                }
        cohort_summaries[cohort_name] = {
            "total_windows": len({r["window_id"] for r in c_rows}),
            "unsafe_windows": len({r["window_id"] for r in u_rows}),
            "prefix_consistent_unsafe_windows": len({r["window_id"] for r in u_pref}),
            "safe_windows": len({r["window_id"] for r in s_rows}),
            "indifference_windows": len({r["window_id"] for r in c_rows if r["regime"] == "indifference"}),
            "by_scenario_method": by_sc_method,
        }

    summary = {
        "contract_params": {
            "tau_unsafe": TAU_U,
            "tau_safe": TAU_S,
            "alpha": ALPHA,
            "lambda": LAMBDA,
            "max_delay_seconds": MAX_DELAY,
            "window_len": WINDOW_LEN,
        },
        "source_provenance": source_provenance,
        "cohorts_nonpooled": cohort_summaries,
        "full_stream_2k_summary": {
            "total_rows": len(full_rows),
            "unsafe_streams": sorted({r["stream"] for r in full_rows if r["regime"] == "unsafe"}),
            "safe_streams": sorted({r["stream"] for r in full_rows if r["regime"] == "safe"}),
            "unsafe_mnar_0p10_ever_pass_by_method": {
                m: sum(
                    r["ever_pass"]
                    for r in full_rows
                    if r["regime"] == "unsafe" and r["scenario"] == "missing_first_high_0p10" and r["method"] == m
                )
                for m in METHODS
            },
            "safe_mnar_0p10_ever_pass_by_method": {
                m: sum(
                    r["ever_pass"]
                    for r in full_rows
                    if r["regime"] == "safe" and r["scenario"] == "missing_first_high_0p10" and r["method"] == m
                )
                for m in METHODS
            },
        },
        "frozen_campaign3_host_reference": frozen_ref,
        "cached_raw_data_cleaned": True,
    }

    write_csv(results_dir / "public_telemetry_window_metrics.csv", window_rows)
    write_csv(results_dir / "public_telemetry_full_stream_metrics.csv", full_rows)
    write_json(results_dir / "public_telemetry_summary.json", summary)

    files = sorted(p for p in results_dir.iterdir() if p.is_file() and p.name != "manifest_sha256.json")
    manifest = {
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "numpy_version": np.__version__,
        "total_runtime_seconds": round(time.perf_counter() - t_start, 3),
        "files": {f.name: sha256_bytes(f.read_bytes()) for f in files},
    }
    write_json(results_dir / "manifest_sha256.json", manifest)
    print(f"Done in {manifest['total_runtime_seconds']}s. Outputs in {results_dir}")


if __name__ == "__main__":
    main()
