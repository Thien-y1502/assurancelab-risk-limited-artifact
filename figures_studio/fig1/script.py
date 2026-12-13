#!/usr/bin/env python3
"""Generate Figure 1: Two-Layer Assurance-Contract Architecture with Graphic-Rich Domain Glyphs."""
import csv
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle, Arc

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig1.pdf"
FIG2_CSV = OUT.parent / "fig2" / "plot_data.csv"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=9.0)
OI = qk.OI


def rbox(ax, x, y, w, h, fc="white", ec=OI["slate"], lw=1.0, r=0.10, ls="-", zorder=2, alpha=1.0):
    p = FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0.0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder, alpha=alpha,
    )
    ax.add_patch(p)
    return p


def ortho_arrow(ax, pts, color=OI["slate"], lw=1.25, ls="-", arrow=True, zorder=6):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    if len(pts) > 2:
        ax.plot(xs[:-1], ys[:-1], color=color, lw=lw, ls=ls, solid_capstyle="round", solid_joinstyle="round", zorder=zorder)
    if arrow:
        arr = FancyArrowPatch(
            pts[-2], pts[-1], arrowstyle="-|>,head_length=4.8,head_width=2.8",
            color=color, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0, mutation_scale=1.0, zorder=zorder + 0.2,
        )
        ax.add_patch(arr)
    else:
        ax.plot(xs[-2:], ys[-2:], color=color, lw=lw, ls=ls, solid_capstyle="round", zorder=zorder)


def draw_db_cylinder(ax, cx, cy, w=0.52, h=0.64, fc=OI["green_bg"], ec=OI["green"], zorder=5):
    eh = h * 0.24
    ax.add_patch(Rectangle((cx - w / 2, cy - h / 2 + eh / 2), w, h - eh, fc=fc, ec="none", zorder=zorder))
    ax.add_patch(Ellipse((cx, cy - h / 2 + eh / 2), w, eh, fc=fc, ec=ec, lw=1.05, zorder=zorder + 0.1))
    ax.plot([cx - w / 2, cx - w / 2], [cy - h / 2 + eh / 2, cy + h / 2 - eh / 2], color=ec, lw=1.05, zorder=zorder + 0.2)
    ax.plot([cx + w / 2, cx + w / 2], [cy - h / 2 + eh / 2, cy + h / 2 - eh / 2], color=ec, lw=1.05, zorder=zorder + 0.2)
    ax.add_patch(Arc((cx, cy - 0.02), w, eh * 0.85, theta1=195, theta2=345, color=ec, lw=0.8, zorder=zorder + 0.25))
    ax.add_patch(Ellipse((cx, cy + h / 2 - eh / 2), w, eh, fc="#D1FAE5", ec=ec, lw=1.05, zorder=zorder + 0.3))


def draw_shield_check(ax, cx, cy, s=0.28, fc=OI["gold_bg"], ec=OI["gold"], zorder=5):
    pts = [
        (cx, cy + s * 0.92), (cx + s * 0.78, cy + s * 0.56), (cx + s * 0.72, cy - s * 0.12),
        (cx, cy - s * 0.90), (cx - s * 0.72, cy - s * 0.12), (cx - s * 0.78, cy + s * 0.56),
    ]
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=1.15, zorder=zorder))
    ax.plot(
        [cx - s * 0.28, cx - s * 0.05, cx + s * 0.34],
        [cy - s * 0.02, cy - s * 0.24, cy + s * 0.24],
        color=ec, lw=1.6, solid_capstyle="round", solid_joinstyle="round", zorder=zorder + 0.2,
    )


# Load real MNAR counterexample curves from fig2/plot_data.csv (fail-closed, no silent fallbacks)
if not FIG2_CSV.is_file():
    raise FileNotFoundError(f"Required source CSV missing: {FIG2_CSV}")
