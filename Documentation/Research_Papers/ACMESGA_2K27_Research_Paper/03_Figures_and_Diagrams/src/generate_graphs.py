#!/usr/bin/env python3
"""
AUSS — ACMESGA 2K27 Publication-Quality Graphs & Pie Charts Generator
Creates 9 high-resolution (300 DPI PNG + Vector SVG + PDF) analytical figures.
Every figure explicitly carries its data origin tag:
  [Calculated] / [Estimated] / [Simulated] / [Verified BOM Estimate]
Styled cleanly for Springer LNCS single-column print width (122 mm text block).
"""
import csv
import json
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

ROOT = "/Users/saptarshimajumder/Desktop/AUSS/ACMESGA_2K27_Research_Paper"
DATA = os.path.join(ROOT, "04_Mathematical_Models_and_Data", "data")
OUT = os.path.join(ROOT, "03_Figures_and_Diagrams")
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(ROOT, "04_Mathematical_Models_and_Data", "auss_acmesga_verified_results.json")) as f:
    RES = json.load(f)

# Publication aesthetic (colorblind-safe Okabe-Ito inspired palette)
NAVY = "#1B365D"
BLUE = "#2B6CB0"
TEAL = "#0D9488"
AMBER = "#D97706"
CRIMSON = "#B91C1C"
PURPLE = "#6D28D9"
SLATE = "#475569"
GRAY = "#94A3B8"
LIGHT = "#F1F5F9"
GREEN = "#15803D"

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 8.2,
    "axes.titlesize": 8.8,
    "axes.titleweight": "bold",
    "axes.labelsize": 8.0,
    "axes.labelcolor": "#1E293B",
    "xtick.labelsize": 7.4,
    "ytick.labelsize": 7.4,
    "legend.fontsize": 7.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#475569",
    "axes.linewidth": 0.7,
    "grid.color": "#CBD5E1",
    "grid.linestyle": "--",
    "grid.linewidth": 0.45,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})

def save_fig(fig, stem):
    fig.savefig(os.path.join(OUT, f"{stem}.png"), dpi=300)
    fig.savefig(os.path.join(OUT, f"{stem}.svg"))
    fig.savefig(os.path.join(OUT, f"{stem}.pdf"))
    plt.close(fig)
    print(f"Saved {stem} (.png/.svg/.pdf)")

# ---------------------------------------------------------------------------
# Propulsion bounding models helper (exact match to Rev 8.0)
# ---------------------------------------------------------------------------
RHO_SW = 1025.0
T_FWD = 5.25 * 9.80665
P_FULL = 390.0
C45 = math.cos(math.radians(45.0))
def p_prop_mom(v, cda):
    FD = 0.5 * RHO_SW * cda * v**2
    Tp = FD / (4 * C45)
    return 4 * P_FULL * (Tp / T_FWD) ** 1.5
def p_prop_ce(v, cda):
    FD = 0.5 * RHO_SW * cda * v**2
    Tp = FD / (4 * C45)
    return 4 * P_FULL * (Tp / T_FWD)

# ---------------------------------------------------------------------------
# FIG 09: Subsystem Power Consumption Breakdown [Estimated]
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.4, 3.1))
groups = ["Autopilot &\nCompanion\n(Pixhawk, RPi4,\nFathom-X, Nav)", "Payload\n(FLS, SSS,\nModem, Cam,\n2x LEDs)", "AI & Edge\nCompute\n(Jetson, Teensy,\nGbE Switch)", "Comms &\nVBE\n(RockBLOCK\nidle, VBE avg)"]
sc_ab = [14.80 + 16.28 + 0.06, 1.25 + 3.00, 2.25, 0.0]         # 37.64 W (ScA/B idle, no Jetson/sonar)
core_vals = [34.14, 0.0, 14.25, 1.25]                           # 49.64 W (Core Hotel)
full_vals = [34.14, 26.25, 14.25, 1.25]                         # 75.89 W (Full Hotel)
x = np.arange(len(groups))
w = 0.25
b1 = ax.bar(x - w, sc_ab, w, color=TEAL, label="Sc A/B Idle (No Jetson/Sonar): 37.64 W")
b2 = ax.bar(x, core_vals, w, color=BLUE, label="Core Hotel (No Payload): 49.64 W")
b3 = ax.bar(x + w, full_vals, w, color=NAVY, label="Full Rev 8.0 / Sc C Hotel: 75.89 W")
for bars in (b1, b2, b3):
    for bar in bars:
        h = bar.get_height()
        if h > 0.2:
            ax.text(bar.get_x() + bar.get_width()/2, h + 0.6, f"{h:.1f}", ha="center", va="bottom", fontsize=6.4, color="#1E293B")
