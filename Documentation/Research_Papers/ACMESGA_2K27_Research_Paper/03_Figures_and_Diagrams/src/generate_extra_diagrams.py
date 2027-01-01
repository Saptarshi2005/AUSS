#!/usr/bin/env python3
"""
Generates 6 high-impact NEW schematics, bit-level protocol maps, FSM, PCB stack-up,
analytical curves, and stage-gate roadmap for the visually rich 10-page ACMESGA 2K27 paper:
  - fig20_rev_c_defect_visual_map
  - fig21_codec_and_typemask_diagram
  - fig22_thruster_xframe_and_oring
  - fig23_pcb_stackup_and_vbe_fsm
  - fig24_vbe_sbd_rf_analysis
  - fig25_roadmap_and_gates_flowchart
"""
import csv
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon, Arc, Wedge

OUT = "/Users/saptarshimajumder/Desktop/AUSS/ACMESGA_2K27_Research_Paper/03_Figures_and_Diagrams"
SRC_DATA = "/Users/saptarshimajumder/Desktop/AUSS/Paper/AUSS_LaTeX_Source_Project/analysis/data"
os.makedirs(OUT, exist_ok=True)

NAVY = "#1B365D"
BLUE = "#2563EB"
BLUE_BG = "#EFF6FF"
TEAL = "#0D9488"
TEAL_BG = "#F0FDFA"
AMBER = "#B45309"
AMBER_BG = "#FEF3C7"
CRIMSON = "#B91C1C"
CRIMSON_BG = "#FEE2E2"
GREEN = "#15803D"
GREEN_BG = "#DCFCE7"
PURPLE = "#6D28D9"
PURPLE_BG = "#F5F3FF"
SLATE = "#334155"
SLATE_BG = "#F1F5F9"
GRAY = "#64748B"

plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": "white"})

def save(fig, stem):
    fig.savefig(os.path.join(OUT, f"{stem}.png"), dpi=300, bbox_inches="tight", pad_inches=0.06)
    fig.savefig(os.path.join(OUT, f"{stem}.svg"), bbox_inches="tight", pad_inches=0.06)
    fig.savefig(os.path.join(OUT, f"{stem}.pdf"), bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print(f"Saved {stem}")

def rbox(ax, x, y, w, h, fc, ec, lw=1.0, ls="-", r=0.55, z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.1,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))

def arr(ax, x1, y1, x2, y2, col=SLATE, lw=0.9, ls="-", rad=0.0, both=False):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="<|-|>" if both else "-|>",
                                 mutation_scale=8, color=col, lw=lw, ls=ls,
                                 connectionstyle=f"arc3,rad={rad}", zorder=5))

# ===========================================================================
# FIG 20: Before vs. After Visual Audit (Concept Schematic -> Rev C Fixed)
# ===========================================================================
fig, ax = plt.subplots(figsize=(7.6, 2.75))
ax.set_xlim(0, 76); ax.set_ylim(0, 27.5); ax.axis("off")
ax.text(38, 25.9, "Pre-Fabrication Electrical Safety Audit: Key Concept Defects vs. Corrected Rev C Architecture",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=NAVY)

rows_audit = [
    ("Jetson Rail", "5.1 V / 5 A buck → side header\n(Undervoltage / carrier damage)", "J16 barrel (11.2–16.8 V) via\nTPS16630 4 A eFuse (OVP 18.65 V)"),
    ("Battery / BMS", "4S4P (32 A max) + XT60\n(Exceeds 60 A BMS / surge!)", "4S10P Samsung 35E (80 A cont.)\n+ XT90 + ≥60 A BMS + F1 Fuse"),
    ("Thrusters / ESC", "4 CW + 2 CCW · +5 V BEC intact\n(Yaw bias + rail contention)", "Balanced 3 CW + 3 CCW · X-Frame\n+5 V BEC red pin REMOVED (×6)"),
    ("Network / PCBs", "No GbE switch · PCBs omitted\n(Pi 4 orphaned; no Teensy iso.)", "5-port GbE (.2.1–.2.4) + PCB-01/02\nVUSB–VIN cut · Star GND"),
    ("Sensors / PM02", "2× Cam/BME/Leak/Reed; PM02\nbypassed; Bar30 unwired", "Deduplicated Qty 1 ea. · PM02 inline\nBar30→I²C2 (0x76) · BNO085→I²C7"),
]

