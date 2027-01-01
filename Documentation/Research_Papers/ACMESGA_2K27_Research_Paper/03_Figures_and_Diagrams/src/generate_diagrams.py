#!/usr/bin/env python3
"""
AUSS — ACMESGA 2K27 Original Technical Diagrams & Flowcharts Generator
Generates 8 clean, publication-grade engineering illustrations (PNG 300 DPI + SVG + PDF):
  Fig 01: Overall AUSS Four-Processor System Architecture (3 Failure Domains)
  Fig 02: Rev C Hardware Integration & Power Distribution Architecture
  Fig 03: Dual-Estimator Sensor Fusion & Navigation Architecture
  Fig 04: AUSS Mission Operational Flowchart
  Fig 05: Underwater Acoustic Detection & Perception Workflow
  Fig 06: Internal Pressure-Hull Arrangement (Option A 400 mm vs Option B 500 mm)
  Fig 07: System-Level Data Flowchart
  Fig 08: Mechanical-Electrical Subsystem Integration Schematic
Zero imaginary hardware; deferred Scenario C subsystems are explicitly dashed/labelled.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon

OUT = "/Users/saptarshimajumder/Desktop/AUSS/ACMESGA_2K27_Research_Paper/03_Figures_and_Diagrams"
os.makedirs(OUT, exist_ok=True)

# Palette
NAVY = "#1B365D"
BLUE = "#2B6CB0"
BLUE_BG = "#EBF4FF"
TEAL = "#0D9488"
TEAL_BG = "#E6FFFA"
AMBER = "#B45309"
AMBER_BG = "#FEF3C7"
CRIMSON = "#991B1B"
CRIMSON_BG = "#FEE2E2"
PURPLE = "#5B21B6"
PURPLE_BG = "#F3E8FF"
SLATE = "#334155"
SLATE_BG = "#F1F5F9"
GRAY = "#64748B"
GREEN = "#166534"
GREEN_BG = "#DCFCE7"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.facecolor": "white",
})

def setup_ax(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w * 10)
    ax.set_ylim(0, h * 10)
    ax.axis("off")
    return fig, ax

def box(ax, x, y, w, h, title, sub="", fc=SLATE_BG, ec=SLATE, lw=1.1, ls="-", ts=7.0, ss=5.6, tc="#0F172A", sc="#334155", bold=True, radius=0.8):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.15,rounding_size={radius}",
                       facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=3)
    ax.add_patch(p)
    if sub:
        ax.text(x + w/2, y + h*0.66, title, ha="center", va="center", fontsize=ts, fontweight="bold" if bold else "normal", color=tc, zorder=4)
        ax.text(x + w/2, y + h*0.30, sub, ha="center", va="center", fontsize=ss, color=sc, zorder=4, linespacing=1.18)
    else:
        ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=ts, fontweight="bold" if bold else "normal", color=tc, zorder=4, linespacing=1.18)

def arr(ax, x1, y1, x2, y2, label="", col=SLATE, lw=0.9, ls="-", style="-|>", rad=0.0, lofs=(0, 0), fs=5.2, both=False):
    as_ = "<|-|>" if both else style
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=as_, mutation_scale=8.5,
                        color=col, linewidth=lw, linestyle=ls,
                        connectionstyle=f"arc3,rad={rad}", zorder=5)
    ax.add_patch(a)
    if label:
        mx, my = (x1 + x2)/2 + lofs[0], (y1 + y2)/2 + lofs[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=fs, color=col,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9), zorder=6)

def save(fig, stem):
    fig.savefig(os.path.join(OUT, f"{stem}.png"), dpi=300, bbox_inches="tight", pad_inches=0.08)
    fig.savefig(os.path.join(OUT, f"{stem}.svg"), bbox_inches="tight", pad_inches=0.08)
    fig.savefig(os.path.join(OUT, f"{stem}.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    print(f"Saved {stem}")

# ===========================================================================
# FIG 01: Overall AUSS System Architecture (3 Failure Domains)
# ===========================================================================
fig, ax = setup_ax(7.6, 4.4)
ax.text(38, 42.3, "AUSS Overall Four-Processor System Architecture & Three Failure Domains (Rev C / Rev 8.0)",
        ha="center", va="center", fontsize=9.0, fontweight="bold", color=NAVY)

# Domain containers
for x, y, w, h, lbl, ec, fc in [
    (1.2, 11.5, 22.8, 28.0, "DOMAIN 1: AUTOPILOT & PROPULSION\n(Core Control — Sc A/B/C)", BLUE, "#F8FBFF"),
    (26.6, 11.5, 22.8, 28.0, "DOMAIN 2: EDGE AI & PERCEPTION\n(High-Load Compute — Rev C / Sc C)", TEAL, "#F4FFFD"),
    (52.0, 11.5, 22.8, 28.0, "DOMAIN 3: SAFETY & SURFACING\n(Isolated Failsafe — Always Active)", CRIMSON, "#FFF8F8"),
]:
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.2",
                                fc=fc, ec=ec, lw=1.3, ls="-", zorder=1))
    ax.text(x + w/2, y + h - 2.2, lbl, ha="center", va="center", fontsize=5.4, fontweight="bold", color=ec, zorder=2)

# Domain 1 blocks
box(ax, 3.0, 29.0, 19.2, 5.2, "Pixhawk 6C (FMUv6C)", "ArduSub 4.7.x · EKF3 · Depth Hold\nInternal IMU/Compass · PWM I/O", BLUE_BG, BLUE, ts=5.8, ss=4.7)
box(ax, 3.0, 21.2, 19.2, 5.0, "Raspberry Pi 4 (4 GB)", "BlueOS · MAVLink Router\nVideo Stream · Tether Endpoint", BLUE_BG, BLUE, ts=5.8, ss=4.7)
box(ax, 3.0, 13.4, 9.0, 5.2, "Bar30 Depth", "MS5837-30BA\nI²C2 (0x76)", GREEN_BG, GREEN, ts=5.5, ss=4.6)
box(ax, 13.2, 13.4, 9.0, 5.2, "6× T200", "3 CW + 3 CCW\nVectored X", GREEN_BG, GREEN, ts=5.5, ss=4.6)

# Domain 2 blocks
box(ax, 28.4, 29.0, 19.2, 5.2, "Jetson Orin Nano 8 GB", "ROS 2 · robot_localization 15-State\nNav2 · TensorRT FP16 YOLOv8", TEAL_BG, TEAL, ts=5.8, ss=4.7)
box(ax, 28.4, 21.2, 9.0, 5.2, "BNO085 IMU", "9-DOF Quat.\nI²C7 (0x4A)", TEAL_BG, TEAL, ts=5.4, ss=4.55)
box(ax, 38.6, 21.2, 9.0, 5.2, "1 TB NVMe", "OS, ROS Bags,\nModels & Logs", TEAL_BG, TEAL, ts=5.4, ss=4.55)
box(ax, 28.4, 13.4, 9.0, 5.2, "FLS / SSS*", "Sc C TBD\nCA-CFAR+CNN", AMBER_BG, AMBER, ls="--", ts=5.4, ss=4.55)
box(ax, 38.6, 13.4, 9.0, 5.2, "Ping2 / Flow*", "Altimeter/Flow\nDeferred Sc C", AMBER_BG, AMBER, ls="--", ts=5.3, ss=4.5)

# Domain 3 blocks
box(ax, 53.8, 29.0, 19.2, 5.2, "Teensy 4.1 (PCB-02 CIB)", "Independent Watchdog & FSM\nVUSB-VIN Cut · Isolated Power", CRIMSON_BG, CRIMSON, ts=5.7, ss=4.7)
box(ax, 53.8, 21.2, 9.0, 5.2, "PCB-01 EPDB", "TPS16630\nINA228 · GND", CRIMSON_BG, CRIMSON, ts=5.4, ss=4.55)
box(ax, 64.0, 21.2, 9.0, 5.2, "Safety Sens.", "Leak · BME280\nReed · Dry", CRIMSON_BG, CRIMSON, ts=5.4, ss=4.55)
box(ax, 53.8, 13.4, 9.0, 5.2, "Hyd. VBE*", "Pump + Valve\nDeferred Sc C", AMBER_BG, AMBER, ls="--", ts=5.4, ss=4.55)
box(ax, 64.0, 13.4, 9.0, 5.2, "Iridium SBD*", "RockBLOCK\nDoT-Gated", AMBER_BG, AMBER, ls="--", ts=5.4, ss=4.55)

# Bottom backbone: Network + Power + Ground Station
box(ax, 1.2, 2.2, 22.8, 5.8, "Mission Control Dashboard", "React/FastAPI/SQLite · 36 Modules\nFreshness: LIVE/STALE/SIMULATED", PURPLE_BG, PURPLE, ts=5.7, ss=4.7)
box(ax, 26.6, 2.2, 22.8, 5.8, "5-Port GbE Switch (B-30)", "Tether (.2.1) · RPi4 (.2.2)\nJetson (.2.3) · Teensy (.2.4)", SLATE_BG, SLATE, ts=5.7, ss=4.7)
box(ax, 52.0, 2.2, 22.8, 5.8, "4S10P Pack + ≥60 A BMS", "14.4 V · 35 Ah (504 Wh) · 80 A cont.\nXT90 · Fuse F1 · 20% Reserve Gate", AMBER_BG, AMBER, ts=5.7, ss=4.7)

# Internal links
arr(ax, 12.6, 29.0, 12.6, 26.2, "USB MAVLink", BLUE, both=True, fs=4.7)
arr(ax, 3.0, 16.0, 3.0, 31.6, "", GREEN, rad=-0.22, lw=0.75)
arr(ax, 22.2, 16.0, 22.2, 31.6, "PWM", GREEN, rad=0.22, lw=0.75, lofs=(0.9, -2.5), fs=4.4)
arr(ax, 32.9, 26.4, 32.9, 29.0, "I²C", TEAL, fs=4.6)
arr(ax, 43.1, 26.4, 43.1, 29.0, "PCIe", TEAL, fs=4.6)
arr(ax, 32.9, 18.6, 32.9, 21.2, "Eth", AMBER, ls="--", fs=4.6)
arr(ax, 43.1, 18.6, 43.1, 21.2, "UART", AMBER, ls="--", fs=4.6)
arr(ax, 58.3, 26.4, 58.3, 29.0, "W2", CRIMSON, both=True, fs=4.6)
arr(ax, 68.5, 26.4, 68.5, 29.0, "I²C/GPIO", CRIMSON, fs=4.5)
arr(ax, 53.6, 16.0, 53.6, 31.6, "", AMBER, ls="--", rad=-0.16, lw=0.75)
arr(ax, 73.2, 16.0, 73.2, 31.6, "", AMBER, ls="--", rad=0.16, lw=0.75)

# Cross-domain links
arr(ax, 22.2, 31.6, 28.4, 31.6, "MAVROS/\nUDP", SLATE, both=True, lofs=(0, 2.0), fs=4.7)
arr(ax, 47.6, 31.6, 53.8, 31.6, "micro-ROS\nHeartbeat", CRIMSON, both=True, lofs=(0, 2.0), fs=4.6)
arr(ax, 24.0, 5.1, 26.6, 5.1, "Tether", PURPLE, both=True, lofs=(0, 1.5), fs=4.6)
arr(ax, 32.0, 8.0, 19.0, 21.2, "Eth", BLUE, ls="-", lw=0.7, rad=-0.12, fs=4.6)
arr(ax, 38.0, 8.0, 38.0, 11.5, "GbE", TEAL, lw=0.8, fs=4.6)
arr(ax, 44.0, 8.0, 53.8, 30.2, "PJRC\nEth", CRIMSON, lw=0.7, rad=0.06, lofs=(-1.0, -3.5), fs=4.4)
arr(ax, 58.3, 8.0, 52.8, 23.8, "VBAT/\nF1", AMBER, lw=0.95, rad=-0.14, lofs=(-2.0, -1.0), fs=4.4)

ax.text(38, 0.7, "Solid borders = Rev C / Scenario A–B–C active design   |   *Dashed amber borders = Deferred Scenario C hardware (pending grant/DoT clearance)   |   Status: Pre-fabrication",
        ha="center", va="center", fontsize=5.2, color=GRAY, style="italic")
save(fig, "fig01_system_architecture")

# ===========================================================================
# FIG 02: Rev C Hardware Integration & Power Distribution Architecture
# ===========================================================================
fig, ax = setup_ax(7.6, 4.5)
ax.text(38, 43.3, "Rev C Audited Hardware Integration, Protection & Star-Ground Power Architecture (17 Dec 2026)",
        ha="center", va="center", fontsize=8.8, fontweight="bold", color=NAVY)

# Power Chain (Top row)
box(ax, 1.5, 34.0, 13.0, 6.2, "4S10P Pack (A-12)", "Samsung INR18650-35E\n14.4 V · 35 Ah · 80 A cont.\nXT90 Connector", AMBER_BG, AMBER, ts=6.3, ss=5.1)
box(ax, 17.5, 34.0, 10.5, 6.2, "BMS ≥60 A (A-13)", "UV/OV/OC/Balance\nNTC Temp Sense\n10 AWG Leads", AMBER_BG, AMBER, ts=6.3, ss=5.1)
box(ax, 31.0, 34.0, 8.0, 6.2, "Main Fuse F1", "ANL/MEGA\n(60–80 A class)\nStar-GND Ref", CRIMSON_BG, CRIMSON, ts=6.3, ss=5.0)
box(ax, 42.0, 34.0, 12.0, 6.2, "PM02 V3 (XT90)", "Inline V/I Sense\n(Upgraded from XT60)\nPOWER1 → Pixhawk", BLUE_BG, BLUE, ts=6.3, ss=5.0)
box(ax, 57.0, 34.0, 17.5, 6.2, "High-Current PDB + RS1", "RS1: 0.5 mΩ Kelvin Shunt\nFeeds 6× 40 A ESCs\n(Bypassed off PM02!)", BLUE_BG, BLUE, ts=6.2, ss=5.0)

arr(ax, 14.5, 37.1, 17.5, 37.1, "XT90", AMBER, lw=1.2)
arr(ax, 28.0, 37.1, 31.0, 37.1, "10AWG", AMBER, lw=1.2)
arr(ax, 39.0, 37.1, 42.0, 37.1, "F1", CRIMSON, lw=1.2)
arr(ax, 54.0, 37.1, 57.0, 37.1, "Bus", BLUE, lw=1.2)

# Custom PCBs (Middle row)
box(ax, 1.5, 19.5, 22.0, 10.0, "PCB-01: EPDB (95 × 110 mm, 4L)", "Fed via 15 A Fuse F_E (W1)\n• U104 TPS16630 4 A eFuse (OVP 18.65 V)\n• J103 VBAT_JET (11.2–16.8 V)\n• +5V_AUX Buck (RPi4, GbE Switch)\n• J102 Shunt Sense ← RS1 Kelvin\n• Single-Point Star Ground", CRIMSON_BG, CRIMSON, ts=6.4, ss=4.95)
box(ax, 27.0, 19.5, 22.0, 10.0, "PCB-02: CIB (95 × 110 mm, 4L)", "Linked 1:1 to PCB-01 via W2 (J105↔J201)\n• PJRC Teensy 4.1 (VUSB–VIN Pad CUT!)\n• J204 BME280 (0x77) Internal P/RH/T\n• J206 Clamped Leak Sensor Input\n• B-61 Reed Switch (3.3 V Interlock)\n• PJRC Ethernet Kit (.2.4)", PURPLE_BG, PURPLE, ts=6.4, ss=4.95)
box(ax, 52.5, 19.5, 22.0, 10.0, "6× 40 A ESCs & 6× T200", "3× CW + 3× CCW (Balanced Vector!)\n• 3-Phase U/V/W (4.5 mm bullets)\n• Thru M10 Potted Penetrators\n• RED +5 V BEC WIRE REMOVED\n  on ALL 6 servo plugs!\n• PWM ← N-01 Breakout (SERVO1–6)", GREEN_BG, GREEN, ts=6.4, ss=4.95)

# Lower row: Compute & Sensors
box(ax, 1.5, 5.2, 17.5, 9.2, "Jetson Orin Nano 8 GB", "P3768 Carrier · J16 Barrel\n(9–20 V DC — NOT 5.1 V!)\n1 TB NVMe + 128 GB SD\nI²C7 → BNO085 (0x4A)\n6061-T6 Thermal Bridge B-32", TEAL_BG, TEAL, ts=6.2, ss=4.9)
box(ax, 21.0, 5.2, 15.0, 9.2, "RPi 4 + GbE Switch", "BlueOS · 32 GB SD\nB-30 5-Port GbE Switch\n(.2.1 Tether, .2.2 RPi4,\n.2.3 Jetson, .2.4 Teensy)", BLUE_BG, BLUE, ts=6.2, ss=4.9)
box(ax, 38.0, 5.2, 18.0, 9.2, "Pixhawk 6C + N-01", "FMUv6C · No Matek Mix\nN-01 10p→3p PWM Breakout\nPin 1 VDD_SERVO Unpowered\nI²C2 → Bar30 (0x76)\nUSB-C ↔ RPi4", BLUE_BG, BLUE, ts=6.2, ss=4.9)
box(ax, 58.0, 5.2, 16.5, 9.2, "Imaging, LED & Safety", "1× IMX322 / D-01 Cam\n2× Subsea LEDs (B-42 5 A\nFuse + Pixhawk CH7 PWM)\n1× Leak → FS_LEAK\n(Deduplicated Qty 1!)", GREEN_BG, GREEN, ts=6.1, ss=4.9)

# Interconnections
arr(ax, 35.0, 34.0, 12.5, 29.5, "W1 (15A F_E)", CRIMSON, lw=0.95, rad=-0.06, lofs=(-1, 0.9))
arr(ax, 65.5, 34.0, 63.5, 29.5, "3-ph Power", BLUE, lw=1.0)
arr(ax, 60.0, 34.0, 19.0, 29.5, "RS1 Kelvin", SLATE, lw=0.75, ls="--", rad=0.04, lofs=(0, 1.3))
arr(ax, 23.5, 24.5, 27.0, 24.5, "W2\n22p", PURPLE, lw=1.0, both=True)
arr(ax, 10.2, 19.5, 10.2, 14.4, "W5 J16\n11.2–16.8V", TEAL, lw=1.0)
arr(ax, 19.0, 19.5, 26.5, 14.4, "+5V_AUX", BLUE, lw=0.85, lofs=(1.5, 0.2))
arr(ax, 36.0, 19.5, 29.5, 14.4, "Eth .2.4", PURPLE, lw=0.8, both=True, lofs=(-1.5, 0.2))
arr(ax, 36.0, 9.8, 38.0, 9.8, "USB", BLUE, lw=0.85, both=True)
arr(ax, 19.0, 9.8, 21.0, 9.8, "GbE", TEAL, lw=0.85, both=True)
arr(ax, 47.0, 14.4, 58.0, 19.5, "SERVO1–6\n(No +5V!)", GREEN, lw=0.95, lofs=(1.5, -0.5))
arr(ax, 56.0, 9.8, 58.0, 9.8, "CH7", GREEN, lw=0.85)
arr(ax, 48.0, 34.0, 49.5, 14.4, "POWER1", BLUE, lw=0.8, ls=":", rad=-0.04, lofs=(1.6, -2.5), fs=4.7)

ax.text(38, 1.8, "Key Rev C Fixes Highlighted: (1) Jetson 9–20 V J16 barrel via eFuse; (2) 4S10P + XT90; (3) Balanced 3 CW / 3 CCW; (4) BEC red pin removed; (5) Sensor deduplication.",
        ha="center", va="center", fontsize=5.3, color=CRIMSON, fontweight="bold")
save(fig, "fig02_hardware_integration")

# ===========================================================================
# FIG 03: Dual-Estimator Sensor Fusion & Navigation Architecture
# ===========================================================================
fig, ax = setup_ax(7.5, 3.85)
ax.text(37.5, 36.9, "Dual-Estimator Sensor Fusion & Navigation Architecture (ArduSub EKF3 + ROS 2 robot_localization)",
        ha="center", va="center", fontsize=8.6, fontweight="bold", color=NAVY)

# Left: Sensors
box(ax, 1.5, 27.5, 14.0, 5.2, "Pixhawk IMU + Mag", "Internal · Calibrated", BLUE_BG, BLUE, ts=6.3, ss=5.1)
box(ax, 1.5, 20.5, 14.0, 5.2, "Bar30 (MS5837)", "0.2 mbar · I²C2 (0x76)\nDepth z = -h", GREEN_BG, GREEN, ts=6.3, ss=5.1)
box(ax, 1.5, 13.5, 14.0, 5.2, "BNO085 (0x4A)", "On-chip Quat., ω\n(No lin. accel fused)", TEAL_BG, TEAL, ts=6.3, ss=5.1)
box(ax, 1.5, 6.5, 14.0, 5.2, "PMW3901* + Ping2*", "Opt. Flow + Altitude\n(Flat-port κ = 0.75)", AMBER_BG, AMBER, ls="--", ts=6.1, ss=5.0)
box(ax, 1.5, 1.0, 14.0, 4.0, "GNSS* (Surface Only)", "≥6 sats, HDOP < 5", PURPLE_BG, PURPLE, ls="--", ts=5.9, ss=4.9)

# Center-top: ArduSub EKF3
box(ax, 21.5, 23.0, 22.0, 9.7, "ArduSub EKF3 (Pixhawk 6C)", "Frame: NED / FRD (MAVLink)\nFuses: IMU/Mag + Bar30 (POSZ)\n       + Optical Flow* (opt. vel)\nGoverns: Depth Hold, POSHOLD,\nSURFTRAK, GUIDED Modes", BLUE_BG, BLUE, lw=1.3, ts=6.5, ss=5.1)

# Center-bottom: ROS 2 EKF
box(ax, 21.5, 8.2, 22.0, 10.6, "robot_localization EKF (Jetson)", "15-State · 30 Hz · Frame: ENU / FLU\nx = [x,y,z, φ,θ,ψ, u,v,w, p,q,r, u̇,v̇,ẇ]ᵀ\nFuses: BNO085 (orient/ω), Flow* (u,v),\n       Depth (-h, var 0.01 m²)\nNote: x, y unobservable underwater!", TEAL_BG, TEAL, lw=1.3, ts=6.4, ss=5.0)

# Right: Boundary bridge + Outputs
box(ax, 49.5, 23.0, 23.5, 9.7, "Actuation & Stabilisation", "AP_Motors6DOF Mixer (Rank 5)\n• Surge, Sway, Heave, Roll, Yaw\n• Pitch = Passive (BG > 0 req.)\n• SERVO1–6 → 6× T200 Thrusters\n• Deadband ±25 µs (1500 µs neutral)", GREEN_BG, GREEN, ts=6.4, ss=5.0)
box(ax, 49.5, 8.2, 23.5, 10.6, "Nav2 & Threat Geo-Ref.", "MAVROS Setpoint Bridge:\n• ENU↔NED handled by MAVROS\n  (No double negation!)\n• type_mask = 1479 (vel + yaw rate)\n  [Fixes rejected mask 2019!]\n• Labels submerged threats 'DR'", PURPLE_BG, PURPLE, ts=6.3, ss=5.0)
box(ax, 21.5, 1.0, 22.0, 4.0, "navsat_transform (Surface)", "Collapses Drift Covariance Pxx", PURPLE_BG, PURPLE, ls="--", ts=5.9, ss=4.9)

# Arrows
arr(ax, 15.5, 30.1, 21.5, 29.0, "", BLUE)
arr(ax, 15.5, 23.1, 21.5, 26.5, "POSZ", GREEN)
arr(ax, 15.5, 22.0, 21.5, 15.5, "z=-h", GREEN, rad=-0.05)
arr(ax, 15.5, 16.1, 21.5, 13.5, "imu0", TEAL)
arr(ax, 15.5, 9.1, 21.5, 10.5, "twist0", AMBER, ls="--")
arr(ax, 15.5, 10.0, 21.5, 24.5, "vel*", AMBER, ls="--", rad=-0.12)
arr(ax, 15.5, 3.0, 21.5, 3.0, "fix", PURPLE, ls="--")
arr(ax, 32.5, 5.0, 32.5, 8.2, "reset", PURPLE, ls="--")
arr(ax, 43.5, 27.8, 49.5, 27.8, "Rates/\nPWM", BLUE, lw=1.0)
arr(ax, 43.5, 13.5, 49.5, 13.5, "odom/\nTF", TEAL, lw=1.0)
arr(ax, 61.2, 18.8, 43.5, 25.0, "SET_POSITION_TARGET\nmask = 1479", CRIMSON, lw=0.95, rad=0.14, lofs=(-1.5, 1.8))

save(fig, "fig03_sensor_fusion_nav")

# ===========================================================================
# FIG 04: AUSS Mission Operational Flowchart
# ===========================================================================
fig, ax = setup_ax(7.5, 4.1)
ax.text(37.5, 39.4, "AUSS Mission Execution & Failsafe Operational Flowchart",
        ha="center", va="center", fontsize=8.9, fontweight="bold", color=NAVY)

# Main horizontal flow (top)
box(ax, 1.5, 29.0, 11.2, 6.2, "1. Power-On\n& Boot", "4S10P BMS OK\n4-Proc. Health", SLATE_BG, SLATE, ts=6.3, ss=5.0)
box(ax, 15.5, 29.0, 12.2, 6.2, "2. Pre-Dive Gates", "Vac. Hold · Bar30\nTare · Leak=0 · SoC", BLUE_BG, BLUE, ts=6.2, ss=4.95)
box(ax, 30.5, 29.0, 12.0, 6.2, "3. Submerge\n& Patrol", "Depth Hold / Nav2\n6×T200 · Log Data", TEAL_BG, TEAL, ts=6.2, ss=4.95)
box(ax, 45.3, 29.0, 12.2, 6.2, "4. Monitor &\nPerception", "Sonar/Cam · CA-CFAR\nEdge AI Detect*", GREEN_BG, GREEN, ts=6.1, ss=4.9)
box(ax, 60.3, 29.0, 13.0, 6.2, "5. Decision\nGate", "Threat? Leak?\nSoC ≤ 20%? Timeout?", AMBER_BG, AMBER, lw=1.3, ts=6.2, ss=4.9)

arr(ax, 12.7, 32.1, 15.5, 32.1, "", SLATE)
arr(ax, 27.7, 32.1, 30.5, 32.1, "PASS", GREEN)
arr(ax, 42.5, 32.1, 45.3, 32.1, "", TEAL)
arr(ax, 57.5, 32.1, 60.3, 32.1, "", GREEN)
# Loop back nominal
arr(ax, 66.8, 35.2, 36.5, 35.2, "Nominal (Continue Patrol)", TEAL, lw=0.8, rad=0.12, lofs=(0, 1.3))

# Abort / Pre-dive fail
box(ax, 15.5, 19.0, 12.2, 5.2, "ABORT / HOLD", "Log Fault · Surface\nAlert Operator", CRIMSON_BG, CRIMSON, ts=6.2, ss=4.9)
arr(ax, 21.6, 29.0, 21.6, 24.2, "FAIL", CRIMSON)

# Surfacing / Failsafe chain (bottom row)
box(ax, 60.3, 17.5, 13.0, 6.2, "6. Failsafe\nAscent", "Teensy 4.1 Override\nNeutral + VBE* / Buoy.", CRIMSON_BG, CRIMSON, lw=1.2, ts=6.2, ss=4.9)
box(ax, 44.0, 17.5, 13.0, 6.2, "7. Surface Lock\n& Stabilise", "Probe Dry (2 s)\nRoll Settle (≥5 s)", PURPLE_BG, PURPLE, ts=6.2, ss=4.9)
box(ax, 29.5, 17.5, 12.0, 6.2, "8. Telemetry &\nGNSS Fix*", "64-bit SBD (6×120 s)\nCollapses EKF Pxx", PURPLE_BG, PURPLE, ls="--", ts=6.0, ss=4.85)
box(ax, 30.5, 6.5, 14.5, 6.0, "9. Recovery &\nPost-Mission", "Webhook ACK / Tether\nLog Offload · Inspect", GREEN_BG, GREEN, ts=6.2, ss=4.9)
box(ax, 50.0, 6.5, 18.0, 6.0, "Retry / Persistent Alert", "Max 6 Sessions · 12 min\nACK_TIMEOUT Escalation", AMBER_BG, AMBER, ls="--", ts=6.1, ss=4.85)

arr(ax, 66.8, 29.0, 66.8, 23.7, "TRIGGER", CRIMSON)
arr(ax, 60.3, 20.6, 57.0, 20.6, "z < 0.2 m", CRIMSON)
arr(ax, 44.0, 20.6, 41.5, 20.6, "Dry", PURPLE)
arr(ax, 35.5, 17.5, 35.5, 12.5, "ACK / OK", GREEN)
arr(ax, 41.5, 19.0, 50.0, 9.5, "No ACK", AMBER, ls="--", lofs=(2.0, 1.0))
arr(ax, 59.0, 12.5, 40.5, 17.5, "Retry", AMBER, ls="--", rad=-0.12, lofs=(-1.0, -0.5))

ax.text(37.5, 2.5, "*Note: Automated VBE surfacing, sonar AI detection, and Iridium SBD telemetry belong to Scenario C (pending grant & DoT clearance).\nIn Scenario A/B tethered pool trials, Steps 4–8 execute via tether uplink and topside Mission Control.",
        ha="center", va="center", fontsize=5.3, color=GRAY, style="italic")
save(fig, "fig04_operational_flowchart")

# ===========================================================================
# FIG 05: Underwater Acoustic Detection & Perception Workflow
# ===========================================================================
fig, ax = setup_ax(7.6, 3.0)
ax.text(38, 28.4, "Proposed Underwater Acoustic Detection & Perception Workflow [Scenario C — Hardware Pending]",
        ha="center", va="center", fontsize=8.4, fontweight="bold", color=NAVY)

stages = [
    (1.2, 13.5, 12.5, 9.5, "1. Signal\nAcquisition", "FLS / SSS Ping*\n(750 / 1200 kHz)\nPolar Intensity\nI(r, θ)", AMBER_BG, AMBER, "--"),
    (16.2, 13.5, 12.5, 9.5, "2. Preprocessing", "Despeckle Filter\nTime-Varying Gain\nMedwin c(T,S,z)\nCorrection", TEAL_BG, TEAL, "-"),
    (31.2, 13.5, 12.5, 9.5, "3. Feature\nExtraction", "CA-CFAR Detector\n(N=16–32, Pfa≤10⁻³)\nPolar → Cartesian\nRange/Bearing", TEAL_BG, TEAL, "-"),
    (46.2, 13.5, 13.2, 9.5, "4. Detection /\nClassification", "YOLOv8 TensorRT\nFP16 (640×640)*\nClasses: {Clear,\nDiver, Mine, USO}", BLUE_BG, BLUE, "--"),
    (61.9, 13.5, 12.8, 9.5, "5. Decision &\nOutput", "2-bit Threat Code\n(v1.1 62-bit Pack)\nDR Geo-Tag +\nMission Alert", PURPLE_BG, PURPLE, "-"),
]
for x, y, w, h, t, s, fc, ec, ls in stages:
    box(ax, x, y, w, h, t, s, fc, ec, ls=ls, ts=6.4, ss=5.0)
for i in range(4):
    arr(ax, stages[i][0]+stages[i][2], 18.25, stages[i+1][0], 18.25, "", NAVY, lw=1.1)

# Secondary mapping branch
box(ax, 31.2, 3.2, 18.2, 6.2, "3D Mapping Branch (Nav2 / OctoMap)", "TF Chain → PointCloud2 (φ=0, z from EKF)\nClamped Log-Odds Voxel Update\nElevation Uncertainty Δz ≈ 1.7 m @ 10 m", SLATE_BG, SLATE, ts=5.9, ss=4.8)
box(ax, 53.0, 3.2, 21.7, 6.2, "Topside / Telemetry Verification Gate", "SBD / Acoustic Alert Frame (64-bit, 0.13–1.0 s)\nTargets (>95% acc., 30 FPS) NOT YET VALIDATED;\nrequires labelled AUSS sonar dataset!", CRIMSON_BG, CRIMSON, ts=5.9, ss=4.75)

arr(ax, 37.45, 13.5, 37.45, 9.4, "r, θ", SLATE, lw=0.9)
arr(ax, 49.4, 6.3, 53.0, 6.3, "Map", SLATE, lw=0.8)
arr(ax, 68.3, 13.5, 68.3, 9.4, "Flag", PURPLE, lw=0.9)
save(fig, "fig05_acoustic_detection_workflow")

# ===========================================================================
# FIG 06: Internal Pressure-Hull Arrangement (Option A vs Option B, R3.2 CAD)
# ===========================================================================
fig, ax = setup_ax(7.6, 4.0)
ax.text(38, 38.3, "Internal Pressure-Hull Arrangement — Rev R3.2 Option A (400 mm) vs. Option B (500 mm, Recommended)",
        ha="center", va="center", fontsize=8.3, fontweight="bold", color=NAVY)

def draw_hull(y0, L_int, label, col_lbl, sat_note):
    # scale: 100 mm = 9.0 units; start x = 14.0
    sc = 0.088
    x0 = 15.0
    Lt = L_int + 44.0
    ro_h = 65.0 * sc
    ri_h = 60.0 * sc
    # Outer tube wall
    ax.add_patch(Rectangle((x0, y0 - ro_h), Lt*sc, 2*ro_h, fc="#CBD5E1", ec=NAVY, lw=1.0, zorder=2))
    # Clear bore
    ax.add_patch(Rectangle((x0 + 22*sc, y0 - ri_h), L_int*sc, 2*ri_h, fc="white", ec=NAVY, lw=0.7, zorder=3))
    # End-caps (flanges + plugs)
    ax.add_patch(Rectangle((x0 - 10*sc, y0 - 75*sc), 10*sc, 150*sc, fc="#94A3B8", ec=NAVY, lw=0.9, zorder=3))
    ax.add_patch(Rectangle((x0 + Lt*sc, y0 - 75*sc), 10*sc, 150*sc, fc="#94A3B8", ec=NAVY, lw=0.9, zorder=3))
    # Dual O-rings (AS568-245)
    for ox in [x0 + 8*sc, x0 + 16*sc, x0 + (Lt-8)*sc, x0 + (Lt-16)*sc]:
        ax.add_patch(Circle((ox, y0 + ri_h), 0.32, fc=CRIMSON, ec=CRIMSON, zorder=5))
        ax.add_patch(Circle((ox, y0 - ri_h), 0.32, fc=CRIMSON, ec=CRIMSON, zorder=5))
    # M6 Tie-rod lines
    ax.plot([x0 - 16*sc, x0 + (Lt+16)*sc], [y0 + 70*sc, y0 + 70*sc], color=SLATE, lw=0.9, ls="--", zorder=4)
    ax.plot([x0 - 16*sc, x0 + (Lt+16)*sc], [y0 - 70*sc, y0 - 70*sc], color=SLATE, lw=0.9, ls="--", zorder=4)
    # Bays inside bore
    b1_x = x0 + 22*sc
    ax.add_patch(Rectangle((b1_x + 0.3, y0 - ri_h + 0.5), 115*sc, 2*ri_h - 1.0, fc=BLUE_BG, ec=BLUE, lw=0.7, zorder=4))
    ax.text(b1_x + 58*sc, y0, "Bay 1\nPixhawk 6C\nRPi 4 · GbE", ha="center", va="center", fontsize=5.0, color=BLUE, fontweight="bold", zorder=5)
    b2_x = b1_x + 120*sc
    ax.add_patch(Rectangle((b2_x, y0 - ri_h + 0.5), 130*sc, 2*ri_h - 1.0, fc=TEAL_BG, ec=TEAL, lw=0.7, zorder=4))
    ax.text(b2_x + 65*sc, y0, "Bay 2\nJetson + B-32\nPCB-01 / PCB-02", ha="center", va="center", fontsize=5.0, color=TEAL, fontweight="bold", zorder=5)
    b3_x = b2_x + 135*sc
    ax.add_patch(Rectangle((b3_x, y0 - ri_h + 0.5), 140*sc, 2*ri_h - 1.0, fc=AMBER_BG, ec=AMBER, lw=0.7, zorder=4))
    ax.text(b3_x + 70*sc, y0, "Bay 3\n4S10P Pack\n+ 6× ESCs", ha="center", va="center", fontsize=5.0, color=AMBER, fontweight="bold", zorder=5)
    if L_int > 420:
        b4_x = b3_x + 145*sc
        rem = (L_int - 405)*sc
        ax.add_patch(Rectangle((b4_x, y0 - ri_h + 0.5), rem, 2*ri_h - 1.0, fc=GREEN_BG, ec=GREEN, lw=0.8, ls="--", zorder=4))
        ax.text(b4_x + rem/2, y0, "+100 mm\nVBE / BMS\nBNO085\nGrowth", ha="center", va="center", fontsize=4.7, color=GREEN, fontweight="bold", zorder=5)
    # Dimension arrow
    ax.annotate("", xy=(x0 + 22*sc, y0 - ro_h - 1.55), xytext=(x0 + (22+L_int)*sc, y0 - ro_h - 1.55),
                arrowprops=dict(arrowstyle="<->", color=NAVY, lw=0.75))
    ax.text(x0 + (22 + L_int/2)*sc, y0 - ro_h - 2.95, f"L_clear = {L_int:.0f} mm (Tube = {Lt:.0f} mm, Ø130 OD / Ø120 ID, t = 5.0 mm)",
            ha="center", va="center", fontsize=5.2, color=NAVY, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.92), zorder=7)
    ax.text(1.5, y0 + 1.0, label, ha="left", va="center", fontsize=6.4, fontweight="bold", color=col_lbl)
    ax.text(1.5, y0 - 2.3, sat_note, ha="left", va="center", fontsize=5.0, color=SLATE, linespacing=1.2)

draw_hull(29.8, 400.0, "OPTION A (R3.1)\n400 mm Baseline", CRIMSON, "100% Saturated\nNo room for VBE,\nBMS or wiring\nTie-rod: 495 mm")
draw_hull(12.2, 500.0, "OPTION B (R3.2)\n500 mm Rec.", GREEN, "+25% Bay Volume\nSF_KD50 = 6.40\n(100 m) — Pass!\nTube: 544 mm")

# Legend strip
ax.text(38, 1.5, "Red dots = Dual radial AS568-245 O-rings (3.18% stretch, 18.4% squeeze, 80–90A NBR)   |   Dashed grey = 4× M6 316L tie-rods   |   Al 6061-T6 Type III Hard Anodised (50 µm)",
        ha="center", va="center", fontsize=5.1, color=GRAY, style="italic")
save(fig, "fig06_pressure_hull_layout")

# ===========================================================================
# FIG 07: System-Level Data Flowchart
# ===========================================================================
fig, ax = setup_ax(7.6, 3.6)
ax.text(38, 34.4, "AUSS System-Level Information & Data Flow Diagram (Rates, Buses & Freshness States)",
        ha="center", va="center", fontsize=8.6, fontweight="bold", color=NAVY)

cols = [
    (1.5, "SENSORS"),
    (20.0, "PROCESSING"),
    (40.0, "DECISION & CONTROL"),
    (59.0, "ACTUATION / OUTPUT"),
]
for cx, ch in cols:
    ax.text(cx + 7.5, 31.3, ch, ha="center", va="center", fontsize=6.5, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.25", fc=SLATE_BG, ec=SLATE, lw=0.6))

# Column 1
box(ax, 1.5, 24.0, 14.5, 5.2, "Depth & Attitude", "Bar30 (I²C2, 0.2 mbar)\nIMU/Mag · BNO085 (I²C7)", BLUE_BG, BLUE, ts=6.0, ss=4.8)
box(ax, 1.5, 16.8, 14.5, 5.2, "Optical / Sonar*", "Cam (USB/Eth) · FLS*\nPing2* · PMW3901*", TEAL_BG, TEAL, ts=6.0, ss=4.8)
box(ax, 1.5, 9.6, 14.5, 5.2, "Health & Safety", "PM02 · RS1 Shunt · Leak\nBME280 (P/RH/T) · Reed", CRIMSON_BG, CRIMSON, ts=6.0, ss=4.8)
box(ax, 1.5, 2.4, 14.5, 5.2, "GNSS / Surface*", "u-blox UART · Dry Probe\n(Surface Fix Only)", PURPLE_BG, PURPLE, ls="--", ts=6.0, ss=4.8)

# Column 2
box(ax, 20.0, 23.0, 15.5, 6.2, "ArduSub EKF3", "Pixhawk 6C · NED/FRD\nAttitude, Depth, Velocity", BLUE_BG, BLUE, ts=6.2, ss=4.85)
box(ax, 20.0, 14.0, 15.5, 6.6, "Jetson ROS 2 Stack", "robot_localization (30 Hz)\nCA-CFAR + YOLOv8*\nNVMe Bag Logging", TEAL_BG, TEAL, ts=6.1, ss=4.8)
box(ax, 20.0, 4.0, 15.5, 7.2, "Teensy 4.1 Monitor", "PCB-02 CIB · micro-ROS\nCoulomb / SoC · Leak\n64-bit Telemetry Codec", CRIMSON_BG, CRIMSON, ts=6.1, ss=4.8)

# Column 3
box(ax, 40.0, 22.0, 15.0, 7.2, "Flight Control Loop", "Depth Hold / PID (100 Hz)\nAP_Motors6DOF (Rank 5)\nPWM 1100–1900 µs", BLUE_BG, BLUE, ts=6.1, ss=4.8)
box(ax, 40.0, 13.0, 15.0, 6.6, "Nav2 & Alert Logic", "MAVROS Bridge (mask 1479)\nThreat Priority Queue\nFreshness Metadata", PURPLE_BG, PURPLE, ts=6.1, ss=4.8)
box(ax, 40.0, 4.0, 15.0, 6.6, "Failsafe State Mach.", "SoC ≤ 20% / Heartbeat Loss\n0.2 m Surface Lock\n6×120 s Retry Loop", CRIMSON_BG, CRIMSON, ts=6.0, ss=4.8)

# Column 4
box(ax, 59.0, 22.0, 15.5, 7.2, "6× T200 Thrusters", "3 CW + 3 CCW + 2× LEDs\n(CH7 PWM Dimming)", GREEN_BG, GREEN, ts=6.1, ss=4.85)
box(ax, 59.0, 13.0, 15.5, 6.6, "Mission Control UI", "GbE Tether (≤80 Mb/s)\nLIVE/DELAYED/STALE/\nUNAVAILABLE/SIMULATED", PURPLE_BG, PURPLE, ts=6.0, ss=4.7)
box(ax, 59.0, 4.0, 15.5, 6.6, "VBE* & Iridium SBD*", "Hydraulic Pump/Valve\nMO ≤340 B (v1.1 62-bit)\nHTTP Webhook ACK", AMBER_BG, AMBER, ls="--", ts=6.0, ss=4.75)

# Arrows
arr(ax, 16.0, 26.6, 20.0, 26.6, "", BLUE)
arr(ax, 16.0, 25.0, 20.0, 18.5, "", BLUE, rad=-0.08)
arr(ax, 16.0, 19.4, 20.0, 17.5, "", TEAL)
arr(ax, 16.0, 12.2, 20.0, 8.8, "", CRIMSON)
arr(ax, 16.0, 13.2, 20.0, 24.0, "Leak", CRIMSON, lw=0.65, ls=":", rad=-0.12)
arr(ax, 16.0, 5.0, 20.0, 6.2, "", PURPLE, ls="--")

arr(ax, 35.5, 26.1, 40.0, 26.1, "state", BLUE)
arr(ax, 35.5, 17.0, 40.0, 16.5, "pose/\ncls", TEAL)
arr(ax, 35.5, 7.3, 40.0, 7.3, "fault/\nSoC", CRIMSON)
arr(ax, 47.5, 19.6, 47.5, 22.0, "cmd", PURPLE, lw=0.8)
arr(ax, 47.5, 10.6, 47.5, 13.0, "ovrd", CRIMSON, lw=0.8)

arr(ax, 55.0, 25.6, 59.0, 25.6, "PWM", GREEN)
arr(ax, 55.0, 16.3, 59.0, 16.3, "JSON/\nMJPEG", PURPLE)
arr(ax, 55.0, 7.3, 59.0, 7.3, "AT/\nGPIO", AMBER, ls="--")
save(fig, "fig07_system_dataflow")

# ===========================================================================
# FIG 08: Mechanical-Electrical Subsystem Integration Schematic
# ===========================================================================
fig, ax = setup_ax(7.6, 3.9)
ax.text(38, 37.3, "Mechanical–Electrical Subsystem Integration, Sealing, Thermal & Galvanic Boundary",
        ha="center", va="center", fontsize=8.5, fontweight="bold", color=NAVY)

# Wet Zone vs Dry Zone background
ax.add_patch(FancyBboxPatch((1.2, 3.0), 73.6, 32.0, boxstyle="round,pad=0.2,rounding_size=1.2",
                            fc="#E0F2FE", ec="#0284C7", lw=1.0, ls="-", zorder=0))
ax.text(6.8, 33.4, "WET / FLOODED FAIRING ZONE\n(Seawater, 1.01 MPa @ 100 m)", ha="left", va="center", fontsize=5.8, fontweight="bold", color="#0369A1")

# Pressure Hull Shell (Dry Interior)
ax.add_patch(FancyBboxPatch((19.0, 8.2), 38.0, 20.5, boxstyle="round,pad=0.1,rounding_size=1.0",
                            fc="#FFFFFF", ec=NAVY, lw=2.4, zorder=2))
ax.text(38.0, 27.1, "DRY 1-ATM PRESSURE HULL  (Al 6061-T6 · Ø130/Ø120 mm · 50 µm Type III Anodised)",
        ha="center", va="center", fontsize=4.8, fontweight="bold", color=NAVY, zorder=4)

# Inside dry hull blocks
box(ax, 21.0, 17.5, 11.2, 7.4, "Heat-Dissipating\nElectronics", "Jetson (15 W) +\n6× ESCs (8–15 W)\nTotal ≈ 30–40 W", TEAL_BG, TEAL, ts=5.9, ss=4.75)
box(ax, 34.0, 17.5, 11.0, 7.4, "Avionics & PCBs", "Pixhawk 6C · RPi4\nPCB-01 & PCB-02\nStar Ground", BLUE_BG, BLUE, ts=5.9, ss=4.75)
box(ax, 46.8, 17.5, 8.4, 7.4, "4S10P Pack\n+ BMS", "35 Ah · XT90\nNTC Monitor\nPRV / Desiccant", AMBER_BG, AMBER, ts=5.7, ss=4.65)
# Thermal bridge strip touching hull wall
ax.add_patch(Rectangle((20.4, 8.5), 12.4, 2.4, fc="#475569", ec=NAVY, lw=0.8, zorder=4))
ax.text(26.6, 9.7, "Al 6061 Plate B-32\n(6 W/mK Gap Pad)", ha="center", va="center", fontsize=4.3, color="white", fontweight="bold", zorder=5)
arr(ax, 26.6, 17.5, 26.6, 10.9, "Conductive\nHeat Path", CRIMSON, lw=1.0)
arr(ax, 26.6, 8.5, 26.6, 4.0, "to Seawater\nSink", CRIMSON, lw=0.9)

# Hull environmental safety bar
box(ax, 34.0, 10.0, 21.2, 5.2, "Internal Safety & Sealing Monitors", "BME280 (P/RH/T) · Hull PRV (B-60) · 2× Desiccant\nDual Radial AS568-245 O-Rings (80–90A NBR)", GREEN_BG, GREEN, ts=5.6, ss=4.65)

# External Wet Hardware
box(ax, 2.4, 19.5, 12.2, 7.2, "Nose Payload", "Acrylic Dome\nIMX322 / D-01 Cam\n2× Lumen LEDs\nBar30 · FLS*", BLUE_BG, BLUE, ts=6.0, ss=4.7)
box(ax, 2.4, 9.5, 12.2, 7.2, "6× T200 Thrusters", "THR01 (92 mm arm)\nTHR02 (65 mm arm)\nPETG-CF / Al 6061\n4× M6×495 Tie-Rods", GREEN_BG, GREEN, ts=5.9, ss=4.65)
box(ax, 61.2, 20.5, 12.2, 7.2, "SATCOM Mast*", "GRP Radome Ø70 ID\n7 mm wall · A-24 PA66\nIsolating Collar\n(CG_Y +9.4 mm!)", PURPLE_BG, PURPLE, ls="--", ts=5.9, ss=4.6)
box(ax, 61.2, 9.5, 12.2, 7.2, "Tether & Fairing", "5-Seg. ASA Fairing\nEXT08 Pods (0.64 L)\nBuoy. Deficit: -6 kgf\n→ Foam Required!", AMBER_BG, AMBER, ts=5.9, ss=4.65)

# Penetrator callouts on hull walls
for py, txt in [(23.0, "M10\nWetLink"), (13.0, "M10\nPotted")]:
    ax.add_patch(Rectangle((17.8, py-1.3), 2.4, 2.6, fc=AMBER, ec=NAVY, lw=0.7, zorder=5))
    ax.text(19.0, py-2.2, txt, ha="center", va="top", fontsize=4.2, color=NAVY, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec=AMBER, lw=0.45, alpha=0.95), zorder=6)
for py, txt in [(24.0, "Mast\nFeed*"), (13.0, "Tether\nM10")]:
    ax.add_patch(Rectangle((55.8, py-1.3), 2.4, 2.6, fc=AMBER, ec=NAVY, lw=0.7, zorder=5))
    ax.text(57.0, py-2.2, txt, ha="center", va="top", fontsize=4.2, color=NAVY, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec=AMBER, lw=0.45, alpha=0.95), zorder=6)

arr(ax, 14.6, 23.0, 17.8, 23.0, "Cam/LED", BLUE, lw=0.8)
arr(ax, 14.6, 13.0, 17.8, 13.0, "3-ph U/V/W", GREEN, lw=0.8)
arr(ax, 58.2, 24.0, 61.2, 24.0, "Coax", PURPLE, lw=0.8, ls="--")
arr(ax, 58.2, 13.0, 61.2, 13.0, "Eth", AMBER, lw=0.8)

ax.text(38, 1.5, "Galvanic Isolation Stack: 50 µm Type III Hard Anodise + PTFE/PA66 Washers + Tef-Gel + CBL03 Bushings (Target >1 MΩ continuity break post-torque).   *Scenario C pending.",
        ha="center", va="center", fontsize=5.2, color=NAVY, fontweight="bold")
save(fig, "fig08_mech_elec_integration")

print("ALL 8 TECHNICAL DIAGRAMS COMPLETE.")