ax.set_xticks(x)
ax.set_xticklabels(groups)
ax.set_ylabel("Electrical Power Draw (W)")
ax.set_ylim(0, 41)
ax.grid(axis="y")
ax.legend(frameon=True, facecolor="white", edgecolor="#CBD5E1", loc="upper right")
ax.set_title("AUSS Hotel Power Consumption by Subsystem Group [Estimated — No Propulsion]")
save_fig(fig, "fig09_power_consumption_bar")

# ---------------------------------------------------------------------------
# FIG 10: Pressure-Hull Collapse & Yield vs Wall Thickness [Calculated]
# ---------------------------------------------------------------------------
rows = list(csv.DictReader(open(os.path.join(DATA, "hull_thickness_sweep.csv"))))
t_mm = np.array([float(r["t_mm"]) for r in rows])
pwt4 = np.array([float(r["P_WT_Do_400_MPa"]) for r in rows])
pwt5 = np.array([float(r["P_WT_Do_500_MPa"]) for r in rows])
ptim = np.array([float(r["P_Tim_400_MPa"]) for r in rows])
pkd5 = np.array([float(r["P_KD50_400_MPa"]) for r in rows])
plng = np.array([float(r["P_long_MPa"]) for r in rows])
pyld = np.array([float(r["P_yield_MPa"]) for r in rows])

fig, ax = plt.subplots(figsize=(6.4, 3.35))
ax.plot(t_mm, pyld, color=SLATE, ls=":", lw=1.4, label="Thin-wall yield limit ($\\sigma_y = 276$ MPa)")
ax.plot(t_mm, pwt4, color=NAVY, lw=1.6, label="Windenburg–Trilling ($D_o$, $L=400$ mm, Opt. A)")
ax.plot(t_mm, pwt5, color=BLUE, lw=1.4, ls="--", label="Windenburg–Trilling ($D_o$, $L=500$ mm, Opt. B)")
ax.plot(t_mm, ptim, color=TEAL, lw=1.3, label="Timoshenko mode-$n$ ($L=400$ mm)")
ax.plot(t_mm, pkd5, color=AMBER, lw=1.5, label="0.50$\\times$ Knockdown buckling ($L=400$ mm)")
ax.plot(t_mm, plng, color=PURPLE, lw=1.1, ls="-.", label="Infinite-length cylinder lower bound")
ax.axhline(1.005, color=GREEN, lw=0.9, ls="--")
ax.text(2.95, 0.72, "100 m design (1.01 MPa)", fontsize=6.1, color=GREEN, bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
ax.axhline(1.508, color=CRIMSON, lw=0.9, ls="--")
ax.text(2.95, 1.78, "150 m proof (1.51 MPa)", fontsize=6.1, color=CRIMSON, bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
ax.axvline(0.656, color=CRIMSON, lw=0.8, ls=":")
ax.annotate("Yield-only $t_{min}=0.66$ mm\n($P_{WT}=0.12$ MPa — collapses!)",
            xy=(0.66, 0.12), xytext=(1.35, 0.23),
            arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=0.8), fontsize=6.3, color=CRIMSON,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=CRIMSON, lw=0.5))
ax.axvline(5.0, color=NAVY, lw=0.9, ls=":")
ax.text(4.88, 41.0, "Design\n$t=5.0$ mm", fontsize=6.3, color=NAVY, fontweight="bold", ha="right", va="top",
        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=NAVY, lw=0.45, alpha=0.92))