# Column headers
rbox(ax, 1.0, 21.0, 12.2, 3.0, NAVY, NAVY, r=0.4)
ax.text(7.1, 22.5, "SUBSYSTEM", ha="center", va="center", fontsize=6.0, fontweight="bold", color="white")
rbox(ax, 14.0, 21.0, 27.5, 3.0, CRIMSON, CRIMSON, r=0.4)
ax.text(27.75, 22.5, "✗  INITIAL CONCEPT DEFECT (PRE-AUDIT)", ha="center", va="center", fontsize=6.0, fontweight="bold", color="white")
rbox(ax, 45.5, 21.0, 29.5, 3.0, GREEN, GREEN, r=0.4)
ax.text(60.25, 22.5, "✓  CORRECTED REV C FIX (17 DEC 2026)", ha="center", va="center", fontsize=6.0, fontweight="bold", color="white")

for i, (sub, bad, good) in enumerate(rows_audit):
    yy = 16.9 - i * 4.0
    rbox(ax, 1.0, yy, 12.2, 3.4, SLATE_BG, NAVY, lw=0.75, r=0.35)
    ax.text(7.1, yy + 1.7, sub, ha="center", va="center", fontsize=5.8, fontweight="bold", color=NAVY)
    rbox(ax, 14.0, yy, 27.5, 3.4, CRIMSON_BG, CRIMSON, lw=0.75, r=0.35)
    ax.text(27.75, yy + 1.7, bad, ha="center", va="center", fontsize=5.15, color="#7F1D1D", linespacing=1.18)
    arr(ax, 41.7, yy + 1.7, 45.3, yy + 1.7, NAVY, lw=1.1)
    rbox(ax, 45.5, yy, 29.5, 3.4, GREEN_BG, GREEN, lw=0.75, r=0.35)
    ax.text(60.25, yy + 1.7, good, ha="center", va="center", fontsize=5.15, color="#14532D", linespacing=1.18)

save(fig, "fig20_rev_c_defect_visual_map")

# ===========================================================================
# FIG 21: Bit-Level Protocol Maps (64-bit Telemetry + MAVLink type_mask)
# ===========================================================================
fig, ax = plt.subplots(figsize=(7.6, 2.85))
ax.set_xlim(0, 76); ax.set_ylim(0, 28.5); ax.axis("off")
ax.text(38, 27.0, "Bit-Level Protocol Verification: 64-Bit Telemetry Word & MAVLink Setpoint Ignore Mask",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=NAVY)

# Part A: Telemetry v1 (top) vs v1.1 (middle)
ax.text(1.5, 24.1, "(a) 64-Bit Acoustic / SBD Telemetry Payload — v1 Truncation Bug vs. Proposed v1.1 (62-Bit Exact)",
        ha="left", va="center", fontsize=6.2, fontweight="bold", color=NAVY)

def draw_bitbar(y, label, segs, x0=10.5, total_w=64.0):
    ax.text(x0 - 1.0, y + 1.5, label, ha="right", va="center", fontsize=5.6, fontweight="bold", color=SLATE)
    cur = x0
    for bits, txt, fc, ec in segs:
        sw = total_w * (bits / 64.0)
        ax.add_patch(Rectangle((cur, y), sw, 3.0, fc=fc, ec="white", lw=0.9, zorder=3))
        ax.text(cur + sw/2, y + 1.5, txt, ha="center", va="center", fontsize=4.85, color="white" if fc != AMBER_BG else SLATE, fontweight="bold", zorder=4, linespacing=1.08)
        cur += sw

