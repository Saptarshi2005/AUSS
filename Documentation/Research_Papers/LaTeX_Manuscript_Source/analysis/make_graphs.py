#!/usr/bin/env python3
"""Publication graphs for the AUSS manuscript (all ANALYTICAL or COMPUTATIONAL;
no experimental data).  Reads data/*.csv and results.json written by
auss_analysis.py.  Outputs PDF + SVG (vector) and PNG (300 dpi, for DOCX)."""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "data")
OUT = os.path.join(HERE, "..", "figures", "graphs"); os.makedirs(OUT, exist_ok=True)
R = json.load(open(os.path.join(HERE, "results.json")))

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["STIXGeneral", "Times New Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8,
    "legend.fontsize": 6.5, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.6, "lines.linewidth": 1.1, "grid.linewidth": 0.3,
    "grid.alpha": 0.5, "axes.grid": True, "legend.frameon": True, "legend.framealpha": 0.9,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02})
W1 = 3.45   # IEEE single-column width, inch
C = ["#1f3b73", "#c0392b", "#1e8449", "#d68910", "#6c3483", "#5d6d7e"]

def load(name):
    with open(os.path.join(D, name)) as f:
        hdr = f.readline().strip().split(",")
    return hdr, np.loadtxt(os.path.join(D, name), delimiter=",", skiprows=1)

def save(fig, name):
    for ext in ("pdf", "svg"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"))
    fig.savefig(os.path.join(OUT, f"{name}.png"), dpi=300)
    plt.close(fig)

def tag(ax, s):
    return
    ax.text(0.99, 0.02, s, transform=ax.transAxes, ha="right", va="bottom", fontsize=6,
            style="italic", color="#555", bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.5))

# G1 hull: pressure vs depth and collapse pressure vs wall thickness ---------------
fig, (a, b) = plt.subplots(1, 2, figsize=(W1*2.0, 2.15))
h, d = load("pressure_vs_depth.csv")
a.plot(d[:, 0], d[:, 1], color=C[0], label=r"$p_g=\rho_{sw} g z$")
for zz, lab, col in ((100, "design 100 m", C[1]), (150, "proof 150 m", C[3])):
    a.axvline(zz, ls="--", color=col, lw=0.8)
    a.text(zz+2, 0.15, lab, rotation=90, fontsize=6.5, color=col)
a.axvline(5, ls=":", color=C[2], lw=0.8); a.text(7, 0.55, "patrol 5 m", rotation=90, fontsize=6.5, color=C[2])
a.set_xlabel("Depth $z$ (m)"); a.set_ylabel("Gauge pressure (MPa)")
a.set_xlim(0, 160); a.set_ylim(0, 1.7); a.legend(loc="upper left"); a.set_title("(a) Hydrostatic load [analytical]")
tag(a, "analytical")
h, s = load("hull_thickness_sweep.csv")
b.semilogy(s[:, 0], s[:, 1], color=C[0], label="Buckling, W–T ($L$=400 mm)")
b.semilogy(s[:, 0], s[:, 2], color=C[0], ls="--", label="Buckling, long tube")
b.semilogy(s[:, 0], s[:, 3], color=C[2], label=r"Yield, $\sigma_y t/r_m$")
b.axhline(R["P_gauge_100m_MPa"], color=C[1], lw=0.8); b.text(5.6, 1.12, "design 1.01 MPa", fontsize=6.5, color=C[1])
b.axhline(3*R["P_gauge_100m_MPa"], color=C[1], lw=0.8, ls=":"); b.text(5.6, 3.4, "SF = 3 at design", fontsize=6.5, color=C[1])
b.axvline(5, color="k", lw=0.8, ls="-."); b.text(5.1, 0.015, "selected $t$=5 mm", fontsize=6.5)
b.axvline(0.65, color="#888", lw=0.8, ls="-."); b.text(0.75, 0.015, "0.65 mm (yield-only)", fontsize=6, color="#555")
b.set_xlabel("Wall thickness $t$ (mm)  [ID 120 mm, Al 6061-T6]"); b.set_ylabel("Collapse pressure (MPa)")
b.set_xlim(0.5, 8); b.set_ylim(0.01, 200); b.legend(loc="upper left", fontsize=5.8)
b.set_title("(b) Collapse modes vs wall thickness [analytical]");
fig.tight_layout(w_pad=1.2); save(fig, "g01_hull")

# G2 drag and propulsive power -----------------------------------------------------
h, dp = load("drag_power.csv")
fig, (a, b) = plt.subplots(1, 2, figsize=(W1*2.0, 2.15))
v = dp[:, 0]
for i, cda in enumerate([0.01, 0.02, 0.04, 0.10]):
    a.plot(v, dp[:, 1+3*i], color=C[i], label=f"$C_DA$ = {cda} m$^2$")