ax.set_yscale("log")
ax.set_xlim(0.5, 8.0)
ax.set_ylim(0.05, 60)
ax.set_xlabel("Hull Wall Thickness $t$ (mm)  [Al 6061-T6, ID = 120 mm]")
ax.set_ylabel("Critical External Pressure (MPa, log scale)")
ax.grid(True, which="both", alpha=0.55)
ax.legend(loc="lower right", ncol=1, fontsize=6.2, frameon=True, facecolor="white", edgecolor="#CBD5E1")
ax.set_title("Pressure-Hull Elastic Buckling vs. Yield Pressure [Calculated — Analytical]")
save_fig(fig, "fig10_hull_buckling_comparison")

# ---------------------------------------------------------------------------
# FIG 11: Battery Capacity vs Estimated Operating Endurance [Calculated]
# ---------------------------------------------------------------------------
enom = np.linspace(150, 2200, 120)
euse = 0.80 * enom
P_core = 49.64
P_full = 75.89
P_surv_mom = P_full + p_prop_mom(0.5, 0.04)     # 86.19 W
P_surv_ce = P_full + p_prop_ce(0.5, 0.04)       # 130.79 W
P_trans_ce = P_full + p_prop_ce(1.0, 0.04)      # 295.50 W

fig, ax = plt.subplots(figsize=(6.4, 3.25))
ax.plot(enom, euse / P_core, color=TEAL, lw=1.5, label=f"Core hotel only ({P_core:.1f} W)")
ax.plot(enom, euse / P_full, color=NAVY, lw=1.6, label=f"Full hotel, zero thrust ({P_full:.1f} W)")
ax.plot(enom, euse / P_surv_mom, color=BLUE, lw=1.5, ls="--", label=f"Survey 0.5 m/s, mom. ({P_surv_mom:.1f} W)")
ax.plot(enom, euse / P_surv_ce, color=AMBER, lw=1.6, label=f"Survey 0.5 m/s, const-eff ({P_surv_ce:.1f} W)")
ax.plot(enom, euse / P_trans_ce, color=CRIMSON, lw=1.4, ls="-.", label=f"Transit 1.0 m/s, const-eff ({P_trans_ce:.1f} W)")
ax.axhline(18.0, color="#334155", lw=0.9, ls="--")
ax.text(170, 18.5, "Target endurance: 18 h (needs 1,708 Wh nom. hotel-only)", fontsize=6.4, color="#334155")

for lbl, wh, col in [("4S4P\n(202)", 201.6, CRIMSON), ("4S6P\n(302)", 302.4, PURPLE), ("4S10P\n(504 Wh)", 504.0, NAVY), ("18-h Full\n(1708 Wh)", 1707.5, GREEN)]:
    ax.axvline(wh, color=col, lw=0.7, ls=":", alpha=0.8)
    ax.text(wh + 18, 1.3 if wh < 1000 else 1.5, lbl, fontsize=6.0, color=col, rotation=0)

ax.set_xlim(150, 2200)
ax.set_ylim(0, 24)
ax.set_xlabel("Nominal Battery Pack Energy (Wh)  [Usable = 80% DoD]")
ax.set_ylabel("Estimated Operating Endurance (hours)")
ax.grid(True)
ax.legend(loc="upper left", fontsize=6.4, frameon=True, facecolor="white", edgecolor="#CBD5E1")
ax.set_title("Battery Capacity vs. Estimated Endurance (Samsung 35E Packs) [Calculated]")
save_fig(fig, "fig11_battery_vs_endurance")

# ---------------------------------------------------------------------------
# FIG 12: Operating Scenarios — Power & Endurance Dual Panel [Calculated]
# ---------------------------------------------------------------------------
sc_names = ["Sc A/B\nIdle", "Core\nHotel", "Rev C\nPool", "Full\nHotel", "Survey 0.5\n(mom.)", "Survey 0.5\n(const-eff)", "Transit 1.0\n(mom.)", "Transit 1.0\n(const-eff)"]
P_h = np.array([37.64, 49.64, 55.64, 75.89, 75.89, 75.89, 75.89, 75.89])
P_p = np.array([0.0, 0.0, 0.0, 0.0, p_prop_mom(0.5, 0.04), p_prop_ce(0.5, 0.04), p_prop_mom(1.0, 0.04), p_prop_ce(1.0, 0.04)])
P_t = P_h + P_p
t_10p = 403.2 / P_t
t_6p = 241.92 / P_t

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 3.05))
xi = np.arange(len(sc_names))
ax1.bar(xi, P_h, width=0.62, color=NAVY, label="Hotel Load (W)")
ax1.bar(xi, P_p, width=0.62, bottom=P_h, color=AMBER, label="Propulsion ($C_DA=0.04$ m$^2$)")
for i, tot in enumerate(P_t):
    ax1.text(i, tot + 5, f"{tot:.0f}", ha="center", va="bottom", fontsize=5.8)