draw_bitbar(20.0, "v1 (BUG)\n64 bits", [
    (2, "T\n2b", PURPLE, PURPLE),
    (6, "Bat*\n6b", CRIMSON, CRIMSON),
    (10, "Depth\n10b", BLUE, BLUE),
    (21, "Latitude (10⁻⁴°)\n21 bits", TEAL, TEAL),
    (22, "Longitude (10⁻⁴°)\n22 bits", NAVY, NAVY),
    (3, "Rsv\n3b", GRAY, GRAY),
])
draw_bitbar(15.6, "v1.1 (FIX)\n62+2 bits", [
    (2, "T\n2b", PURPLE, PURPLE),
    (7, "Bat 0–100\n7b ✓", GREEN, GREEN),
    (10, "Depth\n10b", BLUE, BLUE),
    (21, "Latitude (10⁻⁴°)\n21 bits", TEAL, TEAL),
    (22, "Longitude (10⁻⁴°)\n22 bits", NAVY, NAVY),
    (2, "F\n2b", AMBER, AMBER),
])
ax.text(42.5, 14.3, "*v1 bug: 6-bit battery truncates mod 64 (100% → 36%, 85% → 21%, 64% → 0%). v1.1 uses 7 bits + frees 2 flags (F: ACK_TIMEOUT / Failsafe).",
        ha="center", va="center", fontsize=4.9, color=CRIMSON, style="italic")

# Part B: MAVLink type_mask 11-bit register
ax.text(1.5, 11.4, "(b) MAVLink SET_POSITION_TARGET_LOCAL_NED — 11-Bit type_mask Register (Bit = 1 Means IGNORE)",
        ha="left", va="center", fontsize=6.2, fontweight="bold", color=NAVY)

bit_names = ["b0\nX", "b1\nY", "b2\nZ", "b3\nVx", "b4\nVy", "b5\nVz", "b6\nAx", "b7\nAy", "b8\nAz", "b9\nYaw", "b10\nYawR"]
m2019 = [1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1]   # 2019: silently discarded!
m1479 = [1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1]   # 1479: vel + yaw-rate valid!

bw = 5.45
for row_idx, (lbl, bits_arr, note, note_col) in enumerate([
    ("2019 (OLD)", m2019, "DISCARDED!", CRIMSON),
    ("1479 (FIX)", m1479, "ACTIVE ✓", GREEN),
]):
    yy = 6.9 - row_idx * 4.0
    ax.text(9.6, yy + 1.45, lbl, ha="right", va="center", fontsize=5.5, fontweight="bold", color=note_col)
    for bi, val in enumerate(bits_arr):
        xx = 10.5 + bi * bw
        fc = "#CBD5E1" if val == 1 else (GREEN if row_idx == 1 else AMBER)
        tc = SLATE if val == 1 else "white"
        ax.add_patch(Rectangle((xx, yy), bw - 0.25, 2.9, fc=fc, ec="white", lw=0.7))
        ax.text(xx + (bw-0.25)/2, yy + 1.95, f"{val}", ha="center", va="center", fontsize=5.8, fontweight="bold", color=tc)
        ax.text(xx + (bw-0.25)/2, yy + 0.85, bit_names[bi].replace("\n", " "), ha="center", va="center", fontsize=4.1, color=tc)
    rbox(ax, 70.6, yy + 0.1, 4.9, 2.7, GREEN_BG if row_idx == 1 else CRIMSON_BG, note_col, lw=0.7, r=0.3)
    ax.text(73.05, yy + 1.45, "IGNORED ✗" if row_idx == 0 else "ACTIVE ✓", ha="center", va="center", fontsize=3.9, fontweight="bold", color=note_col)

ax.text(38, 1.3, "Mask 2019 mixes partial position (Z) & velocity (Vx, Vy) bits → ArduSub rejects entire frame. Mask 1479 cleanly commands Vx, Vy, Vz + Yaw.",
        ha="center", va="center", fontsize=4.9, color=SLATE, style="italic")
save(fig, "fig21_codec_and_typemask_diagram")

# ===========================================================================
# FIG 22: True X-Pattern Thruster Layout + Radial AS568-245 O-Ring Gland
# ===========================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.15), gridspec_kw={"width_ratios": [1.05, 1.0]})