traj_shifted, traj_exact = [], []
with FIG2_CSV.open(encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        if r["panel"] == "trajectory":
            if r["series"] == "shifted_aocca":
                traj_shifted.append((int(r["step"]), float(r["value"])))
            elif r["series"] == "exact_envelope":
                traj_exact.append((int(r["step"]), float(r["value"])))
if not traj_shifted or not traj_exact:
    raise ValueError("Missing shifted_aocca or exact_envelope trajectory rows in fig2/plot_data.csv")
traj_shifted.sort()
traj_exact.sort()

fig, ax = plt.subplots(figsize=(7.20, 4.30))
fig.subplots_adjust(left=0.005, right=0.995, bottom=0.005, top=0.995)
ax.set_xlim(0, 8.6)
ax.set_ylim(0, 5.14)
ax.axis("off")

# =====================================================================
# UPPER SCIENTIFIC LAYER
# =====================================================================
rbox(ax, 0.08, 2.74, 8.44, 2.32, fc=OI["blue_bg"], ec=OI["blue"], lw=1.15, ls="--", r=0.12, zorder=1, alpha=0.55)
ax.text(0.22, 4.86, "Upper Scientific Layer: Risk Model & Pathwise Envelope",
        ha="left", va="center", fontsize=9.8, fontweight="bold", color=OI["blue"], zorder=4)
ax.text(8.38, 4.86, r"vs. Shifted AOCCA ($m_{\mathrm{u}}=\tau_{\mathrm{u}}-\varepsilon-\mu$, fails MNAR)",
        ha="right", va="center", fontsize=8.6, color=OI["slate"], style="italic", zorder=4)

# U1: Latent Stream + distribution glyph
rbox(ax, 0.20, 2.88, 1.88, 1.78, fc="white", ec=OI["blue"], lw=1.05, r=0.09, zorder=3)
ax.text(1.14, 4.49, "Latent Control Stream", ha="center", va="center", fontsize=9.4, fontweight="bold", color=OI["blue"], zorder=5)
# Mini density curve glyph with tau_u cutoff
gx, gy, gw, gh = 0.34, 3.55, 1.60, 0.70
rbox(ax, gx, gy, gw, gh, fc=OI["slate_bg"], ec="#CBD5E1", lw=0.75, r=0.04, zorder=4)
xx = np.linspace(0, 1, 80)
yy = np.exp(-((xx - 0.56) ** 2) / 0.032) * 0.52
ax.fill_between(gx + 0.08 + xx * (gw - 0.16), gy + 0.07, gy + 0.07 + yy, color=OI["blue"], alpha=0.22, zorder=4.5)
ax.plot(gx + 0.08 + xx * (gw - 0.16), gy + 0.07 + yy, color=OI["blue"], lw=1.25, zorder=5)
tx = gx + 0.08 + 0.40 * (gw - 0.16)
ax.plot([tx, tx], [gy + 0.05, gy + gh - 0.06], color=OI["orange"], lw=1.05, ls="--", zorder=5.2)
ax.text(tx + 0.05, gy + gh - 0.15, r"$\tau_{\mathrm{u}}$", fontsize=9.0, color=OI["orange"], fontweight="bold", zorder=5.5)
ax.text(1.14, 3.30, r"Loss $Y_t \in [0, 1]$", ha="center", va="center", fontsize=9.0, color=OI["black"], zorder=5)
ax.text(1.14, 3.04, r"$H_{\mathrm{u}}:\ \mathbb{E}[Y_t\mid\mathcal{F}_{t-1}]\geq\tau_{\mathrm{u}}$", ha="center", va="center", fontsize=8.8, color=OI["slate"], zorder=5)

# U2: Adversarial Channel + MNAR slot strip glyph
rbox(ax, 2.30, 2.88, 1.94, 1.78, fc="white", ec=OI["orange"], lw=1.05, r=0.09, zorder=3)
ax.text(3.27, 4.49, "Adversarial Channel", ha="center", va="center", fontsize=9.4, fontweight="bold", color=OI["orange"], zorder=5)
# Slot strip showing dropped (MNAR), delayed, and corrupted slots
sx0, sy0, sw0 = 2.42, 3.78, 1.70
slot_states = ["drop", "drop", "ok", "corrupt", "ok", "delay", "ok", "ok"]
col_map = {"ok": OI["green_bg"], "drop": OI["orange_bg"], "corrupt": OI["purple_bg"], "delay": OI["gold_bg"]}
ec_map = {"ok": OI["green"], "drop": OI["orange"], "corrupt": OI["purple"], "delay": OI["gold"]}
lbl_map = {"ok": r"$Y_t$", "drop": r"$\times$", "corrupt": r"$\tilde{Y}$", "delay": r"$\Delta$"}
bw = sw0 / len(slot_states) - 0.022
for idx, st in enumerate(slot_states):
    bx = sx0 + idx * (bw + 0.022)
    rbox(ax, bx, sy0, bw, 0.39, fc=col_map[st], ec=ec_map[st], lw=0.85, r=0.03, zorder=5)
    ax.text(bx + bw / 2, sy0 + 0.195, lbl_map[st], ha="center", va="center", fontsize=8.5, color=ec_map[st], fontweight="bold", zorder=6)
ax.text(3.27, 3.53, r"Contract $(\varepsilon, \mu, \Delta, \eta_{\mathcal{C}})$", ha="center", va="center", fontsize=9.0, color=OI["black"], zorder=5)
ax.text(3.27, 3.27, "Selective MNAR omission,", ha="center", va="center", fontsize=8.8, color=OI["slate"], zorder=5)
ax.text(3.27, 3.04, "corruption, delay & replay", ha="center", va="center", fontsize=8.8, color=OI["slate"], zorder=5)

# U3+U4 combined visual card: Pathwise Envelope U_t + Real E-Process Wealth Plot + Ville Bound
rbox(ax, 4.46, 2.88, 3.94, 1.78, fc="white", ec=OI["blue"], lw=1.15, r=0.09, zorder=3)
ax.text(6.43, 4.49, r"Pathwise Envelope $\mathcal{U}_t$ & Time-Uniform Control", ha="center", va="center", fontsize=9.4, fontweight="bold", color=OI["blue"], zorder=5)

# Mini real e-process log-wealth plot on left inside U3+U4
px, py, pw, ph = 4.58, 3.02, 1.98, 1.28
rbox(ax, px, py, pw, ph, fc="#FAFCFF", ec="#CBD5E1", lw=0.8, r=0.04, zorder=4)
# Map log10(val) in [-2.4, 1.55] cleanly above bottom caption band
def map_pt(step, val):
    lx = px + 0.10 + (step / 52.0) * (pw - 0.20)
    lv = np.clip(np.log10(max(val, 1e-4)), -2.4, 1.55)
    ly = py + 0.28 + ((lv + 2.4) / 3.95) * (ph - 0.48)
    return lx, ly

# Threshold line 1/alpha_+ = 20 -> log10(20)=1.301
_, y_thr = map_pt(0, 20.0)
ax.plot([px + 0.07, px + pw - 0.06], [y_thr, y_thr], color=OI["slate"], lw=0.95, ls="-.", zorder=4.8)
ax.text(px + 0.11, y_thr + 0.04, r"$1/\alpha_+=20$", fontsize=8.6, color=OI["slate"], va="bottom", zorder=5.5)
sh_pts = [map_pt(s, v) for s, v in traj_shifted]
ex_pts = [map_pt(s, v) for s, v in traj_exact]
ax.plot([p[0] for p in sh_pts], [p[1] for p in sh_pts], color=OI["orange"], lw=1.45, ls="--", zorder=5.2)
ax.plot([p[0] for p in ex_pts], [p[1] for p in ex_pts], color=OI["blue"], lw=1.65, zorder=5.4)
ax.text(sh_pts[34][0], sh_pts[34][1] - 0.07, "AOCCA", fontsize=8.6, color=OI["orange"], ha="center", va="top", fontweight="bold", zorder=6)
ax.text(ex_pts[-1][0] - 0.05, ex_pts[-1][1] - 0.06, r"$\underline{M}_t$", fontsize=8.9, color=OI["blue"], ha="right", va="top", fontweight="bold", zorder=6)
ax.text(px + pw / 2, py + 0.05, r"Slot $t$ (log wealth)", fontsize=8.6, color=OI["slate"], ha="center", va="bottom", zorder=5.5)

# Right mathematical guarantees inside U3+U4
ax.text(7.49, 4.09, r"$\underline{M}_t = \inf_{y\in\mathcal{U}_t} M_t(y)$", ha="center", va="center", fontsize=9.4, color=OI["blue"], fontweight="bold", zorder=5)
ax.text(7.49, 3.74, r"$\underline{M}_t \leq M_t(Y)$ on $\mathcal{C}$", ha="center", va="center", fontsize=9.0, color=OI["black"], zorder=5)
rbox(ax, 6.64, 3.02, 1.70, 0.52, fc=OI["blue_bg"], ec=OI["blue"], lw=0.95, r=0.05, zorder=4.5)
ax.text(7.49, 3.28, r"$\mathbb{P}_{H_{\mathrm{u}}}(\mathrm{ever\ fav.}) \leq \alpha_+ + \eta_{\mathcal{C}}$", ha="center", va="center", fontsize=8.8, color=OI["blue"], fontweight="bold", zorder=5.5)

# =====================================================================
# INFORMATION BOUNDARY (MID)
# =====================================================================
mid_y = 2.34
ax.plot([0.08, 8.52], [mid_y, mid_y], color=OI["slate"], lw=1.1, ls=":", zorder=2)
rbox(ax, 3.42, mid_y - 0.17, 1.76, 0.34, fc="white", ec=OI["slate"], lw=0.85, r=0.06, zorder=4)
ax.text(4.30, mid_y, r"Info. Boundary $(I_t, J_t)$", ha="center", va="center", fontsize=8.8, fontweight="bold", color=OI["slate"], zorder=5)

# =====================================================================
# LOWER ENGINEERING LAYER
# =====================================================================
rbox(ax, 0.08, 0.08, 8.44, 1.86, fc=OI["green_bg"], ec=OI["green"], lw=1.15, ls="--", r=0.12, zorder=1, alpha=0.55)
ax.text(0.22, 0.26, "Lower Engineering Layer: Telemetry Gate & Fail-Closed Engine",
        ha="left", va="center", fontsize=9.8, fontweight="bold", color=OI["green"], zorder=4)
ax.text(8.38, 0.26, "Rejected updates leave wealth unaltered",
        ha="right", va="center", fontsize=8.6, color=OI["slate"], style="italic", zorder=4)

# L1: Signed Slot Collector with Telemetry Database Cylinder
rbox(ax, 0.20, 0.45, 1.88, 1.35, fc="white", ec=OI["green"], lw=1.05, r=0.09, zorder=3)
ax.text(1.14, 1.64, "Signed Slot Collector", ha="center", va="center", fontsize=9.4, fontweight="bold", color=OI["green"], zorder=5)
draw_db_cylinder(ax, 0.56, 1.01, w=0.44, h=0.60, fc=OI["green_bg"], ec=OI["green"], zorder=5)
ax.text(1.44, 1.27, r"Tuple $Z_t$", ha="center", va="center", fontsize=9.0, fontweight="bold", color=OI["black"], zorder=5)
ax.text(1.44, 1.00, r"IDs, $T^{\mathrm{evt}}, T^{\mathrm{ing}}$", ha="center", va="center", fontsize=8.7, color=OI["slate"], zorder=5)
ax.text(1.44, 0.72, r"Slots $I_t, J_t$", ha="center", va="center", fontsize=9.0, color=OI["green"], fontweight="bold", zorder=5)

# L2: Integrity & Slot Gate with Assurance Shield
rbox(ax, 2.30, 0.45, 1.94, 1.35, fc="white", ec=OI["gold"], lw=1.05, r=0.09, zorder=3)
ax.text(3.27, 1.64, "Integrity & Slot Gate", ha="center", va="center", fontsize=9.4, fontweight="bold", color=OI["gold"], zorder=5)
draw_shield_check(ax, 2.62, 1.01, s=0.27, fc=OI["gold_bg"], ec=OI["gold"], zorder=5)
ax.text(3.55, 1.29, "Auth / Unique ID", ha="center", va="center", fontsize=8.8, color=OI["black"], zorder=5)
ax.text(3.55, 1.01, r"Fresh $\leq\Delta$, mono.", ha="center", va="center", fontsize=8.8, color=OI["slate"], zorder=5)
ax.text(3.55, 0.73, r"Miss $M_i \leq \mu T_{\mathrm{exp}}$", ha="center", va="center", fontsize=8.8, color=OI["gold"], fontweight="bold", zorder=5)

# L3: Fail-Closed Decision Lattice (5-state badges)
rbox(ax, 4.46, 0.45, 2.08, 1.35, fc="white", ec=OI["green"], lw=1.05, r=0.09, zorder=3)
ax.text(5.50, 1.64, "Fail-Closed Verdict Lattice", ha="center", va="center", fontsize=9.4, fontweight="bold", color=OI["green"], zorder=5)
states = [
    (4.56, 1.15, 0.89, "Favorable", OI["green_bg"], OI["green"]),
    (5.55, 1.15, 0.89, "Unfav.", OI["orange_bg"], OI["orange"]),
    (4.56, 0.83, 0.89, "Indet.", OI["slate_bg"], OI["slate"]),
    (5.55, 0.83, 0.89, "Conflict", OI["purple_bg"], OI["purple"]),
]
for bx, by, bw, lbl, bfc, bec in states:
    rbox(ax, bx, by, bw, 0.26, fc=bfc, ec=bec, lw=0.85, r=0.04, zorder=5)
    ax.text(bx + bw / 2, by + 0.13, lbl, ha="center", va="center", fontsize=8.8, fontweight="bold", color=bec, zorder=6)
rbox(ax, 4.56, 0.53, 1.88, 0.24, fc=OI["orange_bg"], ec=OI["orange"], lw=0.85, r=0.04, zorder=5)
ax.text(5.50, 0.65, "Integrity Violation (latch)", ha="center", va="center", fontsize=8.7, fontweight="bold", color=OI["orange"], zorder=6)

# L4: Business Predicate
rbox(ax, 6.72, 0.45, 1.68, 1.35, fc="white", ec=OI["purple"], lw=1.05, r=0.09, zorder=3)
ax.text(7.56, 1.64, "Business Predicate", ha="center", va="center", fontsize=9.4, fontweight="bold", color=OI["purple"], zorder=5)
rbox(ax, 6.84, 1.13, 1.44, 0.33, fc=OI["purple_bg"], ec=OI["purple"], lw=0.85, r=0.05, zorder=5)
ax.text(7.56, 1.295, r"Fixed $\mathrm{ALL}/\mathrm{ANY}$", ha="center", va="center", fontsize=9.0, fontweight="bold", color=OI["purple"], zorder=6)
ax.text(7.56, 0.90, r"$\sum \alpha_j \leq \alpha_B$", ha="center", va="center", fontsize=9.2, color=OI["black"], zorder=5)
ax.text(7.56, 0.62, "Logs ever-fav. bit", ha="center", va="center", fontsize=8.8, color=OI["slate"], zorder=5)

# =====================================================================
# STRICT ORTHOGONAL ROUTING ARROWS
# =====================================================================
# Intra-layer horizontal
ortho_arrow(ax, [(2.08, 3.77), (2.30, 3.77)], color=OI["slate"], lw=1.25)
ortho_arrow(ax, [(4.24, 3.77), (4.46, 3.77)], color=OI["blue"], lw=1.30)

ortho_arrow(ax, [(2.08, 1.12), (2.30, 1.12)], color=OI["slate"], lw=1.25)
ortho_arrow(ax, [(4.24, 1.12), (4.46, 1.12)], color=OI["green"], lw=1.25)
ortho_arrow(ax, [(6.54, 1.12), (6.72, 1.12)], color=OI["purple"], lw=1.25)

# Inter-layer vertical (strictly orthogonal across mid_y)
ortho_arrow(ax, [(1.14, 2.88), (1.14, 1.80)], color=OI["orange"], lw=1.25, ls="--")
ax.text(1.22, 2.53, r"Emits $Z_t$", ha="left", va="center", fontsize=8.8, fontweight="bold", color=OI["orange"],
        bbox=dict(fc="white", ec="none", pad=1.0), zorder=7)

ortho_arrow(ax, [(3.27, 2.88), (3.27, 1.80)], color=OI["orange"], lw=1.25, ls="--")
ax.text(3.18, 2.48, "Omission &\nbreach flags", ha="right", va="center", fontsize=8.6, fontweight="bold", color=OI["orange"],
        bbox=dict(fc="white", ec="none", pad=1.0), zorder=7)

ortho_arrow(ax, [(5.50, 1.80), (5.50, 2.88)], color=OI["blue"], lw=1.30)
ax.text(5.59, 2.48, "Admitted\n" + r"$I_t, J_t, c_t$", ha="left", va="center", fontsize=8.8, fontweight="bold", color=OI["blue"],
        bbox=dict(fc="white", ec="none", pad=1.0), zorder=7)

ortho_arrow(ax, [(7.56, 2.88), (7.56, 1.80)], color=OI["blue"], lw=1.30)
ax.text(7.65, 2.48, "Certifies\n" + r"$\alpha_++\eta_{\mathcal{C}}$", ha="left", va="center", fontsize=8.8, fontweight="bold", color=OI["blue"],
        bbox=dict(fc="white", ec="none", pad=1.0), zorder=7)

qk.export_figure(
    fig, OUT, "fig1", overleaf_pdf=OVERLEAF_PDF, source_csvs=[FIG2_CSV],
    preset="ieee_journal", dpi=300,
    notes="V4 Graphic-Rich Domain-Glyph Two-Layer Assurance-Contract Architecture: enlarged >=8.5pt printed fonts, purged Frozen -> Fixed, zero collisions.",
)
print("Generated V4 02_J37 fig1")