ax1.set_xticks(xi)
ax1.set_xticklabels(sc_names, rotation=32, ha="right", fontsize=6.2)
ax1.set_ylabel("Total Power Draw (W)")
ax1.set_ylim(0, 345)
ax1.grid(axis="y")
ax1.legend(loc="upper left", fontsize=6.2, frameon=True, facecolor="white")
ax1.set_title("(a) Power by Scenario [Estimated/Calc.]")

w2 = 0.36
ax2.bar(xi - w2/2, t_10p, w2, color=TEAL, label="4S10P (403.2 Wh use)")
ax2.bar(xi + w2/2, t_6p, w2, color=BLUE, label="4S6P (241.9 Wh use)")
for i, val in enumerate(t_10p):
    ax2.text(i - w2/2, val + 0.18, f"{val:.1f}", ha="center", va="bottom", fontsize=5.4, color=TEAL)
ax2.set_xticks(xi)
ax2.set_xticklabels(sc_names, rotation=32, ha="right", fontsize=6.2)
ax2.set_ylabel("Endurance to 20% Reserve (h)")
ax2.set_ylim(0, 12.6)
ax2.grid(axis="y")
ax2.legend(loc="upper right", fontsize=6.2, frameon=True, facecolor="white")
ax2.set_title("(b) Endurance on 4S10P vs. 4S6P [Calc.]")
fig.suptitle("AUSS Operating Scenarios: Load Demand and Estimated Mission Endurance", fontsize=9.0, fontweight="bold", y=1.02)
plt.tight_layout()
save_fig(fig, "fig12_operating_scenarios")

# ---------------------------------------------------------------------------
# FIG 13: Pressure-Hull Length Sensitivity (Option A vs Option B) [Calculated]
# ---------------------------------------------------------------------------
lrows = list(csv.DictReader(open(os.path.join(DATA, "hull_length_sensitivity.csv"))))
L_mm = np.array([float(r["L_mm"]) for r in lrows])
kd4 = np.array([float(r["P_KD50_t4_MPa"]) for r in lrows])
kd5 = np.array([float(r["P_KD50_t5_MPa"]) for r in lrows])
kd6 = np.array([float(r["P_KD50_t6_MPa"]) for r in lrows])
wt5 = np.array([float(r["P_WT_t5_MPa"]) for r in lrows])

fig, ax = plt.subplots(figsize=(6.4, 3.1))
ax.plot(L_mm, wt5, color=NAVY, ls="--", lw=1.4, label="Ideal W–T ($D_o$, $t=5$ mm)")
ax.plot(L_mm, kd6, color=TEAL, lw=1.5, label="0.50$\\times$ KD buckling ($t=6$ mm)")
ax.plot(L_mm, kd5, color=BLUE, lw=1.7, label="0.50$\\times$ KD buckling ($t=5$ mm, baseline)")
ax.plot(L_mm, kd4, color=AMBER, lw=1.4, label="0.50$\\times$ KD buckling ($t=4$ mm)")
ax.axhline(3.016, color=GREEN, lw=0.9, ls=":")
ax.text(255, 3.3, "SF = 3 @ 100 m (3.02 MPa)", fontsize=6.4, color=GREEN)
ax.axhline(1.508, color=CRIMSON, lw=0.9, ls=":")
ax.text(255, 1.75, "150 m proof (1.51 MPa)", fontsize=6.4, color=CRIMSON)
ax.axvline(400, color=NAVY, lw=0.85, ls="-.")
ax.scatter([400], [8.20], color=NAVY, s=28, zorder=5)
ax.annotate("Option A (400 mm)\n8.20 MPa (SF=8.15)", xy=(400, 8.20), xytext=(305, 11.4),
            arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.7), fontsize=6.2, color=NAVY)