a.axhline(R["F_surge_currentlimited_N"], color="k", ls="--", lw=0.8)
a.text(0.05, R["F_surge_currentlimited_N"]+4, "surge thrust at 55 A limit", fontsize=6.3)
a.axhline(R["surge_thrust_mixed_N"], color="#888", ls=":", lw=0.8)
a.text(0.05, R["surge_thrust_mixed_N"]+4, "4×T200 at 45°, full throttle (16 V)", fontsize=6.3, color="#555")
a.set_xlim(0, 2); a.set_ylim(0, 170); a.set_xlabel("Surge velocity $u$ (m/s)"); a.set_ylabel("Drag $F_D$ (N)")
a.legend(loc="center right", fontsize=6); a.set_title("(a) Drag vs velocity [analytical]"); tag(a, "analytical, $C_DA$ parametric")
for i, cda in enumerate([0.02, 0.04, 0.10]):
    j = [0.01, 0.02, 0.04, 0.10].index(cda)
    b.fill_between(v, dp[:, 2+3*j], dp[:, 3+3*j], color=C[j], alpha=0.18, lw=0)
    b.plot(v, dp[:, 2+3*j], color=C[j], lw=0.9, ls="--")
    b.plot(v, dp[:, 3+3*j], color=C[j], lw=0.9, label=f"$C_DA$ = {cda} m$^2$")
b.axhline(R["P_avail_prop_W"], color="k", ls="--", lw=0.8); b.text(0.05, R["P_avail_prop_W"]*1.1, "available at 55 A, 16 V", fontsize=6.3)
b.set_yscale("log"); b.set_ylim(1, 3000); b.set_xlim(0, 2)
b.set_xlabel("Surge velocity $u$ (m/s)"); b.set_ylabel("Electrical propulsion power (W)")
b.legend(loc="lower right", fontsize=6); b.set_title("(b) Propulsion power band [analytical]")
tag(b, "")
fig.tight_layout(w_pad=1.2); save(fig, "g02_drag_power")

# G3 power budget and endurance ----------------------------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(W1*2.0, 2.45), gridspec_kw=dict(width_ratios=[1.15, 1]))
L = R["loads"]; names = [l["name"] for l in L]; W = [l["W"] for l in L]
grp = [l["group"] for l in L]; gcol = dict(autopilot=C[0], compute=C[2], comms=C[3], payload=C[1])
y = np.arange(len(L))[::-1]
a.barh(y, W, color=[gcol[g_] for g_ in grp], height=0.7)
a.set_yticks(y); a.set_yticklabels(names, fontsize=5.6); a.set_xlabel("Average power (W)")
for yy, ww in zip(y, W): a.text(ww+0.2, yy, f"{ww:.2f}" if ww < 1 else f"{ww:.1f}", va="center", fontsize=5.5)
a.set_xlim(0, 20.5)
from matplotlib.patches import Patch
a.legend(handles=[Patch(color=gcol[k], label=k) for k in gcol], fontsize=5.8, loc="lower right")
a.set_title(f"(a) Hotel loads (estimates): core {R['P_hotel_core_W']:.1f} W, full {R['P_hotel_full_W']:.1f} W")

h, e = load("endurance.csv")
b.plot(e[:, 0], e[:, 1], color=C[0], label="core hotel, 403 Wh usable")
b.plot(e[:, 0], e[:, 2], color=C[1], label="full surveillance, 403 Wh")
b.plot(e[:, 0], e[:, 3], color=C[1], ls="--", label="full surveillance, 806 Wh")
b.axhline(18, color="k", ls=":", lw=0.9); b.text(3, 18.4, "18 h target (master)", fontsize=6.3)
b.set_xlabel("Average propulsion power (W)"); b.set_ylabel("Endurance to 20 % SOC (h)")
b.set_xlim(0, 150); b.set_ylim(0, 20); b.legend(fontsize=6, loc="center right"); b.set_title("(b) Endurance vs propulsion demand [analytical]")
tag(b, "analytical")
fig.tight_layout(w_pad=1.0); save(fig, "g03_power_endurance")

# G4 VBE -----------------------------------------------------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(W1*2.0, 2.15))
dV = np.linspace(0, 1.0, 50)
a.plot(dV, R["dB_per_L_N"]*dV, color=C[0], label=r"$\Delta B=\rho_{sw} g\,\Delta V$")
a.axhline(R["dB_emerge_N"], color=C[1], ls="--", lw=0.8); a.text(0.42, R["dB_emerge_N"]+0.3, "mast + radome emergence (≈0.7 L)", fontsize=6, color=C[1], bbox=dict(fc="white", ec="none", pad=0.3))
a.axvspan(0.8, 1.0, color=C[3], alpha=0.15); a.text(0.81, 0.5, "reservoir\n0.8–1.0 L", fontsize=6, bbox=dict(fc="white", ec="none", pad=0.3))
a2 = a.twinx(); a2.grid(False)
zz = np.array([5, 25, 50, 100])
for i, Q in enumerate((50, 100, 200)):
    a2.plot([0, 1.0], [0, 1.0/(Q*1e-3)], color=C[2+i], lw=0.8, ls=":", label=f"fill time, Q={Q} mL/min")