# Left: Top-view SUB_FRAME_VECTORED X-Pattern
ax1.set_xlim(-18, 18); ax1.set_ylim(-14, 15); ax1.set_aspect("equal"); ax1.axis("off")
ax1.set_title("(a) True X-Pattern Thruster Layout (Top View)", fontsize=7.6, fontweight="bold", color=NAVY, pad=4)
# Hull body
rbox(ax1, -4.5, -10.5, 9.0, 21.0, SLATE_BG, NAVY, lw=1.2, r=2.0)
ax1.text(0, 0, "Ø130 Hull\nCG / CB\n(0, 0)", ha="center", va="center", fontsize=5.3, fontweight="bold", color=NAVY)
# Forward arrow
arr(ax1, 0, 10.7, 0, 14.0, NAVY, lw=1.3)
ax1.text(0, 14.4, "FWD (+X)", ha="center", va="bottom", fontsize=5.1, fontweight="bold", color=NAVY)

# 4 Vectored horizontal thrusters (M1-M4)
thrusters = [
    (-9.5,  6.5, "M1\nCW",  45,  TEAL,    ( 2.4,  2.4)),
    ( 9.5,  6.5, "M2\nCCW", 135, BLUE,    (-2.4,  2.4)),
    (-9.5, -6.5, "M3\nCCW", 135, BLUE,    (-2.4,  2.4)),
    ( 9.5, -6.5, "M4\nCW",  45,  TEAL,    ( 2.4,  2.4)),
]
for tx, ty, lbl, ang, col, (dx, dy) in thrusters:
    ax1.plot([np.sign(tx)*4.5, tx], [ty*0.85, ty], color=SLATE, lw=2.2, zorder=1)
    c = Circle((tx, ty), 2.35, fc="white", ec=col, lw=1.5, zorder=3)
    ax1.add_patch(c)
    ax1.text(tx, ty, lbl, ha="center", va="center", fontsize=5.0, fontweight="bold", color=col, zorder=4)
    ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy)
    arr(ax1, tx + ux*2.4, ty + uy*2.4, tx + ux*4.9, ty + uy*4.9, col, lw=1.0)
# 2 Vertical heave thrusters (M5, M6)
for tx, ty, lbl, col in [(-7.8, 0.0, "M5\nCW (Z)", AMBER), (7.8, 0.0, "M6\nCCW (Z)", AMBER)]:
    ax1.plot([np.sign(tx)*4.5, tx], [0, 0], color=SLATE, lw=2.0, zorder=1)
    ax1.add_patch(Circle((tx, ty), 2.0, fc=AMBER_BG, ec=col, lw=1.2, ls="--", zorder=3))
    ax1.text(tx, ty, lbl, ha="center", va="center", fontsize=4.2, fontweight="bold", color=col, zorder=4)
ax1.text(0, -13.0, "Balanced: 3 CW + 3 CCW · M1∥M4, M2∥M3 · THR01 arm = 92 mm, THR02 = 65 mm",
         ha="center", va="center", fontsize=4.6, color=SLATE)

# Right: Scaled Cross-Section of Radial O-Ring Gland (AS568-245)
ax2.set_xlim(0, 32); ax2.set_ylim(0, 26); ax2.axis("off")
ax2.set_title("(b) Dual Radial O-Ring Gland (AS568-245, R3.2)", fontsize=7.6, fontweight="bold", color=NAVY, pad=4)
# Hull tube wall (top horizontal bar)
ax2.add_patch(Rectangle((2, 17.5), 28, 4.8, fc="#94A3B8", ec=NAVY, lw=1.0))
ax2.text(16, 19.9, "Al 6061-T6 Hull Wall (Ø120.00 ID / t = 5.0 mm)", ha="center", va="center", fontsize=5.1, fontweight="bold", color="white")
# End-cap plug with two grooves (bottom stepped block)
plug_pts = [(2, 4.0), (30, 4.0), (30, 17.1), (24.5, 17.1), (24.5, 12.1), (18.2, 12.1), (18.2, 17.1),
            (13.8, 17.1), (13.8, 12.1), (7.5, 12.1), (7.5, 17.1), (2, 17.1)]