ax.axvline(500, color=PURPLE, lw=0.85, ls="-.")
ax.scatter([500], [6.44], color=PURPLE, s=28, zorder=5)
ax.annotate("Option B (500 mm)\n6.44 MPa (SF=6.40)", xy=(500, 6.44), xytext=(528, 9.6),
            arrowprops=dict(arrowstyle="->", color=PURPLE, lw=0.7), fontsize=6.2, color=PURPLE)
ax.set_xlim(250, 700)
ax.set_ylim(0, 26)
ax.set_xlabel("Unsupported Clear Hull Length $L_{clear}$ (mm)  [Al 6061-T6, ID = 120 mm]")
ax.set_ylabel("Critical Buckling Pressure (MPa)")
ax.grid(True)
ax.legend(loc="upper right", fontsize=6.4, frameon=True, facecolor="white", edgecolor="#CBD5E1")
ax.set_title("Pressure-Hull Length & Wall-Thickness Sensitivity [Calculated — Analytical]")
save_fig(fig, "fig13_hull_length_sensitivity")

# ---------------------------------------------------------------------------
# FIG 14: Dual Panel — Acoustics (TL/SNR) & EKF Dead-Reckoning Drift
# ---------------------------------------------------------------------------
arows = list(csv.DictReader(open(os.path.join(DATA, "sonar_tl_snr.csv"))))
rng = np.array([float(r["range_m"]) for r in arows])
se115 = np.array([float(r["SE_115_FOM90_dB"]) for r in arows])
se750 = np.array([float(r["SE_750_FOM90_dB"]) for r in arows])
se1200 = np.array([float(r["SE_1200_FOM90_dB"]) for r in arows])