a2.set_ylabel("Fill time (min)", fontsize=7); a2.set_ylim(0, 20); a2.tick_params(labelsize=6.5)
a.set_xlabel(r"Transferred oil volume $\Delta V$ (L)"); a.set_ylabel(r"Buoyancy change $\Delta B$ (N)")
a.set_ylim(0, 11); a.set_xlim(0, 1.0)
h1, l1 = a.get_legend_handles_labels(); h2, l2 = a2.get_legend_handles_labels()
a.legend(h1+h2, l1+l2, fontsize=5.6, loc="upper left", bbox_to_anchor=(0.0, 0.88)); a.set_title("(a) Buoyancy authority, fill time [analytical]")
tag(a, "analytical")
for i, Q in enumerate((50, 100, 200)):
    for z0, ls in ((5, "-"), (50, "--")):
        h, tr = load(f"ascent_z{z0}_Q{Q}.csv")
        b.plot(tr[:, 0], tr[:, 1], color=C[i], ls=ls, label=f"Q={Q} mL/min" if z0 == 5 else None)
b.axvline(120, color="k", lw=0.8, ls=":"); b.text(123, 30, "ASCENT_TIMEOUT\n120 s (G.10)", fontsize=6, bbox=dict(fc="white", ec="none", pad=0.3))
b.invert_yaxis(); b.set_xlabel("Time from pump start (s)"); b.set_ylabel("Depth (m)")
b.set_xlim(0, 330); b.legend(fontsize=6, loc="lower right"); b.set_title("(b) Ascent, solid 5 m / dashed 50 m [simulation]")
fig.tight_layout(w_pad=1.4); save(fig, "g04_vbe")

# G5 acoustics -----------------------------------------------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(W1*2.0, 2.15))
h, ab = load("absorption.csv")
a.loglog(ab[:, 0], ab[:, 1], color=C[0], label="Francois–Garrison (25 °C, 35 psu)")
a.loglog(ab[:, 0], ab[:, 2], color=C[5], ls="--", label="Thorp (reference)")
for f, lab in ((25, "modem\nband"), (115, "Ping2"), (750, "FLS\n750 kHz")):
    a.axvline(f, color=C[1], lw=0.6, ls=":"); a.text(f*1.08, 0.015, lab, fontsize=6, color=C[1])
a.set_xlabel("Frequency (kHz)"); a.set_ylabel(r"Absorption $\alpha$ (dB/km)")
a.set_xlim(1, 2000); a.set_ylim(0.01, 2000); a.legend(fontsize=6, loc="upper left"); a.set_title("(a) Seawater absorption [analytical]")
tag(a, "analytical")
h, tl = load("two_way_TL.csv")
for i, lab in enumerate(["25 kHz", "115 kHz (Ping2)", "750 kHz", "1.2 MHz"]):
    b.plot(tl[:, 0], tl[:, 1+i], color=C[i], label=lab)
for fom in (80, 100):
    b.axhline(fom, color="k", lw=0.6, ls=":"); b.text(205, fom+1.5, f"FOM = {fom} dB", fontsize=6)
b.set_xlabel("Range $r$ (m)"); b.set_ylabel(r"Two-way loss $2TL$ (dB)")
b.set_xlim(0, 300); b.set_ylim(0, 180); b.legend(fontsize=6, loc="lower right"); b.set_title("(b) Two-way transmission loss [analytical]")
fig.tight_layout(w_pad=1.2); save(fig, "g05_acoustics")

# G6 navigation drift and SBD reliability ---------------------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(W1*2.0, 2.15))
h, dr = load("dead_reckoning.csv")
labs = [r"$\epsilon_s$=1 %, $\sigma_\psi$=1°", r"$\epsilon_s$=2.3 %, $\sigma_\psi$=3°",
        r"$\epsilon_s$=5 %, $\sigma_\psi$=3°", r"$\epsilon_s$=5 %, $\sigma_\psi$=5°"]
for i in range(4):
    a.plot(dr[:, 1], dr[:, 2+i], color=C[i], label=labs[i])