ax2.add_patch(Polygon(plug_pts, closed=True, fc="#CBD5E1", ec=NAVY, lw=1.0))
ax2.text(16, 8.0, "Al 6061-T6 End-Cap Plug\n(Ø114.24 mm Groove Root · 50 µm Type III)", ha="center", va="center", fontsize=4.9, fontweight="bold", color=NAVY)
# Compressed AS568-245 O-rings (ellipses representing 18.4% squeeze)
for cx in [10.65, 21.35]:
    from matplotlib.patches import Ellipse
    ax2.add_patch(Ellipse((cx, 14.8), width=5.6, height=5.0, fc=CRIMSON, ec="#7F1D1D", lw=0.9, zorder=4))
    ax2.text(cx, 14.8, "245", ha="center", va="center", fontsize=4.5, color="white", fontweight="bold", zorder=5)
# External pressure arrow
arr(ax2, 30.8, 17.3, 25.0, 17.3, BLUE, lw=1.1)
ax2.text(27.8, 15.8, "p = 1.51 MPa\n(150 m proof)", ha="center", va="top", fontsize=4.3, color=BLUE, fontweight="bold")
# Key callout pills
rbox(ax2, 2.0, 0.3, 28.0, 2.8, GREEN_BG, GREEN, lw=0.7, r=0.35)
ax2.text(16.0, 1.7, "CS = 3.53 mm · Squeeze = 18.4% · Fill = 71.5% · Stretch = 3.18% (vs. 0.31% AS568-246)\nGap = 0.10 mm max · Upgrade to 80–90 Shore A NBR for extrusion margin",
         ha="center", va="center", fontsize=3.85, color="#14532D", fontweight="bold")

plt.tight_layout(w_pad=1.0)
save(fig, "fig22_thruster_xframe_and_oring")

# ===========================================================================
# FIG 23: Custom 4-Layer PCB Stack-Up + Teensy 4.1 Failsafe FSM
# ===========================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.05), gridspec_kw={"width_ratios": [1.0, 1.15]})

# Left: 3 Custom 4-Layer PCBs
ax1.set_xlim(0, 36); ax1.set_ylim(0, 28); ax1.axis("off")
ax1.set_title("(a) Custom 4-Layer KiCad 7 PCB Family (Rev A)", fontsize=7.3, fontweight="bold", color=NAVY, pad=3)

pcbs = [
    (19.0, "PCB-01: EPDB  (95 × 110 mm)", "2 / 1 / 1 / 2 oz Cu · 4L FR-4", "TPS16630 4A eFuse · LM74700 · INA228\nStar GND · ERC=0, DRC=0", CRIMSON_BG, CRIMSON),
    (10.5, "PCB-02: CIB  (95 × 110 mm)",  "1 / 1 / 1 / 1 oz Cu · 4L FR-4", "Teensy 4.1 Carrier (VUSB Cut) · BME280\nLeak/Reed · ERC=0, DRC=0", PURPLE_BG, PURPLE),
    (2.0,  "PCB-03: VBED  (60 × 80 mm)",  "2 / 1 / 1 / 2 oz Cu · 4L FR-4", "Pump + Valve MOSFET Drivers · BLOCKED\nPending Sc C VBE Specs", AMBER_BG, AMBER),
]
for yy, name, stack, desc, fc, ec in pcbs:
    rbox(ax1, 1.2, yy, 24.5, 7.0, fc, ec, lw=1.0, ls="--" if "BLOCKED" in desc else "-", r=0.5)
    ax1.text(13.45, yy + 5.5, name, ha="center", va="center", fontsize=5.3, fontweight="bold", color=ec)
    ax1.text(13.45, yy + 3.9, stack, ha="center", va="center", fontsize=4.6, fontweight="bold", color=SLATE)
    ax1.text(13.45, yy + 1.65, desc, ha="center", va="center", fontsize=4.4, color=SLATE, linespacing=1.18)
    # Mini 4-layer stack graphic on right
    for li, lcol in enumerate(["#D97706", "#0284C7", "#15803D", "#D97706"]):
        ax1.add_patch(Rectangle((27.0, yy + 1.2 + li*1.25), 7.5, 0.72, fc=lcol, ec="white", lw=0.4))
    ax1.text(30.75, yy + 0.55, "L4–L1", ha="center", va="center", fontsize=4.0, color=GRAY)
