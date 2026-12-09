from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import random
import sys
import tempfile
from typing import Dict, List

import numpy as np
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXP_DIR = ROOT / "experiments"
RES_DIR = EXP_DIR / "results"
sys.path.insert(0, str(EXP_DIR))

import run_public_telemetry_mnar as pm  # noqa: E402


def mcnemar_exact(a: np.ndarray, b: np.ndarray) -> Dict:
    """Exact two-sided McNemar test on paired binary outcomes a (exact_envelope) vs b (baseline)."""
    a = a.astype(int)
    b = b.astype(int)
    n01 = int(np.sum((a == 0) & (b == 1)))  # exact=0 (good on unsafe), baseline=1 (false PASS)
    n10 = int(np.sum((a == 1) & (b == 0)))  # exact=1, baseline=0
    disc = n01 + n10
    p_exact = float(stats.binomtest(n01, disc, 0.5).pvalue) if disc > 0 else 1.0
    diff = a.astype(float) - b.astype(float)
    rng = np.random.default_rng(20261209)
    idx = rng.integers(0, len(diff), size=(10000, len(diff)))
    boot = diff[idx].mean(axis=1)
    return {
        "n": len(a),
        "exact_rate": float(np.mean(a)),
        "baseline_rate": float(np.mean(b)),
        "diff_exact_minus_base": float(np.mean(diff)),
        "ci95_lo": float(np.percentile(boot, 2.5)),
        "ci95_hi": float(np.percentile(boot, 97.5)),
        "n_exact0_base1": n01,
        "n_exact1_base0": n10,
        "mcnemar_p_exact": p_exact,
    }


