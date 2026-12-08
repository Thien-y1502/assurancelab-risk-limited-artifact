#!/usr/bin/env python3
"""Generate Figure 3: Unsafe-Boundary Wilson Forest (N01 Calibration & Targeted N02) (V2)."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig3.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=9.0)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.16, 3.35), gridspec_kw={"width_ratios": [0.95, 1.35]}, constrained_layout=True
)

# Panel (a): N01 Calibration
n01_rows = {r["method"]: r for r in rows if r["panel"] == "n01_calibration"}
n01_order = [
    ("anytime_eprocess", "Anytime\nE-process", OI["blue"], "D"),
    ("fixed_horizon_normal", "Fixed\nWald", OI["green"], "s"),
    ("likelihood_ratio", "Likelihood\nratio", OI["gold"], "^"),
    ("pointwise_repeated_normal", "Repeated\nWald", OI["orange"], "o"),
]
for i, (key, lbl, col, mk) in enumerate(n01_order):
    r = n01_rows[key]
    val, lo, hi = float(r["rate_pct"]), float(r["wilson_low_pct"]), float(r["wilson_high_pct"])
    ax1.errorbar(
        val, i, xerr=[[val - lo], [hi - val]], fmt=mk, markersize=5.8,
        color=col, ecolor=col, elinewidth=1.4, capsize=3.0, zorder=4,
    )
    if key == "pointwise_repeated_normal":
        ax1.text(val, i - 0.30, f"{val:.2f}% [{lo:.2f}, {hi:.2f}]", fontsize=9.0, color=col, ha="center", va="bottom")
    else:
        ax1.text(hi + 2.0, i, f"{val:.2f}% [{lo:.2f}, {hi:.2f}]", fontsize=9.0, color=col, ha="left", va="center")

ax1.axvline(5.0, color=OI["slate"], ls="--", lw=1.0, label=r"Budget $\alpha_+ = 5\%$", zorder=2)
ax1.set_yticks(range(len(n01_order)))
ax1.set_yticklabels([x[1] for x in n01_order])
ax1.invert_yaxis()
ax1.set_xlim(0, 62)
ax1.set_ylim(3.55, -0.70)
ax1.set_xlabel("Ever-issued false favorable rate (%)")
ax1.set_title(r"(a) N01 calibration ($T=1{,}000$)")
qk.style_axes(ax1)
ax1.grid(axis="y", visible=False)
ax1.legend(loc="center right", frameon=True, facecolor="white", edgecolor="#CBD5E1")

# Panel (b): Targeted N02 multi-condition Wilson intervals
scens = [
    ("clean", "Clean"),
    ("missingness_0p05", "Miss\n5%"),
    ("contamination_0p05", "Corr.\n5%"),
    ("contamination_missingness_0p05", "Both\n5%"),
    ("missing_first_high_0p05", "MNAR\n10-slot"),
]
methods = [
    ("exact_envelope", "Exact Envelope", OI["blue"], "D", -0.28),
    ("shifted_aocca", "Shifted AOCCA", OI["orange"], "o", -0.14),
    ("huber_missing_as_one", "Huber + loss-1", OI["green"], "s", 0.00),
    ("huber", "Huber / Serial", OI["gold"], "v", 0.14),
    ("n01", "Unadjusted N01", OI["purple"], "^", 0.28),
]
lookup = {(r["scenario"], r["method"]): r for r in rows if r["panel"] == "n02_targeted"}
for mkey, mlbl, col, mk, dx in methods:
    xs = np.arange(len(scens)) + dx
    ys = np.array([float(lookup[(sc, mkey)]["rate_pct"]) for sc, _ in scens])
    lo = np.array([float(lookup[(sc, mkey)]["wilson_low_pct"]) for sc, _ in scens])
    hi = np.array([float(lookup[(sc, mkey)]["wilson_high_pct"]) for sc, _ in scens])
    ax2.errorbar(
        xs, ys, yerr=[ys - lo, hi - ys], fmt=mk, markersize=5.0,
        linewidth=0, elinewidth=1.1, capsize=2.2, color=col,
        markeredgecolor="white", markeredgewidth=0.5, label=mlbl, zorder=4,
    )

ax2.axhline(5.0, color=OI["slate"], ls="--", lw=1.0, label=r"Nominal $\alpha_+ = 5\%$", zorder=2)
ax2.set_xticks(np.arange(len(scens)))
ax2.set_xticklabels([lbl for _, lbl in scens])
ax2.set_xlim(-0.55, 4.55)
ax2.set_ylim(-2.5, 108)
ax2.set_ylabel("False favorable rate (%)")
ax2.set_title(r"(b) Targeted N02 ($R=2{,}000$, $T=200$)")
qk.style_axes(ax2)
ax2.grid(axis="x", visible=False)
ax2.legend(loc="upper left", ncol=2, frameon=True, facecolor="white", edgecolor="#CBD5E1", columnspacing=0.8)

qk.export_figure(
    fig, OUT, "fig3", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX redraw of Campaign 1 and Campaign 3 unsafe-boundary Wilson intervals.",
)
print("Generated V2 fig3")
