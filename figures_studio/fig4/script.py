#!/usr/bin/env python3
"""Generate Figure 4: Paired Envelope Contrasts & Evaluated Group-Rate Differences (V3)."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig4.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=9.0)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.16, 3.30), gridspec_kw={"width_ratios": [1.14, 1.0]}, constrained_layout=True
)

sc_labels = [
    ("missingness_0p05", "Missing\n5%"),
    ("contamination_0p05", "Corrupt\n5%"),
    ("contamination_missingness_0p05", "Both\n5%"),
    ("missing_first_high_0p05", "MNAR\n10-slot"),
]
p_lookup = {r["scenario"]: r for r in rows if r["panel"] == "targeted_paired"}
def _fmt_pp(v: float) -> str:
    return f"\u2212{abs(v):.2f}" if v < 0 else f"+{v:.2f}"

for i, (sc, lbl) in enumerate(sc_labels):
    r = p_lookup[sc]
    val, lo, hi = float(r["diff_pp"]), float(r["ci_low_pp"]), float(r["ci_high_pp"])
    col = OI["blue"] if val < 0 else OI["orange"]
    ax1.errorbar(
        val, i, xerr=[[val - lo], [hi - val]], fmt="D", markersize=5.6,
        color=col, ecolor=col, elinewidth=1.4, capsize=3.0, zorder=4,
    )
    txt_pp = f"{_fmt_pp(val)} [{_fmt_pp(lo)}, {_fmt_pp(hi)}]"
    if sc == "missing_first_high_0p05":
        ax1.text(hi + 2.5, i, txt_pp, fontsize=9.0, color=col, fontweight="bold", ha="left", va="center")
    elif sc == "missingness_0p05":
        ax1.text(hi + 2.0, i, txt_pp, fontsize=9.0, color=col, fontweight="bold", ha="left", va="center")
    else:
        ax1.text(lo - 2.0, i, txt_pp, fontsize=9.0, color=col, fontweight="bold", ha="right", va="center")

ax1.axvline(0.0, color=OI["slate"], ls="--", lw=1.0, label=r"Zero contrast ($0$ pp)", zorder=2)
ax1.set_yticks(range(len(sc_labels)))
ax1.set_yticklabels([x[1] for x in sc_labels])
ax1.invert_yaxis()
ax1.set_xlim(-64, 46)
ax1.set_ylim(3.55, -0.55)
ax1.set_xlabel("Exact minus Shifted AOCCA (pp)")
ax1.set_title("(a) Targeted paired contrasts")
qk.style_axes(ax1)
ax1.grid(axis="y", visible=False)
qk.place_panel_top_legend(ax1, ncol=1, fontsize=8.5, pad=4.0)

arch_sc = [
    ("clean", "Clean"),
    ("contamination_0p05", "Corr.\n5%"),
    ("missingness_0p05", "Miss\n5%"),
    ("contamination_missingness_0p05", "Both\n5%"),
]
a_lookup = {(r["scenario"], r["contrast"]): float(r["diff_pp"]) for r in rows if r["panel"] == "archived_group_diff"}
xs = np.arange(len(arch_sc))
w = 0.36
gap = 0.03
y_n01 = [a_lookup[(sc, "n01_anytime_minus_aocca")] for sc, _ in arch_sc]
y_hub = [a_lookup[(sc, "huber_robust_betting_minus_aocca")] for sc, _ in arch_sc]

b1 = ax2.bar(xs - w / 2 - gap, y_n01, width=w, color=OI["purple"], edgecolor="#222222", linewidth=0.6, label=r"Unadjusted $-$ AOCCA", zorder=3)
b2 = ax2.bar(xs + w / 2 + gap, y_hub, width=w, color=OI["gold"], edgecolor="#222222", linewidth=0.6, hatch="//", label=r"Huber $-$ AOCCA", zorder=3)
for idx_bar, bars in enumerate((b1, b2)):
    for j_sc, b in enumerate(bars):
        h = b.get_height()
        lbl_str = f"{h:+.2f}" if h > 0 else "0.00"
        if h > 1.0:
            ax2.text(b.get_x() + b.get_width() / 2, h + 1.8, lbl_str, ha="center", va="bottom", fontsize=9.0, rotation=90, color="#111827")
        elif idx_bar == 0:
            ax2.text(b.get_x() + b.get_width() / 2, h + 1.8, lbl_str, ha="center", va="bottom", fontsize=9.0, rotation=90, color="#111827")
        else:
            ax2.text(b.get_x() + b.get_width() / 2 + 0.04, h + 1.8, lbl_str, ha="center", va="bottom", fontsize=9.0, rotation=90, color="#111827")

ax2.set_xticks(xs)
ax2.set_xticklabels([x[1] for x in arch_sc])
ax2.set_ylim(0, 96)
ax2.set_ylabel("Excess over AOCCA (pp)")
ax2.set_title("(b) Evaluated group excess")
qk.style_axes(ax2)
ax2.grid(axis="x", visible=False)
qk.place_panel_top_legend(ax2, ncol=2, fontsize=8.5, pad=4.0)

qk.export_figure(
    fig, OUT, "fig4", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V3 IEEE STIX redraw of paired trajectory contrasts and evaluated group excess (purged Archived).",
)
print("Generated V2 fig4")
