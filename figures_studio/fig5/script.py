#!/usr/bin/env python3
"""Generate Figure 5: Risk-Delay Trade-off and Safe-Side ECDF (V2)."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig5.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=9.0)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.16, 3.40), gridspec_kw={"width_ratios": [1.0, 1.05]}, constrained_layout=True
)

trade = {r["method"]: r for r in rows if r["panel"] == "n01_tradeoff"}
specs = [
    ("anytime_eprocess", "Anytime E-process", "#1D4ED8", "D", (165, 14.5), "right"),
    ("likelihood_ratio", "Likelihood ratio", "#475569", "^", (34, 24.5), "right"),
    ("pointwise_repeated_normal", "Repeated Wald", "#B91C1C", "o", (195, 44.5), "right"),
    ("fixed_horizon_normal", "Fixed Wald", "#0F766E", "s", (390, 26.0), "left"),
]
for key, lbl, col, mk, xy_txt, side in specs:
    r = trade[key]
    x, y = float(r["x_step"]), float(r["y_pct"])
    lo, hi = float(r["ci_low_pct"]), float(r["ci_high_pct"])
    ax1.errorbar(
        x, y, yerr=[[y - lo], [hi - y]], fmt=mk, markersize=6.0,
        color=col, ecolor=col, elinewidth=1.3, capsize=3.0, zorder=4,
    )
    qk.add_clean_lateral_callout(
        ax1, xy=(x, y), xytext=xy_txt,
        text=f"{lbl}\n({int(x)}, {y:.2f}%)",
        color=col, side=side, ha="center", shrinkB=5.0, fontsize=8.8,
    )

ax1.axhline(5.0, color=OI["slate"], ls="--", lw=1.0, label=r"Nominal $\alpha_+ = 5\%$", zorder=2)
ax1.set_xscale("log")
ax1.set_xlim(11, 1550)
ax1.set_xticks([15, 20, 50, 100, 300, 1000])
ax1.xaxis.set_major_formatter(mticker.ScalarFormatter())
ax1.xaxis.set_minor_formatter(mticker.NullFormatter())
ax1.set_ylim(-2.0, 54)
ax1.set_xlabel("Safe median first favorable step (log)")
ax1.set_ylabel("Unsafe false favorable rate (%)")
ax1.set_title(r"(a) Clean risk vs. delay ($T=1{,}000$)")
qk.style_axes(ax1)
qk.place_panel_top_legend(ax1, ncol=1, fontsize=8.5, pad=4.0)

ecdf = {}
for r in rows:
    if r["panel"] == "targeted_ecdf":
        ecdf.setdefault(r["method"], []).append((int(r["x_step"]), float(r["y_pct"])))

for key, lbl, col, ls in [
    ("huber_missing_as_one", "Huber + loss-1 (med. 42)", OI["green"], ":"),
    ("shifted_aocca", "Shifted AOCCA (med. 62)", OI["orange"], "--"),
    ("exact_envelope", "Exact Envelope (med. 96)", OI["blue"], "-"),
]:
    pts = sorted(ecdf[key])
    ax2.step([p[0] for p in pts], [p[1] for p in pts], where="post", color=col, ls=ls, lw=2.0, label=lbl, zorder=3)

ax2.set_xlim(0, 200)
ax2.set_ylim(-2.0, 105)
ax2.set_xlabel(r"Scheduled event slot $t$")
ax2.set_ylabel("Safe trajectories certified (%)")
ax2.set_title(r"(b) Targeted safe ECDF ($5\%+5\%$)")
qk.style_axes(ax2)
qk.place_panel_top_legend(ax2, ncol=2, fontsize=8.5, pad=4.0)

qk.export_figure(
    fig, OUT, "fig5", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX redraw of clean risk-delay trade-off and targeted safe ECDF.",
)
print("Generated V2 fig5")