arr(ax1, 13.45, 19.0, 13.45, 17.5, PURPLE, lw=1.0, both=True)
arr(ax1, 13.45, 10.5, 13.45, 9.0, AMBER, lw=0.9, ls="--")
ax1.text(17.5, 0.6, "W2: 22-pin parity PASS · Status: CAD Complete (GNIT review pending)", ha="center", va="center", fontsize=4.4, color=GRAY, style="italic")

# Right: Teensy 4.1 Failsafe Finite-State Machine (FSM)
ax2.set_xlim(0, 42); ax2.set_ylim(0, 28); ax2.axis("off")
ax2.set_title("(b) Isolated Teensy 4.1 Failsafe State Machine (Domain 3)", fontsize=7.3, fontweight="bold", color=NAVY, pad=3)

states = [
    (1.5,  19.5, 11.5, 5.2, "1. PATROL\n(Monitor)", "Heartbeat · SoC\nLeak · Timer", TEAL_BG, TEAL),
    (16.0, 19.5, 11.5, 5.2, "2. TRIGGER\n(Fault Latch)", "SoC≤20% / Leak\nHB Lost > T_to", CRIMSON_BG, CRIMSON),
    (30.0, 19.5, 11.0, 5.2, "3. ASCEND\n(Surfacing)", "Neutral Thrust\n+ VBE Inflate*", AMBER_BG, AMBER),
    (30.0, 10.5, 11.0, 5.2, "4. SURFACE\nLOCK", "z < 0.2 m\nProbe Dry ≥ 2 s", BLUE_BG, BLUE),
    (16.0, 10.5, 11.5, 5.2, "5. STABILISE\n(Wave Settle)", "Wait ≥ 5 s\n(Check GM > 0)", PURPLE_BG, PURPLE),
    (1.5,  10.5, 11.5, 5.2, "6. SBD_TX*\n(Alert Loop)", "64-bit MO Frame\n6 × 120 s Retries", PURPLE_BG, PURPLE),
    (1.5,  1.8,  17.5, 5.0, "7a. ACK_OK / RECOVERY", "MT 0x81 Verified (HMAC/CRC)\nLog · Beacon · Wait Pickup", GREEN_BG, GREEN),
    (22.0, 1.8,  19.0, 5.0, "7b. ESCALATE (ACK_TIMEOUT)", "12 min Exceeded · Persist Alert\nHold Surface · Keep Beacon ON", CRIMSON_BG, CRIMSON),
]
for x, y, w, h, t, s, fc, ec in states:
    rbox(ax2, x, y, w, h, fc, ec, lw=1.0, ls="--" if "*" in t else "-", r=0.55)
    ax2.text(x + w/2, y + h*0.66, t, ha="center", va="center", fontsize=4.9, fontweight="bold", color=ec, linespacing=1.05)
    ax2.text(x + w/2, y + h*0.24, s, ha="center", va="center", fontsize=4.2, color=SLATE, linespacing=1.1)

arr(ax2, 13.0, 22.1, 16.0, 22.1, CRIMSON, lw=0.95)
arr(ax2, 27.5, 22.1, 30.0, 22.1, AMBER, lw=0.95)
arr(ax2, 35.5, 19.5, 35.5, 15.7, BLUE, lw=0.95)
arr(ax2, 30.0, 13.1, 27.5, 13.1, PURPLE, lw=0.95)
arr(ax2, 16.0, 13.1, 13.0, 13.1, PURPLE, lw=0.95)
arr(ax2, 7.25, 10.5, 7.25, 6.8, GREEN, lw=0.95)
arr(ax2, 13.0, 11.2, 27.0, 6.8, CRIMSON, lw=0.85, ls="--")
ax2.text(21.0, 0.5, "*VBE inflation & Iridium SBD active in Scenario C (timeout scaling required: 210–840 s > 120 s)",
         ha="center", va="center", fontsize=4.2, color=CRIMSON, style="italic")