a.axhline(1.0, color="k", lw=0.8, ls=":"); a.text(20, 2.0, "< 1 m target (DVL-era master)", fontsize=6)
a.set_xlabel("Distance travelled at 0.5 m/s (m)"); a.set_ylabel("Horizontal RMS error (m)")
a.set_xlim(0, 600); a.set_ylim(0, 65); a.legend(fontsize=6, loc="upper left"); a.set_title("(a) Dead-reckoning drift [Monte-Carlo]")
tag(a, "Monte-Carlo, 2000 runs, assumed errors")
h, sb = load("sbd_reliability.csv")
for i, (n, lab) in enumerate(((1, "N = 1"), (3, "N = 3"), (5, "N = 5 (v1 firmware)"), (6, "N = 6 (master, 12 min)"))):
    b.plot(sb[:, 0], sb[:, 1+i], color=C[i], label=lab)
b.axhline(0.95, color="k", lw=0.7, ls=":"); b.text(0.62, 0.90, "19/20 criterion", fontsize=6)
for n, col in ((5, C[2]), (6, C[3])):
    pm = R[f"p_min_95pct_N{n}"]; b.plot([pm, pm], [0, 0.95], color=col, lw=0.7, ls="--")
    b.text(pm+0.01, 0.15+0.1*(n-5), f"{pm:.3f}", fontsize=6, color=col)
b.set_xlabel("Per-session success probability $p$"); b.set_ylabel("P(delivered within N sessions)")
b.set_xlim(0, 1); b.set_ylim(0, 1.02); b.legend(fontsize=6, loc="lower right"); b.set_title("(b) SBD delivery within retry budget [analytical]")
fig.tight_layout(w_pad=1.2); save(fig, "g06_nav_sbd")

# G7 tornado sensitivity -----------------------------------------------------------
fig, a = plt.subplots(figsize=(W1, 1.55))
base = R["endurance_ref_h"]; S = R["sensitivity"]
labels = {"vv": "Cruise speed 0.3–1.0 m/s", "cda": r"$C_DA$ 0.02–0.08 m$^2$",
          "E": "Usable energy ±20 %", "Ph": "Hotel power ±20 %"}
order = sorted(S, key=lambda k: abs(S[k][1]-S[k][0]))
for i, k in enumerate(order):
    lo, hi = S[k]
    a.barh(i, hi-base, left=base, color=C[1] if hi < base else C[0], height=0.55)
    a.barh(i, lo-base, left=base, color=C[1] if lo < base else C[0], height=0.55)
    a.text(min(lo, hi)-0.05, i, f"{min(lo,hi):.2f}", ha="right", va="center", fontsize=6)
    a.text(max(lo, hi)+0.05, i, f"{max(lo,hi):.2f}", ha="left", va="center", fontsize=6)
a.axvline(base, color="k", lw=0.8)
a.set_yticks(range(len(order))); a.set_yticklabels([labels[k] for k in order], fontsize=6.5)
a.set_xlabel(f"Endurance to 20 % SOC (h); reference {base:.2f} h")
a.set_xlim(0.8, 5.0); tag(a, "analytical")
fig.tight_layout(); save(fig, "g07_tornado")
print("graphs written to", os.path.abspath(OUT))

# G8 depth control illustration and correlated SBD ------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(W1*2.0, 2.15))
h, dp = load("depth_pid.csv")
a.plot(dp[:, 0], dp[:, 1], color=C[0], label="PID + back-calculation anti-windup")
a.plot(dp[:, 0], dp[:, 2], color=C[1], ls="--", label="PID, no anti-windup")
a.plot(dp[:, 0], dp[:, 3], color=C[2], ls=":", label="PD only (deadband offset)")
a.axhline(5.0, color="k", lw=0.6)
a.invert_yaxis(); a.set_xlim(0, 60); a.set_xlabel("Time (s)"); a.set_ylabel("Depth (m)")
a.legend(fontsize=6, loc="upper right"); a.set_title("(a) 5-m depth step, 3 N residual buoyancy [simulation]")
h, gc = load("sbd_correlated.csv")
for i, pb in enumerate((0.4, 0.5, 0.6)):
    b.plot(gc[:, 0], gc[:, 1+i], color=C[i], label=f"mean $p$ = {pb}")
b.axhline(0.95, color="k", lw=0.7, ls=":"); b.text(0.62, 0.958, "19/20 criterion", fontsize=6)
b.set_xlabel(r"Session-state persistence $\lambda$ (0 = independent)"); b.set_ylabel("P(delivered within 6 sessions)")
b.set_xlim(0, 0.95); b.set_ylim(0.4, 1.01); b.legend(fontsize=6, loc="lower left")
b.set_title("(b) Correlated sessions, Gilbert–Elliott [analytical]")
fig.tight_layout(w_pad=1.2); save(fig, "g08_control_sbdcorr")
