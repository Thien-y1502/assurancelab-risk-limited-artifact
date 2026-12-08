#!/usr/bin/env python3
"""Generate Figure 2: MNAR Counterexample Wealth Trajectory and Empirical Crossing Rates (V2)."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig2.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=9.0)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))
traj = {}
rates = {}
for r in rows:
    if r["panel"] == "trajectory":
        traj.setdefault(r["series"], []).append((int(r["step"]), float(r["value"])))
    else:
        rates[r["series"]] = (
            float(r["value"]),
            float(r["ci_low"]) if r["ci_low"] else None,
            float(r["ci_high"]) if r["ci_high"] else None,
        )

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.16, 3.25), gridspec_kw={"width_ratios": [1.15, 1.0]}, constrained_layout=True
)

for key, label, col, ls, lw in [
    ("unadjusted_n01", r"Unadjusted N01 ($m_{\mathrm{u}} = 0.20$)", OI["purple"], ":", 1.9),
    ("shifted_aocca", r"Shifted AOCCA ($m_{\mathrm{u}} = 0.15$)", OI["orange"], "--", 2.1),
    ("exact_envelope", r"Exact Envelope $\underline{M}_t$", OI["blue"], "-", 2.1),
]:
    pts = sorted(traj[key])
    ax1.plot([p[0] for p in pts], [p[1] for p in pts], color=col, ls=ls, lw=lw, label=label, zorder=3)

ax1.axhline(20.0, color=OI["slate"], ls="-.", lw=1.0, label=r"Threshold $1/\alpha_+ = 20$", zorder=2)
ax1.axvspan(1, 10, color="#FFE8D6", alpha=0.55, zorder=1)
ax1.text(5.5, 105.0, "10 omitted\n$Y_t=1$", fontsize=9.0, color="#7F2F00", ha="center", va="center")

ax1.set_yscale("log")
ax1.set_xlim(0, 54)
ax1.set_ylim(0.004, 260.0)
ax1.set_xlabel(r"Scheduled event slot $t$")
ax1.set_ylabel("Favorable evidence wealth")
ax1.set_title(r"(a) Counterexample ($\{K = 10\}$ in $1..52$)")
qk.style_axes(ax1)
ax1.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#CBD5E1", fontsize=8.5 if False else 9.0)

qk.ortho_callout(
    ax1, r"$20.85 > 20$", xy=(52, 20.852), xytext=(31.0, 90.0),
    color=OI["orange"], mode="hv", fontsize=9.0,
)
qk.ortho_callout(
    ax1, r"$0.331 \ll 20$", xy=(52, 0.3311), xytext=(30.0, 2.2),
    color=OI["blue"], mode="hv", fontsize=9.0,
)

items = [
    ("Exact Envelope\n(Targeted)", rates["exact_envelope_emp"], OI["blue"], "D"),
    ("Shifted AOCCA\n(Analytic LB)", rates["analytic_shifted_lb"], OI["gold"], "s"),
    ("Shifted AOCCA\n(Targeted)", rates["shifted_aocca_emp"], OI["orange"], "o"),
    ("Unadjusted N01\n(Targeted)", rates["unadjusted_n01_emp"], OI["purple"], "^"),
]
for i, (lbl, (val, lo, hi), col, mk) in enumerate(items):
    if lo is not None and hi is not None:
        ax2.errorbar(
            val, i, xerr=[[val - lo], [hi - val]], fmt=mk, markersize=6.0,
            color=col, ecolor=col, elinewidth=1.4, capsize=3.2, zorder=4,
        )
    else:
        ax2.plot(val, i, marker=mk, markersize=6.2, color=col, zorder=4)
    if val < 15:
        ax2.text(val + 4.0, i, f"{val:.2f}%", fontsize=9.0, fontweight="bold", color=col, ha="left", va="center", zorder=5)
    else:
        ax2.text(val, i - 0.28, f"{val:.2f}%", fontsize=9.0, fontweight="bold", color=col, ha="center", va="bottom", zorder=5)

ax2.axvline(5.0, color=OI["slate"], ls="--", lw=1.0, label=r"Budget $\alpha_+ = 5\%$", zorder=2)
ax2.set_yticks(range(len(items)))
ax2.set_yticklabels([x[0] for x in items])
ax2.invert_yaxis()
ax2.set_xlim(-4, 102)
ax2.set_ylim(3.55, -0.75)
ax2.set_xlabel("Ever-issued false favorable rate (%)")
ax2.set_title("(b) Analytic LB vs. empirical MNAR")
qk.style_axes(ax2, grid="major")
ax2.grid(axis="y", visible=False)
ax2.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#CBD5E1")

qk.export_figure(
    fig, OUT, "fig2", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX redraw of Proposition 2 MNAR counterexample and empirical crossing rates.",
)
print("Generated V2 fig2")