plt.tight_layout(w_pad=0.8)
save(fig, "fig23_pcb_stackup_and_vbe_fsm")

# ===========================================================================
# FIG 24: Three-Panel RF Attenuation, VBE Emergence & SBD Reliability
# ===========================================================================
rf_rows = list(csv.DictReader(open(os.path.join(SRC_DATA, "rf_attenuation.csv"))))
f_MHz = np.array([float(r["f_Hz"]) / 1e6 for r in rf_rows])
l_s3 = np.array([float(r["loss_s3_dBpm"]) for r in rf_rows])
l_s5 = np.array([float(r["loss_s5_dBpm"]) for r in rf_rows])

sbd_rows = list(csv.DictReader(open(os.path.join(SRC_DATA, "sbd_reliability.csv"))))
ps = np.array([float(r["p"]) for r in sbd_rows])
n3 = np.array([float(r["N3"]) for r in sbd_rows])
n5 = np.array([float(r["N5"]) for r in sbd_rows])
n6 = np.array([float(r["N6"]) for r in sbd_rows])

q_mLmin = np.linspace(40, 420, 100)
t_emerge_s = 700.0 / (q_mLmin / 60.0)   # 0.7 L emergence volume

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(7.6, 2.55))
# (a) RF Attenuation
ax1.loglog(f_MHz, l_s3, color=BLUE, lw=1.4, label="σ = 3 S/m")
ax1.loglog(f_MHz, l_s5, color=CRIMSON, lw=1.4, label="σ = 5 S/m")
ax1.axvline(1621.0, color=NAVY, lw=0.8, ls=":")
ax1.text(1050, 15, "Iridium\n1.62 GHz\n535–864\ndB/m", fontsize=4.8, color=NAVY, ha="right")
ax1.set_xlabel("Frequency (MHz)", fontsize=6.6)
ax1.set_ylabel("Attenuation (dB/m)", fontsize=6.6)
ax1.set_title("(a) Seawater RF Loss [Calc.]", fontsize=7.0, fontweight="bold", color=NAVY)
ax1.tick_params(labelsize=5.8)
ax1.grid(True, which="both", alpha=0.4)
ax1.legend(fontsize=5.4, loc="lower right")

# (b) VBE Emergence Time
ax2.plot(q_mLmin, t_emerge_s, color=TEAL, lw=1.6, label="0.7 L emergence")
ax2.axhline(120, color=CRIMSON, lw=0.9, ls="--")
ax2.text(72, 48, "120 s timeout", fontsize=5.0, color=CRIMSON, fontweight="bold")
ax2.axvspan(50, 200, color=AMBER_BG, alpha=0.6, label="BOM quote (50–200)")
ax2.scatter([350], [120], color=GREEN, s=22, zorder=5)
ax2.annotate("≥350 mL/min", xy=(350, 120), xytext=(240, 420),
             arrowprops=dict(arrowstyle="->", color=GREEN, lw=0.7), fontsize=5.0, color=GREEN)
ax2.set_xlabel("Pump Flow Rate Q (mL/min)", fontsize=6.6)
ax2.set_ylabel("Fill Time (s)", fontsize=6.6)
ax2.set_title("(b) VBE Radome Lift [Calc.]", fontsize=7.0, fontweight="bold", color=NAVY)
ax2.set_ylim(0, 1050)
ax2.tick_params(labelsize=5.8)
ax2.grid(True, alpha=0.4)
ax2.legend(fontsize=5.0, loc="upper right")