drows = list(csv.DictReader(open(os.path.join(DATA, "ekf_dr_drift.csv"))))
dm = np.array([float(r["d_m"]) for r in drows])
rw = np.array([float(r["rw_only_m"]) for r in drows])
opt = np.array([float(r["opt"]) for r in drows])
med = np.array([float(r["medwin"]) for r in drows])
nom = np.array([float(r["nom"]) for r in drows])
pes = np.array([float(r["pess"]) for r in drows])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 3.05))
ax1.plot(rng, se115, color=NAVY, lw=1.6, label="115 kHz (Ping2, $\\alpha=44.7$ dB/km)")
ax1.plot(rng, se750, color=TEAL, lw=1.6, label="750 kHz (FLS, $\\alpha=235.7$ dB/km)")
ax1.plot(rng, se1200, color=AMBER, lw=1.6, label="1200 kHz (FLS, $\\alpha=406.5$ dB/km)")
ax1.axhline(0.0, color=CRIMSON, lw=0.9, ls="--")
ax1.text(4.5, -5.0, "Detection threshold (SE = 0 dB)", fontsize=5.8, color=CRIMSON, va="top",
         bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
ax1.set_xlim(2, 120)
ax1.set_ylim(-50, 75)
ax1.set_xlabel("One-Way Target Range $r$ (m)")
ax1.set_ylabel("Signal Excess, FOM − 2·TL (dB)")
ax1.grid(True)
ax1.legend(loc="upper right", fontsize=5.9, frameon=True, facecolor="white")
ax1.set_title("(a) Sonar Signal Excess, FOM = 90 dB [Calc.]")

ax2.plot(dm, pes, color=CRIMSON, lw=1.5, label="$\\epsilon_s=5\\%,\\,\\sigma_\\psi=5^\\circ$ (60.3 m)")
ax2.plot(dm, nom, color=AMBER, lw=1.5, label="$\\epsilon_s=5\\%,\\,\\sigma_\\psi=3^\\circ$ (43.5 m)")
ax2.plot(dm, med, color=BLUE, lw=1.5, label="$\\epsilon_s=2.3\\%,\\,\\sigma_\\psi=3^\\circ$ (34.4 m)")
ax2.plot(dm, opt, color=TEAL, lw=1.5, label="$\\epsilon_s=1\\%,\\,\\sigma_\\psi=1^\\circ$ (12.2 m)")
ax2.plot(dm, rw, color=SLATE, lw=1.2, ls=":", label="Random walk only (2.0 m)")
ax2.set_xlim(0, 600)
ax2.set_ylim(0, 65)
ax2.set_xlabel("Submerged Transect Distance (m) [$u=0.5$ m/s]")
ax2.set_ylabel("Horizontal RMS Error (m)")
ax2.grid(True)
ax2.legend(loc="upper left", fontsize=5.8, frameon=True, facecolor="white")
ax2.set_title("(b) EKF Velocity-Only Drift [Simulated/Calc.]")
fig.suptitle("Acoustic Detection Margin and Uncorrected Dead-Reckoning Drift", fontsize=9.0, fontweight="bold", y=1.02)
plt.tight_layout()
save_fig(fig, "fig14_acoustics_and_dr_drift")

# ---------------------------------------------------------------------------
# FIG 15: Pie/Donut Chart — Hotel Power Distribution (75.89 W) [Estimated]
# ---------------------------------------------------------------------------
p_items = [
    ("Pixhawk 6C + Ports", 14.80, NAVY),
    ("RPi 4 BlueOS", 16.28, BLUE),
    ("Jetson Orin Nano 8 GB", 12.00, TEAL),
    ("Side-Scan Sonar (TBD)", 10.00, AMBER),
    ("2× Lumen LEDs (30%)", 9.00, "#EAB308"),
    ("FLS Sonar (TBD)", 5.00, "#EA580C"),
    ("Fathom-X + Modem", 3.50, PURPLE),
    ("Teensy/GbE/Sens./Cam/VBE", 5.31, SLATE),
]
vals = [v for _, v, _ in p_items]
lbls = [f"{k}\n{v:.2f} W ({v/sum(vals)*100:.1f}%)" for k, v, _ in p_items]
cols = [c for _, _, c in p_items]
fig, ax = plt.subplots(figsize=(5.6, 3.3))
wedges, texts = ax.pie(vals, colors=cols, startangle=140, wedgeprops=dict(width=0.52, edgecolor="white", linewidth=1.2))
ax.legend(wedges, lbls, title="Subsystem Load (Total = 75.89 W)", title_fontsize=7.2, loc="center left", bbox_to_anchor=(0.95, 0.5), fontsize=6.5, frameon=False)
ax.text(0, 0, "75.89 W\nFull Hotel\n[Estimated]", ha="center", va="center", fontsize=7.6, fontweight="bold", color=NAVY)
ax.set_title("AUSS Full-Architecture Hotel Power Distribution [Estimated — Scenario C]", pad=6)
save_fig(fig, "fig15_pie_power_distribution")

# ---------------------------------------------------------------------------
# FIG 16: Pie/Donut Chart — Dry Mass Distribution (16.27 kg) [Calc./Est.]
# ---------------------------------------------------------------------------
m_raw = RES["mass_items"]
m_items = [
    ("Al 6061-T6 Hull + End-Caps", 2.354 + 2.296, NAVY),
    ("ASA Fairing, Couplers & Pylons", 3.100, BLUE),
    ("4S10P Battery + BMS + Cradle", 2.150, AMBER),
    ("6× Blue Robotics T200 (wet)", 2.060, TEAL),
    ("Electronics (Jetson/Pi4/PCBs/ESCs)", 1.550, PURPLE),
    ("Sensors, Lights & Cables", 0.950, "#0284C7"),
    ("SATCOM Mast + GRP Radome", 0.720, CRIMSON),
    ("Tie-Rods, Rails & Hardware", 0.440 + 0.650, SLATE),
]
m_vals = [v for _, v, _ in m_items]
m_tot = sum(m_vals)
m_lbls = [f"{k}\n{v:.2f} kg ({v/m_tot*100:.1f}%)" for k, v, _ in m_items]
m_cols = [c for _, _, c in m_items]
fig, ax = plt.subplots(figsize=(5.7, 3.3))
wedges, _ = ax.pie(m_vals, colors=m_cols, startangle=140, wedgeprops=dict(width=0.52, edgecolor="white", linewidth=1.2))
ax.legend(wedges, m_lbls, title=f"Dry Mass (Total = {m_tot:.2f} kg)", title_fontsize=7.2, loc="center left", bbox_to_anchor=(0.95, 0.5), fontsize=6.4, frameon=False)
ax.text(0, 0, f"{m_tot:.2f} kg\nDry Mass\n[R3.2 Audit]", ha="center", va="center", fontsize=7.6, fontweight="bold", color=NAVY)
ax.set_title("AUSS Dry Mass Distribution by Subsystem [Calculated / Estimated — Rev R3.2]", pad=6)
save_fig(fig, "fig16_pie_mass_distribution")

# ---------------------------------------------------------------------------
# FIG 17: Pie/Donut Chart — Rev C Green Essential BOM Cost [Verified BOM]
# ---------------------------------------------------------------------------
cat_map = {
    "Primary computing and AI hardware": "AI & Primary Computing",
    "Auxiliary microcontrollers": "AI & Primary Computing",
    "Flight controller and supporting hardware": "Autopilot (Pixhawk 6C)",
    "Thrusters and ESCs": "Propulsion (6× Thrusters/ESCs)",
    "Batteries and BMS": "Battery, BMS & Power Dist.",
    "Power distribution and protection": "Battery, BMS & Power Dist.",
    "DC-DC converters and voltage regulation": "Battery, BMS & Power Dist.",
    "Pressure hull and structural components": "Hull, Caps, 3DP & Hardware",
    "End caps and sealing components": "Hull, Caps, 3DP & Hardware",
    "3D printing materials and required structural parts": "Hull, Caps, 3DP & Hardware",
    "O-rings, fasteners and mounting hardware": "Hull, Caps, 3DP & Hardware",
    "Internal electronics mounting structure": "Hull, Caps, 3DP & Hardware",
    "Essential manufacturing and assembly consumables": "Hull, Caps, 3DP & Hardware",
    "Cable penetrators and waterproof connectors": "Penetrators, Wiring & Thermal",
    "Electrical wiring and connectors": "Penetrators, Wiring & Thermal",
    "Thermal management": "Penetrators, Wiring & Thermal",
    "Ethernet and communication hardware": "Comms, Sensors & Camera",
    "Navigation sensors": "Comms, Sensors & Camera",
    "Cameras and lighting": "Comms, Sensors & Camera",
    "Battery charging and necessary testing accessories": "Charging & Test Equipment",
    "Custom PCB fabrication": "Custom 4-Layer PCBs",
    "PCB electronic components and assembly": "Custom 4-Layer PCBs",
}
grouped_cost = {}
for row in RES["revc_green_cost_breakdown"]:
    g = cat_map.get(row["category"], row["category"])
    grouped_cost[g] = grouped_cost.get(g, 0.0) + row["total_INR"]

c_order = sorted(grouped_cost.items(), key=lambda x: -x[1])
c_cols = [NAVY, BLUE, TEAL, AMBER, PURPLE, "#0284C7", CRIMSON, SLATE, "#059669"]
c_vals = [v for _, v in c_order]
c_tot = sum(c_vals)
c_lbls = [f"{k}\n₹{v:,.0f} ({v/c_tot*100:.1f}%)" for k, v in c_order]
fig, ax = plt.subplots(figsize=(5.9, 3.35))
wedges, _ = ax.pie(c_vals, colors=c_cols[:len(c_vals)], startangle=140, wedgeprops=dict(width=0.52, edgecolor="white", linewidth=1.2))
ax.legend(wedges, c_lbls, title=f"Rev C Pre-Cont. (₹{c_tot:,.0f})", title_fontsize=7.2, loc="center left", bbox_to_anchor=(0.95, 0.5), fontsize=6.4, frameon=False)
ax.text(0, 0, "₹3.57 L\nBase Cash\n[95 Items]", ha="center", va="center", fontsize=7.6, fontweight="bold", color=NAVY)
ax.set_title("AUSS Rev C Essential Hardware Cost Allocation [Verified BOM Estimate]", pad=6)
save_fig(fig, "fig17_pie_cost_allocation")

print("ALL 9 QUANTITATIVE FIGURES COMPLETE.")