def load_real_windows(tmp: pathlib.Path) -> List[Dict]:
    windows: List[Dict] = []
    # Loghub 7 sources (2000 events each -> 10 windows of 200)
    for name, url, parser in pm.LOGHUB_SOURCES:
        raw = pm.fetch_to_temp(url, tmp / f"{name}.log").decode("utf-8", errors="replace").splitlines()
        vals = [float(parser(line)) for line in raw[:2000]]
        for w in range(len(vals) // pm.WINDOW_LEN):
            chunk = vals[w * pm.WINDOW_LEN : (w + 1) * pm.WINDOW_LEN]
            mu = float(np.mean(chunk))
            if mu >= pm.TAU_U:
                reg = "unsafe"
            elif mu <= pm.TAU_S:
                reg = "safe"
            else:
                reg = "indifference"
            windows.append({"cohort": "loghub_public_logs", "stream": name, "window_id": f"{name}_w{w}", "regime": reg, "latent": chunk})

    # NSL-KDD KDDTest+
    raw_kdd = pm.fetch_to_temp(pm.NSL_KDD_URL, tmp / "KDDTest+.txt").decode("utf-8", errors="replace").splitlines()
    kdd_vals = [0.0 if line.split(",")[41].strip().lower() == "normal" else 1.0 for line in raw_kdd if line.strip()]
    for w in range(len(kdd_vals) // pm.WINDOW_LEN):
        chunk = kdd_vals[w * pm.WINDOW_LEN : (w + 1) * pm.WINDOW_LEN]
        mu = float(np.mean(chunk))
        if mu >= pm.TAU_U:
            reg = "unsafe"
        elif mu <= pm.TAU_S:
            reg = "safe"
        else:
            reg = "indifference"
        windows.append({"cohort": "nslkdd_network_flows", "stream": "NSL_KDD_Test+", "window_id": f"NSL_KDD_w{w}", "regime": reg, "latent": chunk})
    return windows


def main() -> None:
    wm_csv = RES_DIR / "public_telemetry_window_metrics.csv"
    rows = list(csv.DictReader(wm_csv.open("r", encoding="utf-8")))

    # Index by (cohort, regime, scenario, window_id, method)
    idx_map: Dict[tuple, int] = {}
    idx_fail: Dict[tuple, int] = {}
    for r in rows:
        key = (r["cohort"], r["regime"], r["scenario"], r["window_id"], r["method"])
        idx_map[key] = int(r["ever_pass"])
        idx_fail[key] = int(r["ever_fail"])

    paired_rows: List[Dict] = []
    scenarios = ["clean", "missingness_0p05", "contamination_0p05", "contamination_missingness_0p05", "missing_first_high_0p05", "missing_first_high_0p10"]
    baselines = ["shifted_aocca", "n01", "huber", "serial_huber", "n01_missing_as_one"]

    for cohort, regime, excl_bgl_linux in [
        ("loghub_public_logs", "unsafe", False),
        ("loghub_public_logs", "unsafe", True),
        ("nslkdd_network_flows", "unsafe", False),
        ("loghub_public_logs", "safe", False),
    ]:
        wids = sorted({r["window_id"] for r in rows if r["cohort"] == cohort and r["regime"] == regime})
        if excl_bgl_linux:
            wids = [w for w in wids if w not in {"BGL_2k_w0", "Linux_2k_w5"}]
        label = f"{cohort}_{regime}" + ("_excl2" if excl_bgl_linux else "")
        target_dict = idx_fail if regime == "safe" else idx_map
        metric_name = "false_FAIL" if regime == "safe" else "false_PASS"

        for sc in scenarios:
            exact_vec = np.array([target_dict[(cohort, regime, sc, w, "exact_envelope")] for w in wids])
            for base in baselines:
                base_vec = np.array([target_dict[(cohort, regime, sc, w, base)] for w in wids])
                st = mcnemar_exact(exact_vec, base_vec)
                paired_rows.append({"group": label, "metric": metric_name, "scenario": sc, "baseline": base, **st})

        # Pooled across the 2 MNAR missing_first_high scenarios (0.05 and 0.10)
        for pool_name, pool_scs in [("mnar_0p05_0p10_pooled", ["missing_first_high_0p05", "missing_first_high_0p10"]), ("all_6_scenarios_pooled", scenarios)]:
            exact_vec = np.array([target_dict[(cohort, regime, sc, w, "exact_envelope")] for sc in pool_scs for w in wids])
            for base in baselines:
                base_vec = np.array([target_dict[(cohort, regime, sc, w, base)] for sc in pool_scs for w in wids])
                st = mcnemar_exact(exact_vec, base_vec)
                paired_rows.append({"group": label, "metric": metric_name, "scenario": pool_name, "baseline": base, **st})

    # Real-log multi-mu MNAR missingness sensitivity sweep (mu = 0.00, 0.05, 0.10, 0.15, 0.20, 0.25)
    sweep_rows: List[Dict] = []
    with tempfile.TemporaryDirectory() as td:
        real_windows = load_real_windows(pathlib.Path(td))
        unsafe_wins = [w for w in real_windows if w["regime"] == "unsafe"]
        for mu in (0.00, 0.05, 0.10, 0.15, 0.20, 0.25):
            for cohort in ("loghub_public_logs", "nslkdd_network_flows"):
                sub = [w for w in unsafe_wins if w["cohort"] == cohort]
                for method in ("exact_envelope", "shifted_aocca", "n01", "huber", "serial_huber"):
                    fp = 0
                    for i, w in enumerate(sub):
                        rng = random.Random(pm.SEED_BASE + 9000 + i + int(round(mu * 1000)))
                        sc = "clean" if mu == 0.0 else f"missing_first_high_0p{int(round(mu*100)):02d}"
                        evs = pm.build_channel_events(w["latent"], sc, epsilon=0.0, mu=mu, rng=rng)
                        out = pm.evaluate_method(evs, method, epsilon=0.0, mu=mu, horizon=pm.WINDOW_LEN)
                        fp += int(out["ever_pass"])
                    sweep_rows.append(
                        {
                            "cohort": cohort,
                            "n_unsafe_windows": len(sub),
                            "mu": mu,
                            "method": method,
                            "false_pass_count": fp,
                            "false_pass_rate": fp / float(len(sub)),
                        }
                    )

    out_paired = RES_DIR / "public_telemetry_paired_stats.csv"
    with out_paired.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(paired_rows[0].keys()))
        w.writeheader()
        w.writerows(paired_rows)

    out_sweep = RES_DIR / "public_telemetry_mu_sensitivity.csv"
    with out_sweep.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sweep_rows[0].keys()))
        w.writeheader()
        w.writerows(sweep_rows)

    out_json = RES_DIR / "public_telemetry_paired_and_mu_summary.json"
    out_json.write_text(json.dumps({"paired_stats": paired_rows, "mu_sensitivity": sweep_rows}, indent=2), encoding="utf-8")

    manifest_path = RES_DIR / "manifest_sha256.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for p in (out_paired, out_sweep, out_json):
            manifest[p.name] = {"bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    print("=== KEY MCNEMAR CONTRASTS (Loghub n=40 & excl2 n=38 & NSL-KDD n=112) ===")
    for r in paired_rows:
        if r["scenario"] in {"missing_first_high_0p10", "contamination_0p05", "mnar_0p05_0p10_pooled"} and r["baseline"] in {"shifted_aocca", "n01", "huber"}:
            print(
                f"{r['group']:26s} | {r['scenario']:23s} | vs {r['baseline']:13s} | exact={r['exact_rate']:.4f} base={r['baseline_rate']:.4f} | disc=({r['n_exact0_base1']},{r['n_exact1_base0']}) | p={r['mcnemar_p_exact']:.4e}"
            )
    print("\n=== REAL-LOG MULTI-MU MNAR SWEEP ===")
    for r in sweep_rows:
        if r["method"] in {"exact_envelope", "shifted_aocca", "n01", "huber"}:
            print(f"{r['cohort']:20s} | mu={r['mu']:.2f} | {r['method']:15s} | FP={r['false_pass_count']:3d}/{r['n_unsafe_windows']} ({100*r['false_pass_rate']:5.1f}%)")


if __name__ == "__main__":
    main()