# (c) SBD Delivery Probability
ax3.plot(ps, n6, color=NAVY, lw=1.5, label="N = 6 sessions")
ax3.plot(ps, n5, color=BLUE, lw=1.3, label="N = 5 sessions")
ax3.plot(ps, n3, color=TEAL, lw=1.2, ls="--", label="N = 3 sessions")
ax3.axhline(0.95, color=CRIMSON, lw=0.85, ls="--")
ax3.axvline(0.393, color=GREEN, lw=0.8, ls=":")
ax3.text(0.41, 0.25, "p_min =\n0.393\n(N = 6)", fontsize=5.0, color=GREEN)
ax3.text(0.03, 0.90, "19/20 = 95%", fontsize=4.8, color=CRIMSON)
ax3.set_xlabel("Per-Session Success p", fontsize=6.6)
ax3.set_ylabel("Delivery Prob. P(N)", fontsize=6.6)
ax3.set_title("(c) Iridium SBD Reliab. [Calc.]", fontsize=7.0, fontweight="bold", color=NAVY)
ax3.tick_params(labelsize=5.8)
ax3.grid(True, alpha=0.4)
ax3.legend(fontsize=5.2, loc="lower right")

plt.tight_layout(w_pad=0.9)
save(fig, "fig24_vbe_sbd_rf_analysis")

# ===========================================================================
# FIG 25: Visual Stage-Gate Development & Validation Roadmap Flowchart
# ===========================================================================
fig, ax = plt.subplots(figsize=(7.6, 2.1))
ax.set_xlim(0, 76); ax.set_ylim(0, 21); ax.axis("off")
ax.text(38, 19.3, "AUSS Staged Engineering Development & Physical Validation Roadmap (INR 0 → Wet Trials)",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=NAVY)

gates = [
    (1.0,  "STAGE 1\nCompleted Audits", "Rev 8.0 · Rev C · R3.2\n56 Eqns · 84p CAD\n4L PCB ERC/DRC=0", GREEN_BG, GREEN, "DONE ✓"),
    (13.6, "STAGE 2\nDesign Freeze", "Opt. B 500 mm Hull\n12.4 L Foam · GNIT\nPCB Sign-Off", AMBER_BG, AMBER, "OPEN"),
    (26.2, "STAGE 3\nWave 1 Bench", "Pixhawk, RPi4, Teensy\nSingle T200 Bollard\n(Gate T-03 · ₹64K)", BLUE_BG, BLUE, "NEXT"),
    (38.8, "STAGE 4\nHull Proof", "Vacuum −50 kPa (T-01)\n1.51 MPa Proof (T-02)\nAS568-245 Seals", BLUE_BG, BLUE, "GATE"),
    (51.4, "STAGE 5\nPool Validation", "Trim & Roll (T-04/05)\nDepth / Flow (T-06)\nSc A/B Tethered", PURPLE_BG, PURPLE, "PLANNED"),
    (64.0, "STAGE 6\nScenario C R&D", "External Grant + DoT\nFLS / SSS · VBE\nIridium SBD Trial", SLATE_BG, GRAY, "DEFERRED"),
]
for i, (xx, title, body, fc, ec, badge) in enumerate(gates):
    rbox(ax, xx, 4.2, 11.2, 12.2, fc, ec, lw=1.05, r=0.6)
    rbox(ax, xx + 1.4, 13.7, 8.4, 2.0, ec, ec, lw=0.4, r=0.35, z=3)
    ax.text(xx + 5.6, 14.7, badge, ha="center", va="center", fontsize=4.6, fontweight="bold", color="white", zorder=4)
    ax.text(xx + 5.6, 11.4, title, ha="center", va="center", fontsize=5.2, fontweight="bold", color=ec, linespacing=1.1)
    ax.text(xx + 5.6, 7.1, body, ha="center", va="center", fontsize=4.35, color=SLATE, linespacing=1.2)
    if i < len(gates) - 1:
        arr(ax, xx + 11.2, 10.3, xx + 12.6, 10.3, NAVY, lw=1.2)

rbox(ax, 1.0, 0.8, 74.0, 2.4, "#F8FAFC", "#CBD5E1", lw=0.6, r=0.3)
ax.text(38, 2.0, "Hold-Point Rule:  No electronics enter hull before T-01/T-02 pass  ·  No untethered dive before critical EVR closure & T-04/T-05 pass  ·  Current spend: INR 0",
        ha="center", va="center", fontsize=4.3, fontweight="bold", color=NAVY)
save(fig, "fig25_roadmap_and_gates_flowchart")

print("ALL 6 NEW SCHEMATICS, BIT-MAPS, FSM & CHARTS COMPLETE.")
