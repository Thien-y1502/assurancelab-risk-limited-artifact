#!/usr/bin/env python3
"""Generate Figure 6: Cross-Environment Repeatability (Host vs Docker vs Azure ACI) (V2)."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig6.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=9.0)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.16, 3.40), gridspec_kw={"width_ratios": [1.0, 1.08]}, constrained_layout=True
)

n01_map = {(r["environment"], r["method"]): float(r["rate_pct"]) for r in rows if r["panel"] == "n01_repeatability"}
m_list = [
    ("anytime_eprocess", "Anytime\nE-proc."),
    ("fixed_horizon_normal", "Fixed\nWald"),
    ("likelihood_ratio", "Lik.\nRatio"),
    ("pointwise_repeated_normal", "Rep.\nWald"),
]
xs = np.arange(len(m_list))
w = 0.27
envs = [
    ("Host_2000", r"Host ($R=2{,}000$)", OI["blue"], ""),
    ("Docker_500_matched", r"Docker ($R=500$)", OI["orange"], "//"),
    ("Azure_ACI_500_matched", r"Azure ACI ($R=500$)", OI["green"], ".."),
]
for j, (ekey, elbl, col, pat) in enumerate(envs):
    vals = [n01_map[(ekey, m)] for m, _ in m_list]
    bars = ax1.bar(
        xs + (j - 1) * w, vals, width=w, color=col, edgecolor="#222222",
        linewidth=0.55, hatch=pat, label=elbl, zorder=3,
    )
    for b in bars:
        h = b.get_height()
        y_txt = h + 1.6
        ax1.text(
            b.get_x() + b.get_width() / 2, y_txt, f"{h:.2f}",
            ha="center", va="bottom", fontsize=9.0, rotation=90, color="#111827",
            bbox=dict(boxstyle="square,pad=0.06", facecolor="white", edgecolor="none", alpha=0.92),
            zorder=6,
        )

ax1.axhline(5.0, color=OI["slate"], ls="--", lw=0.9, label=r"Nominal $\alpha_+ = 5\%$", zorder=2)
ax1.set_xticks(xs)
ax1.set_xticklabels([lbl for _, lbl in m_list])
ax1.set_ylim(0, 62)
ax1.set_ylabel("False favorable rate (%)")
ax1.set_title("(a) N01 Host vs. Docker & Azure")
qk.style_axes(ax1)
ax1.grid(axis="x", visible=False)
ax1.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#CBD5E1")

n02_map = {
    (r["scenario"], r["environment"], r["method"]): float(r["rate_pct"])
    for r in rows if r["panel"] == "n02_targeted_repeatability"
}
scens = [
    ("clean", "Clean"),
    ("missingness_0p05", "Miss\n5%"),
    ("contamination_0p05", "Corr.\n5%"),
    ("contamination_missingness_0p05", "Both\n5%"),
    ("missing_first_high_0p05", "MNAR\n10-slot"),
]
series = [
    ("exact_envelope", "Host_2000", r"Exact / Host ($2{,}000$)", OI["blue"], "o", -0.24),
    ("exact_envelope", "Docker_500_matched", r"Exact / Docker ($500$)", OI["blue"], "s", -0.08),
    ("shifted_aocca", "Host_2000", r"Shifted / Host ($2{,}000$)", OI["orange"], "o", +0.08),
    ("shifted_aocca", "Docker_500_matched", r"Shifted / Docker ($500$)", OI["orange"], "s", +0.24),
]
for mkey, ekey, lbl, col, mk, dx in series:
    xx = np.arange(len(scens)) + dx
    yy = [n02_map[(sc, ekey, mkey)] for sc, _ in scens]
    ax2.scatter(xx, yy, marker=mk, s=44, color=col, edgecolors="white", linewidths=0.7, label=lbl, zorder=4)

ax2.axhline(5.0, color=OI["slate"], ls="--", lw=0.9, zorder=2)
ax2.set_xticks(np.arange(len(scens)))
ax2.set_xticklabels([lbl for _, lbl in scens])
ax2.set_xlim(-0.52, 4.52)
ax2.set_ylim(-3, 72)
ax2.set_ylabel("False favorable rate (%)")
ax2.set_title("(b) Targeted N02 Host vs. Docker")
qk.style_axes(ax2)
ax2.grid(axis="x", visible=False)
ax2.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#CBD5E1")

qk.export_figure(
    fig, OUT, "fig6", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX redraw of cross-environment repeatability with >=9.0pt bar labels.",
)
print("Generated V2 fig6")
