#!/usr/bin/env python3
"""Generate Figure 7: Public Security Telemetry MNAR Validation (Loghub & NSL-KDD) (V2)."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig7.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=9.0)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))
loghub = {(r["scenario"], r["method"]): r for r in rows if r["cohort"] == "loghub_public_logs"}

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.16, 3.85), gridspec_kw={"width_ratios": [1.18, 1.0]}, constrained_layout=True
)

scens = [
    ("clean", "Clean"),
    ("missingness_0p05", "Miss\n5%"),
    ("contamination_0p05", "Corr.\n5%"),
    ("contamination_missingness_0p05", "Both\n5%"),
    ("missing_first_high_0p05", "MNAR\n5%"),
    ("missing_first_high_0p10", "MNAR\n10%"),
]
methods = [
    ("exact_envelope", "Exact Envelope", OI["blue"], "D", -0.24),
    ("shifted_aocca", "Shifted AOCCA", OI["orange"], "o", -0.08),
    ("huber", "Huber / N01", OI["purple"], "^", +0.08),
    ("huber_missing_as_one", "Huber + loss-1", OI["green"], "s", +0.24),
]

for mkey, mlbl, col, mk, dx in methods:
    xs = np.arange(len(scens)) + dx
    ys = np.array([float(loghub[(sc, mkey)]["unsafe_rate_pct"]) for sc, _ in scens])
    lo = np.array([float(loghub[(sc, mkey)]["wilson_low_pct"]) for sc, _ in scens])
    hi = np.array([float(loghub[(sc, mkey)]["wilson_high_pct"]) for sc, _ in scens])
    ax1.errorbar(
        xs, ys, yerr=[ys - lo, hi - ys], fmt=mk, markersize=5.0,
        linewidth=0, elinewidth=1.05, capsize=2.2, color=col,
        markeredgecolor="white", markeredgewidth=0.5, label=mlbl, zorder=4,
    )

ax1.axhline(5.0, color=OI["slate"], ls="--", lw=1.0, label=r"Nominal $\alpha_+ = 5\%$", zorder=2)
ax1.set_xticks(np.arange(len(scens)))
ax1.set_xticklabels([lbl for _, lbl in scens])
ax1.set_xlim(-1.05, 5.55)
ax1.set_ylim(-2.5, 68.0)
ax1.set_ylabel("Unsafe false favorable rate (%)")
ax1.set_title(r"(a) Loghub unsafe windows ($n=40$)")
qk.style_axes(ax1)
ax1.grid(axis="x", visible=False)

ax1.annotate(
    "2 burst windows\n(5.00% clean)",
    xy=(-0.26, 5.0), xytext=(-0.14, 28.0),
    fontsize=8.8, fontweight="bold", color=OI["blue"], ha="left", va="center",
    bbox=dict(boxstyle="round,pad=0.24", facecolor="white", edgecolor=OI["blue"], lw=0.85),
    arrowprops=dict(arrowstyle="-|>", color=OI["blue"], lw=1.2, shrinkA=2, shrinkB=5, connectionstyle="angle,angleA=180,angleB=90,rad=3"),
)

# Panel (b): Safe-side median detection step across Loghub safe windows (n=18, 18/18 detected)
safe_scens = [
    ("clean", "Clean"),
    ("missingness_0p05", "Miss\n5%"),
    ("contamination_0p05", "Corr.\n5%"),
    ("contamination_missingness_0p05", "Both\n5%"),
    ("missing_first_high_0p10", "MNAR\n10%"),
]
xs_s = np.arange(len(safe_scens))
w = 0.26
safe_arms = [
    ("exact_envelope", "Exact Envelope", OI["blue"], ""),
    ("shifted_aocca", "Shifted AOCCA", OI["orange"], "//"),
    ("huber", "Huber / N01", OI["purple"], ".."),
]
for j, (mkey, mlbl, col, pat) in enumerate(safe_arms):
    vals = [float(loghub[(sc, mkey)]["safe_median_step"]) for sc, _ in safe_scens]
    bars = ax2.bar(
        xs_s + (j - 1) * w, vals, width=w, color=col, edgecolor="#222222",
        linewidth=0.55, hatch=pat, label=mlbl, zorder=3,
    )
    for b in bars:
        h = b.get_height()
        ax2.text(
            b.get_x() + b.get_width() / 2, h + 3.0, f"{int(round(h))}",
            ha="center", va="bottom", fontsize=9.0, rotation=90, color="#111827", zorder=5,
        )

ax2.set_xticks(xs_s)
ax2.set_xticklabels([lbl for _, lbl in safe_scens])
ax2.set_ylim(0, 175)
ax2.set_ylabel("Safe median crossing step")
ax2.set_title(r"(b) Loghub safe windows ($n=18$, 18/18)")
qk.style_axes(ax2)
ax2.grid(axis="x", visible=False)
qk.place_top_legend(fig, ncol=3, y=1.01, fontsize=8.8)

qk.export_figure(
    fig, OUT, "fig7", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX figure for M2 public Loghub and NSL-KDD MNAR telemetry validation.",
)
print("Generated V2 fig7")
