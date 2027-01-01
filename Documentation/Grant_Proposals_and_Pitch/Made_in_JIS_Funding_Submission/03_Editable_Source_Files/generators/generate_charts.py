# -*- coding: utf-8 -*-
"""Generate 6 high-resolution (300 DPI) engineering & financial charts for AUSS Made in JIS."""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    CHART_DIR, CH_BUDGET_COMP, CH_BUDGET_DONUT, CH_BRIDGE,
    CH_GANTT, CH_PROGRESS, CH_ENDURANCE,
    HEX_NAVY, HEX_OCEAN, HEX_TEAL, HEX_CYAN, HEX_GOLD,
    HEX_GREEN, HEX_YELLOW, HEX_RED, HEX_MUTED, HEX_BORDER, HEX_PANEL,
    BUDGET_CATEGORIES_3L, FINANCE, fmt_inr
)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": HEX_BORDER,
    "axes.linewidth": 0.8,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

def make_budget_comparison():
    fig, ax = plt.subplots(figsize=(7.6, 3.6), dpi=300)
    labels = [
        "Old BOM Rev B\n(Defense Scope)\n[REJECTED]",
        "Stage-2 Rev C\n(Onboard Jetson\n+ 4S10P) [OPT.]",
        "Made in JIS Req.\nScenario B\n[PROPOSED]",
        "Old Cat A\nBench Only\n[INCOMPLETE]",
        "Scenario A\nCore B.Tech\n[BASELINE]",
    ]
    values = [23.095, 3.747, 3.000, 2.349, 2.288]  # ₹ Lakhs
    bar_colors = ["#B83232", "#5B6B7F", "#0E7C86", "#B7791F", "#123B66"]

    y = np.arange(len(labels))
    bars = ax.barh(y, values, color=bar_colors, height=0.58, edgecolor="none", zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.8, fontweight="bold", color=HEX_NAVY)
    ax.invert_yaxis()
    ax.set_xlabel("Total Estimated Cash Budget (₹ Lakhs)", fontsize=8.5, fontweight="bold", color=HEX_NAVY)
    ax.set_xlim(0, 27.5)
    ax.grid(axis="x", linestyle="--", linewidth=0.5, color=HEX_BORDER, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    exact_txt = [
        "₹23,09,540  (incl. ₹11.2L sonar + 15% cont.)",
        "₹3,74,702  (incl. Jetson 8GB + 4S10P + 5%)",
        "₹3,00,000  ★ Made in JIS Request",
        "₹2,34,860  (0 thrusters / 0 hull / 0 battery)",
        "₹2,28,837  (6-DOF domestic build + 5% cont.)",
    ]
    for bar, val, txt in zip(bars, values, exact_txt):
        ax.text(val + 0.35, bar.get_y() + bar.get_height()/2, txt,
                va="center", ha="left", fontsize=7.2,
                fontweight="bold" if "Made in JIS" in txt else "normal",
                color=HEX_TEAL if "Made in JIS" in txt else HEX_NAVY)

    ax.axvline(3.0, color=HEX_TEAL, linestyle=":", linewidth=1.2, zorder=2)
    ax.set_title("AUSS Budget Reconciliation — Historical Baselines vs. ₹3,00,000 Made in JIS Request",
                 fontsize=9.6, fontweight="bold", color=HEX_NAVY, pad=10, loc="left")
    ax.text(0, -0.18, "Note: Institutional lab assets worth ₹65,900 (17 tools) are borrowed at ₹0 cash outlay and excluded from cash totals. Source: AUSS Verified BOM (17 Dec 2026).",
            transform=ax.transAxes, fontsize=6.2, color=HEX_MUTED, style="italic")
    fig.tight_layout()
    fig.savefig(CH_BUDGET_COMP, dpi=300, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)

def make_budget_donut():
    fig, (ax, ax_leg) = plt.subplots(1, 2, figsize=(7.6, 3.85), dpi=300,
                                      gridspec_kw={"width_ratios": [1.05, 1.35]})
    names = [c[0] for c in BUDGET_CATEGORIES_3L]
    vals = [c[1] for c in BUDGET_CATEGORIES_3L]
    cols = [c[2] for c in BUDGET_CATEGORIES_3L]
    total = sum(vals)

    wedges, _ = ax.pie(
        vals, colors=cols, startangle=140, counterclock=False,
        wedgeprops=dict(width=0.44, edgecolor="white", linewidth=1.3),
    )
    ax.text(0, 0.06, "₹3,00,000", ha="center", va="center", fontsize=11.5, fontweight="bold", color=HEX_NAVY)
    ax.text(0, -0.12, "Total Request\n(Incl. 5.1% Reserve)", ha="center", va="center", fontsize=6.5, color=HEX_MUTED)
    ax.set_aspect("equal")

    ax_leg.axis("off")
    y_pos = np.linspace(0.95, 0.05, len(names))
    ax_leg.text(0.0, 1.03, "Category-Wise Allocation (₹3,00,000 Exact)", fontsize=8.8, fontweight="bold", color=HEX_NAVY)
    for y, n, v, col in zip(y_pos, names, vals, cols):
        pct = v / total * 100
        rect = mpatches.FancyBboxPatch((0.0, y - 0.022), 0.04, 0.044,
                                       boxstyle="round,pad=0.005", facecolor=col, edgecolor="none")
        ax_leg.add_patch(rect)
        ax_leg.text(0.06, y, n, va="center", ha="left", fontsize=6.85, color=HEX_NAVY)
        ax_leg.text(0.99, y, f"{fmt_inr(v)} ({pct:.1f}%)", va="center", ha="right",
                    fontsize=6.7, fontweight="bold", color=HEX_NAVY)
    ax_leg.set_xlim(0, 1.02)
    ax_leg.set_ylim(0, 1.08)

    fig.suptitle("AUSS ₹3,00,000 Funding Distribution — Enhanced Research Prototype (Scenario B)",
                 fontsize=9.8, fontweight="bold", color=HEX_NAVY, y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(CH_BUDGET_DONUT, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)

def make_bridge_chart():
    fig, ax = plt.subplots(figsize=(7.6, 3.55), dpi=300)
    steps = [
        ("Scenario A\nCore Build", 228836.50, True, HEX_OCEAN),
        ("+ Pixhawk 6C\n& PM02 V3", 20674.00, False, HEX_TEAL),
        ("+ BR D-01\nHD Camera", 12234.81, False, HEX_TEAL),
        ("+ 4L PCB\nFabrication", 11000.00, False, "#1F6E8C"),
        ("+ PCB ICs &\nMG 422B", 10680.00, False, "#1F6E8C"),
        ("+ 4× WetLink\nM10 Seals", 7111.69, False, "#29B6D1"),
        ("+ 4S6P Pack\n(+8 Cells)", 5192.00, False, "#2E8B57"),
        ("+ PJRC Eth.\n& Reserve", 4271.00, False, HEX_GOLD),
        ("Made in JIS\nRequest", 300000.00, True, HEX_NAVY),
    ]
    running = 0
    x = np.arange(len(steps))
    for i, (lbl, val, is_total, col) in enumerate(steps):
        if is_total:
            bottom = 0
            height = val
            running = val
        else:
            bottom = running
            height = val
            running += val
        ax.bar(i, height, bottom=bottom, width=0.62, color=col, edgecolor="white", linewidth=0.6, zorder=3)
        if is_total:
            ax.text(i, height + 5000, f"₹{val/1000:.1f}k", ha="center", va="bottom",
                    fontsize=7.0, fontweight="bold", color=HEX_NAVY)
        else:
            ax.text(i, bottom + height + 3800, f"+₹{val/1000:.1f}k", ha="center", va="bottom",
                    fontsize=6.3, fontweight="bold", color=col)
        if i < len(steps) - 1:
            ax.plot([i + 0.31, i + 0.69], [running, running], color=HEX_MUTED, linestyle="--", linewidth=0.6, zorder=2)

    ax.set_xticks(x)
    ax.set_xticklabels([s[0] for s in steps], fontsize=6.4, color=HEX_NAVY)
    ax.set_ylim(0, 345000)
    ax.yaxis.set_major_formatter(lambda v, _: f"₹{v/100000:.1f}L")
    ax.tick_params(axis="y", labelsize=7.2, colors=HEX_MUTED)
    ax.grid(axis="y", linestyle="--", linewidth=0.5, color=HEX_BORDER, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title("Value Bridge: From Scenario A (₹2.29L) to Made in JIS Enhanced Prototype (₹3.00L)",
                 fontsize=9.4, fontweight="bold", color=HEX_NAVY, loc="left", pad=10)
    ax.text(0.01, 0.90, "Historical shorthand: ~₹2.30L → Revised Request: ₹3.00L (+₹70,000)\nExact bridge vs. Scenario A (₹2,28,837): +₹71,163 (all engineering-justified upgrades)",
            transform=ax.transAxes, fontsize=6.5, color=HEX_NAVY,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=HEX_PANEL, edgecolor=HEX_BORDER, lw=0.6))
    fig.tight_layout()
    fig.savefig(CH_BRIDGE, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)

def make_gantt_roadmap():
    fig, ax = plt.subplots(figsize=(7.8, 3.8), dpi=300)
    tasks = [
        ("WP1: Vendor Quotes, R3.1 Fix & PCB Review (M0)", 0, 2, HEX_NAVY, "Gate 1"),
        ("WP2: Wave 1 Procurement (FC, RPi4, Teensy, Sensors)", 1, 2.5, HEX_OCEAN, ""),
        ("WP3: Dry Bench Bring-Up & ArduSub Setup (M1)", 2, 5, HEX_TEAL, ""),
        ("WP4: Custom 4L PCB Fab, Assembly & Bench Test", 3, 5, "#1F6E8C", ""),
        ("WP5: Sensor, Camera & 30 m Tether Integration (M2)", 5, 5, "#29B6D1", ""),
        ("WP6: Single-Thruster Tank & Current Gate (M3)", 8, 4, HEX_GOLD, "HOLD GATE"),
        ("WP7: Wave 2 Procurement (5× Thrusters, 4S6P Pack)", 11, 2.5, HEX_OCEAN, ""),
        ("WP8: 6061-T6 Hull CNC, Anodising & ASA 3D Printing", 10, 5, "#4A6FA5", ""),
        ("WP9: 150 m Hydrostatic Proof & Vacuum Test (M4)", 14.5, 3.5, HEX_RED, "SAFETY GATE"),
        ("WP10: Full Assembly, Ballast & Dry Checkout (M5)", 16, 4, "#2E8B57", ""),
        ("WP11: Controlled Tank Trials & Performance Eval", 19.5, 3, HEX_GREEN, ""),
        ("WP12: Final Documentation, Thesis & Paper (M6)", 20, 4, HEX_NAVY, "FINAL"),
    ]
    y = np.arange(len(tasks))
    for i, (name, start, dur, col, badge) in enumerate(tasks):
        ax.barh(i, dur, left=start, height=0.60, color=col, edgecolor="white", linewidth=0.6, zorder=3)
        if badge:
            ax.text(start + dur + 0.25, i, badge, va="center", ha="left", fontsize=5.8,
                    fontweight="bold", color=col,
                    bbox=dict(boxstyle="round,pad=0.18", facecolor="#F8FAFC", edgecolor=col, lw=0.6))
        else:
            ax.text(start + dur / 2, i, f"W{int(start)}–W{int(round(start+dur))}",
                    va="center", ha="center", fontsize=5.4, color="white", fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels([t[0] for t in tasks], fontsize=6.6, color=HEX_NAVY)
    ax.invert_yaxis()
    ax.set_xlim(0, 26.8)
    ax.set_xticks(range(0, 25, 2))
    ax.set_xticklabels([f"W{w}" for w in range(0, 25, 2)], fontsize=7.0, color=HEX_NAVY)
    ax.set_xlabel("Weeks from Funding Release (W0) — Conditional on Grant Approval", fontsize=7.8, fontweight="bold", color=HEX_NAVY)
    ax.grid(axis="x", linestyle="--", linewidth=0.5, color=HEX_BORDER, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Funding tranche bands
    for tr_start, tr_end, tr_lbl, tr_col in [
        (0, 8, "Tranche 1 (40%): ₹1.20L", "#E6F4F8"),
        (8, 16, "Tranche 2 (40%): ₹1.20L", "#FEF5E7"),
        (16, 24, "Tranche 3 (20%): ₹0.60L", "#E6F4EC"),
    ]:
        ax.axvspan(tr_start, tr_end, color=tr_col, alpha=0.38, zorder=0)
        ax.text((tr_start + tr_end)/2, -0.82, tr_lbl, ha="center", va="bottom",
                fontsize=6.4, fontweight="bold", color=HEX_NAVY)

    ax.set_ylim(len(tasks) - 0.3, -1.15)
    ax.set_title("AUSS 24-Week Implementation, Safety Gates & Funding-Linked Milestone Roadmap",
                 fontsize=9.2, fontweight="bold", color=HEX_NAVY, loc="left", pad=16)
    fig.tight_layout()
    fig.savefig(CH_GANTT, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)

def make_progress_matrix():
    fig, ax = plt.subplots(figsize=(7.6, 3.35), dpi=300)
    categories = [
        "Requirements & Literature (54 Refs)",
        "System Architecture & Handbook Rev 8",
        "Analytical Physics & 56-Eq Validation",
        "Mechanical CAD (Rev R3.1, 84 Parts)",
        "Custom 4L PCB CAD (ERC/DRC=0)",
        "PC Software, Codec & C2 Dashboard",
        "BOM Audit & Funding Proposals",
        "Physical Procurement & Fabrication",
        "Waterproofing & Tank Trials",
    ]
    # Maturity % (honest status — 0% physical hardware as of 19 Dec 2026)
    pct = [100, 100, 95, 90, 85, 80, 95, 0, 0]
    cols = [
        HEX_GREEN, HEX_GREEN, HEX_GREEN, HEX_TEAL, HEX_YELLOW,
        HEX_YELLOW, HEX_GREEN, HEX_RED, HEX_RED
    ]
    status_lbl = [
        "Completed (100%)", "Completed (100%)", "Completed (95% — open EVR)",
        "Digital PASS — Review Gate (90%)", "CAD Ready — GNIT Review (85%)",
        "PC Simulated Only (80%)", "Completed — Audited (95%)",
        "Pending Funding (₹0 Spent)", "Planned Post-Funding (0%)",
    ]
    y = np.arange(len(categories))
    ax.barh(y, [100]*len(categories), color=HEX_PANEL, height=0.58, edgecolor=HEX_BORDER, linewidth=0.4, zorder=1)
    ax.barh(y, pct, color=cols, height=0.58, edgecolor="none", zorder=2)
    ax.set_yticks(y)
    ax.set_yticklabels(categories, fontsize=7.0, fontweight="bold", color=HEX_NAVY)
    ax.invert_yaxis()
    ax.set_xlim(0, 146)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=7.0, color=HEX_MUTED)
    for i, (p, s, c) in enumerate(zip(pct, status_lbl, cols)):
        ax.text(102, i, s, va="center", ha="left", fontsize=6.5, fontweight="bold", color=c)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title("AUSS Verified Development Maturity — Clear Separation of Digital vs. Physical Progress",
                 fontsize=9.2, fontweight="bold", color=HEX_NAVY, loc="left", pad=8)
    fig.tight_layout()
    fig.savefig(CH_PROGRESS, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)

def make_endurance_chart():
    fig, ax = plt.subplots(figsize=(7.2, 3.0), dpi=300)
    labels = [
        "Legacy Target\n(Master Spec — Infeasible\nin Ø120 mm Hull)",
        "4S10P (504 Wh nom.)\nCore Hotel Only\n(0 Propulsion)",
        "4S10P (504 Wh nom.)\nFull Payload Hotel\n(0 Propulsion)",
        "4S6P (302 Wh nom., ScB)\nCore Hotel Only\n(0 Propulsion)",
        "4S10P (504 Wh nom.)\nMission w/ Propulsion\n(0.5 m/s Ref)",
        "4S6P (302 Wh nom., ScB)\nLight Pool Mission\n(Est. Target)",
    ]
    vals = [18.0, 8.12, 5.31, 4.87, 3.08, 2.50]
    cols = ["#CBD5E1", HEX_TEAL, "#1F6E8C", HEX_OCEAN, HEX_GOLD, "#2E8B57"]
    y = np.arange(len(labels))
    bars = ax.barh(y, vals, color=cols, height=0.56, edgecolor=HEX_NAVY, linewidth=0.3, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=6.8, color=HEX_NAVY)
    ax.invert_yaxis()
    ax.set_xlim(0, 21.5)
    ax.set_xlabel("Analytical Estimated Runtime to 80% DoD (Hours) — NOT Yet Experimentally Verified", fontsize=7.5, fontweight="bold", color=HEX_NAVY)
    ax.grid(axis="x", linestyle="--", linewidth=0.5, color=HEX_BORDER, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    notes = [
        "18.0 h (needs ~1,708 Wh)",
        "8.12 h (49.6 W load)",
        "5.31 h (75.9 W load)",
        "~4.87 h (ScB 21 Ah pack)",
        "3.08 h (1.36–5.07 h band)",
        "~2.0–3.0 h (tank hovering)",
    ]
    for b, v, n in zip(bars, vals, notes):
        ax.text(v + 0.25, b.get_y() + b.get_height()/2, n, va="center", ha="left", fontsize=6.5, fontweight="bold", color=HEX_NAVY)
    ax.set_title("AUSS Analytical Endurance Comparison — Design Targets vs. Battery Energy Reality",
                 fontsize=9.1, fontweight="bold", color=HEX_NAVY, loc="left", pad=8)
    fig.tight_layout()
    fig.savefig(CH_ENDURANCE, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)

if __name__ == "__main__":
    make_budget_comparison()
    make_budget_donut()
    make_bridge_chart()
    make_gantt_roadmap()
    make_progress_matrix()
    make_endurance_chart()
    print("All 6 charts generated successfully in:", CHART_DIR)
