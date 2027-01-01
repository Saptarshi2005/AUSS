#!/usr/bin/env python3
"""
AUSS — Unified Mathematical Verification & Dataset Generator (ACMESGA 2K27)
Independently computes and cross-checks ALL analytical, structural, acoustic,
navigation, propulsion, energy, buoyancy, telemetry, and cost models across:
  - Rev 8.0 Master Handbook (AUSS-MERH-001, 01 Nov 2026)
  - Rev C Electrical & Budget Audit (17 Dec 2026)
  - Rev R3.2 Mechanical Audit (25 Dec 2026)

Data origin labels are explicit on every block: CALCULATED, ESTIMATED, SIMULATED.
Zero experimental hardware measurements exist (INR 0 spent; Appendix K empty).
"""
import csv
import json
import math
import os
import random
import numpy as np

BASE = "/Users/saptarshimajumder/Desktop/AUSS/ACMESGA_2K27_Research_Paper/04_Mathematical_Models_and_Data"
DATA = os.path.join(BASE, "data")
os.makedirs(DATA, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. FUNDAMENTAL CONSTANTS
# ---------------------------------------------------------------------------
RHO_SW = 1025.0          # kg/m^3 seawater
RHO_FW = 1000.0          # kg/m^3 freshwater
G_STD = 9.80665          # m/s^2 standard gravity (Rev 8.0)
G_R32 = 9.81             # m/s^2 rounded gravity (R3.2)

# Al 6061-T6 nominal properties (ASM / MMPDS)
E_AL = 68.9e9            # Pa
NU_AL = 0.33
SY_AL = 276.0e6          # Pa
SU_AL = 310.0e6          # Pa
RHO_AL = 2700.0          # kg/m^3

# Hull geometry
RI = 0.060               # 120.00 mm ID
T_WALL = 0.005           # 5.00 mm wall
RO = RI + T_WALL         # 130.00 mm OD
RM = 0.5 * (RI + RO)     # 62.50 mm mean radius
DO = 2.0 * RO            # 130.00 mm
DM = 2.0 * RM            # 125.00 mm
L_OPT_A = 0.400          # Option A (R3.1/R3.2 baseline clear length)
L_OPT_B = 0.500          # Option B (recommended VBE-accommodating clear length)

out = {
    "meta": {
        "project": "AUSS — Autonomous Underwater Surveillance Submarine",
        "conference": "ACMESGA 2K27",
        "date": "2026-12-25",
        "hardware_status": "Pre-fabrication (INR 0 physical spend; 0 measured wet/bench records)",
    }
}

# ---------------------------------------------------------------------------
# 2. HYDROSTATICS & PRESSURE-HULL MECHANICS (RECONCILING REV 8.0 vs R3.2)
# ---------------------------------------------------------------------------
def p_wt_outer(t, Do, L, E=E_AL, nu=NU_AL):
    """Standard Windenburg-Trilling (US EMB) formula using OUTER diameter Do."""
    return 2.42 * E * (t / Do) ** 2.5 / ((1.0 - nu ** 2) ** 0.75 * (L / Do - 0.45 * (t / Do) ** 0.5))

def p_wt_mean(t, Dm, L, E=E_AL, nu=NU_AL):
    """Variant Windenburg-Trilling formula using MEAN diameter Dm (used in R3.2)."""
    return 2.42 * E * (t / Dm) ** 2.5 / ((1.0 - nu ** 2) ** 0.75 * (L / Dm - 0.45 * (t / Dm) ** 0.5))

def p_timoshenko_min(t, Rm, L, E=E_AL, nu=NU_AL):
    """Timoshenko / von Mises simply-supported cylinder critical external pressure."""
    lam = math.pi * Rm / L
    best_n, best_p = 2, 1e30
    for n in range(2, 15):
        t1 = (E * t / Rm) * (lam ** 4) / ((n ** 2 - 1.0 + 0.5 * lam ** 2) * (n ** 2 + lam ** 2) ** 2)
        t2 = (E * t ** 3 / (12.0 * (1.0 - nu ** 2) * Rm ** 3)) * (n ** 2 - 1.0 + lam ** 2)
        if t1 + t2 < best_p:
            best_p = t1 + t2
            best_n = n
    return best_p, best_n

def p_long_tube(t, Dm, E=E_AL, nu=NU_AL):
    return 2.0 * E / (1.0 - nu ** 2) * (t / Dm) ** 3

def lame_exact(P, ri, ro):
    """Exact signed Lamé stresses (tension positive, compression negative)."""
    k = ro ** 2 / (ro ** 2 - ri ** 2)
    sig_th_i = -2.0 * P * k
    sig_th_o = -P * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)
    sig_z = -P * k
    sig_r_i = 0.0
    sig_r_o = -P
    vm_i = math.sqrt(0.5 * ((sig_th_i - sig_z) ** 2 + (sig_z - sig_r_i) ** 2 + (sig_r_i - sig_th_i) ** 2))
    # Exact Hooke's law radial displacement at outer wall r = ro:
    # u_o / ro = (1/E) * [sig_th_o - nu * (sig_r_o + sig_z)]
    u_o = (ro / E_AL) * (sig_th_o - NU_AL * (sig_r_o + sig_z))
    # Incorrect R3.2 sign comparison (for reconciliation documentation):
    u_o_r32_err = -(ro / E_AL) * (abs(sig_th_o) - NU_AL * (abs(sig_z) - P))
    # Axial strain
    eps_z = (sig_z - NU_AL * (sig_r_o + sig_th_o)) / E_AL
    return {
        "sig_th_i_MPa": sig_th_i / 1e6,
        "sig_th_o_MPa": sig_th_o / 1e6,
        "sig_z_MPa": sig_z / 1e6,
        "vm_i_MPa": vm_i / 1e6,
        "u_o_um": u_o * 1e6,
        "u_o_r32_um": u_o_r32_err * 1e6,
        "eps_z": eps_z,
        "dV_over_V": 2.0 * (u_o / ro) + eps_z,
    }

hull_matrix = []
for opt, L in [("Option_A_400mm", L_OPT_A), ("Option_B_500mm", L_OPT_B)]:
    for depth in (50.0, 100.0, 150.0):
        P_std = RHO_SW * G_STD * depth
        P_r32 = RHO_SW * G_R32 * depth
        lm = lame_exact(P_std, RI, RO)
        pwt_o = p_wt_outer(T_WALL, DO, L)
        pwt_m = p_wt_mean(T_WALL, DM, L)
        ptim, n_mode = p_timoshenko_min(T_WALL, RM, L)
        plng = p_long_tube(T_WALL, DM)
        pkd50 = 0.50 * ptim
        hull_matrix.append({
            "option": opt,
            "L_mm": L * 1000,
            "depth_m": depth,
            "P_std_MPa": round(P_std / 1e6, 4),
            "P_r32_MPa": round(P_r32 / 1e6, 4),
            "sig_th_i_MPa": round(lm["sig_th_i_MPa"], 3),
            "sig_z_MPa": round(lm["sig_z_MPa"], 3),
            "vm_i_MPa": round(lm["vm_i_MPa"], 3),
            "SF_yield": round(SY_AL / (lm["vm_i_MPa"] * 1e6), 2),
            "u_o_exact_um": round(lm["u_o_um"], 2),
            "u_o_R32_bug_um": round(lm["u_o_r32_um"], 2),
            "P_WT_Do_MPa": round(pwt_o / 1e6, 2),
            "SF_WT_Do": round(pwt_o / P_std, 2),
            "P_WT_Dm_MPa": round(pwt_m / 1e6, 2),
            "SF_WT_Dm": round(pwt_m / P_std, 2),
            "P_Timoshenko_MPa": round(ptim / 1e6, 2),
            "mode_n": n_mode,
            "SF_Timoshenko": round(ptim / P_std, 2),
            "P_KD50_MPa": round(pkd50 / 1e6, 2),
            "SF_KD50": round(pkd50 / P_std, 2),
            "P_long_MPa": round(plng / 1e6, 2),
            "SF_long": round(plng / P_std, 2),
        })
out["hull_reconciliation"] = hull_matrix

# Yield-only minimum wall thickness at 100 m (SF = 3)
P_100 = RHO_SW * G_STD * 100.0
P_150 = RHO_SW * G_STD * 150.0
t_min_yield_mm = (P_100 * RI) / (SY_AL / 3.0) * 1e3
out["t_min_yield_100m_SF3_mm"] = round(t_min_yield_mm, 3)
out["P_WT_0p65mm_kPa"] = round(p_wt_outer(0.00065, 2 * (RI + 0.00065), L_OPT_A) / 1e3, 2)
out["P_long_0p65mm_kPa"] = round(p_long_tube(0.00065, 2 * RI + 0.00065) / 1e3, 2)

# Hull compressibility vs seawater compressibility at 100 m
K_SW = 2.34e9
lm100 = lame_exact(P_100, RI, RO)
out["compressibility_100m"] = {
    "dV_over_V_hull": round(lm100["dV_over_V"], 6),
    "drho_over_rho_sw": round(P_100 / K_SW, 6),
    "net_delta_FB_hull_N": round(RHO_SW * G_STD * (math.pi * RO**2 * L_OPT_A) * (P_100 / K_SW + lm100["dV_over_V"]), 4),
}

# Hull thickness sweep CSV (for Graph 2 & Graph 5)
ts_mm = np.linspace(0.5, 8.0, 151)
with open(os.path.join(DATA, "hull_thickness_sweep.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["t_mm", "P_WT_Do_400_MPa", "P_WT_Do_500_MPa", "P_Tim_400_MPa", "P_KD50_400_MPa", "P_long_MPa", "P_yield_MPa"])
    for tmm in ts_mm:
        t = tmm * 1e-3
        Do_t, Dm_t, Rm_t = 2 * (RI + t), 2 * RI + t, RI + 0.5 * t
        pt4, _ = p_timoshenko_min(t, Rm_t, L_OPT_A)
        w.writerow([
            round(tmm, 3),
            round(p_wt_outer(t, Do_t, L_OPT_A) / 1e6, 4),
            round(p_wt_outer(t, Do_t, L_OPT_B) / 1e6, 4),
            round(pt4 / 1e6, 4),
            round(0.5 * pt4 / 1e6, 4),
            round(p_long_tube(t, Dm_t) / 1e6, 4),
            round(SY_AL * t / Rm_t / 1e6, 4),
        ])

# Hull sensitivity sweep: L_clear from 250 mm to 700 mm (t = 4, 5, 6 mm)
Ls_mm = np.linspace(250, 700, 91)
with open(os.path.join(DATA, "hull_length_sensitivity.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["L_mm", "P_KD50_t4_MPa", "P_KD50_t5_MPa", "P_KD50_t6_MPa", "P_WT_t5_MPa"])
    for Lmm in Ls_mm:
        Lm = Lmm * 1e-3
        pt4, _ = p_timoshenko_min(0.004, RI + 0.002, Lm)
        pt5, _ = p_timoshenko_min(0.005, RI + 0.0025, Lm)
        pt6, _ = p_timoshenko_min(0.006, RI + 0.003, Lm)
        w.writerow([
            round(Lmm, 1),
            round(0.5 * pt4 / 1e6, 4),
            round(0.5 * pt5 / 1e6, 4),
            round(0.5 * pt6 / 1e6, 4),
            round(p_wt_outer(0.005, 0.130, Lm) / 1e6, 4),
        ])

# ---------------------------------------------------------------------------
# 3. THRUST ALLOCATION MATRIX RANK & SINGULAR VALUES (CHECK)
# ---------------------------------------------------------------------------
F_mix = np.array([
    [0,  0,  1,  0, -1,  1],
    [0,  0, -1,  0, -1, -1],
    [0,  0, -1,  0,  1,  1],
    [0,  0,  1,  0,  1, -1],
    [1,  0,  0, -1,  0,  0],
    [-1, 0,  0, -1,  0,  0],
], dtype=float)
rank_F = int(np.linalg.matrix_rank(F_mix))
sv_F = np.round(np.linalg.svd(F_mix, compute_uv=False), 4).tolist()
out["thruster_mixer"] = {
    "rank": rank_F,
    "singular_values": sv_F,
    "pitch_col_norm": float(np.linalg.norm(F_mix[:, 1])),
}

# ---------------------------------------------------------------------------
# 4. POWER BUDGET, OPERATING SCENARIOS & BATTERY ENDURANCE
# ---------------------------------------------------------------------------
# Verified Rev 8.0 / Rev C component-level hotel power estimates (W)
hotel_items = [
    {"subsystem": "Autopilot & Companion", "item": "Pixhawk 6C + port loads (upper bound)", "W": 14.80, "core": True, "basis": "Estimated (<=1.0 A @ 14.8 V)"},
    {"subsystem": "Autopilot & Companion", "item": "Raspberry Pi 4 BlueOS (85% buck)", "W": 16.28, "core": True, "basis": "Estimated (~1.1 A @ 14.8 V)"},
    {"subsystem": "Autopilot & Companion", "item": "Fathom-X tether board (vehicle)", "W": 2.50, "core": True, "basis": "Vendor max (deferred ScA/B)"},
    {"subsystem": "Autopilot & Companion", "item": "Ping2 altimeter + Bar30 + PMW3901", "W": 0.56, "core": True, "basis": "Datasheet typ."},
    {"subsystem": "AI & Edge Compute", "item": "NVIDIA Jetson Orin Nano 8 GB (15 W mode avg)", "W": 12.00, "core": False, "basis": "Estimated (Sc C / Rev C)"},
    {"subsystem": "AI & Edge Compute", "item": "Teensy 4.1 + isolators + sensors + GbE switch", "W": 2.25, "core": True, "basis": "Estimated"},
    {"subsystem": "Comms & VBE (Duty-Cycled)", "item": "RockBLOCK 9603 (quiescent) + VBE avg", "W": 1.25, "core": True, "basis": "Estimated (deferred ScA/B)"},
    {"subsystem": "Payload (Imaging & Sonar)", "item": "Forward-looking sonar (model TBD)", "W": 5.00, "core": False, "basis": "Vendor max class"},
    {"subsystem": "Payload (Imaging & Sonar)", "item": "Side-scan sonar (model TBD)", "W": 10.00, "core": False, "basis": "Vendor max class"},
    {"subsystem": "Payload (Imaging & Sonar)", "item": "Acoustic modem (TBD)", "W": 1.00, "core": False, "basis": "Placeholder"},
    {"subsystem": "Payload (Imaging & Sonar)", "item": "Camera (5 V, 250 mA)", "W": 1.25, "core": True, "basis": "Datasheet"},
    {"subsystem": "Payload (Imaging & Sonar)", "item": "2 x Lumen LEDs (30% PWM duty)", "W": 9.00, "core": False, "basis": "Datasheet (15 W ea max)"},
]

# Verify sum matches Rev 8.0 49.64 W / 75.89 W!
sum_full_check = sum(x["W"] for x in hotel_items)
# Note: in Rev 8.0, core hotel (49.64 W) = autopilot (34.14) + compute (14.25) + comms (1.25) = 49.64!
core_groups = ("Autopilot & Companion", "AI & Edge Compute", "Comms & VBE (Duty-Cycled)")
P_core_exact = sum(x["W"] for x in hotel_items if x["subsystem"] in core_groups)
P_payload_exact = sum(x["W"] for x in hotel_items if x["subsystem"] == "Payload (Imaging & Sonar)")
P_full_exact = P_core_exact + P_payload_exact

# Grouped subsystem power breakdown for Pie Chart 1 (Full Rev 8.0 / Scenario C hotel = 75.89 W)
power_by_group = {}
for x in hotel_items:
    power_by_group[x["subsystem"]] = round(power_by_group.get(x["subsystem"], 0.0) + x["W"], 2)

# Propulsion power model: actuator disc + calibrated T200 constant-eff (eta=0.311)
T200_TF = 51.485   # N at 16 V fwd
T200_PF = 390.0    # W at 16 V fwd
A_DISC = math.pi * (0.076 / 2.0) ** 2
ETA_0 = (T200_TF ** 1.5) / math.sqrt(2.0 * RHO_SW * A_DISC) / T200_PF

def p_prop_ce(u, cda):
    F_d = 0.5 * RHO_SW * cda * u ** 2
    return (F_d * u) / ETA_0

# Battery configurations (Samsung INR18650-35E, 3.6 V nom, 3.5 Ah/cell -> 12.6 Wh/cell, 80% DoD usable)
batts = [
    {"pack": "4S4P (Gemini - Rejected)", "cells": 16, "Ah": 14.0, "E_nom_Wh": 201.6, "E_use_Wh": 161.28, "I_cont_A": 32},
    {"pack": "4S6P (Sc B Baseline)", "cells": 24, "Ah": 21.0, "E_nom_Wh": 302.4, "E_use_Wh": 241.92, "I_cont_A": 48},
    {"pack": "4S8P (Cost-Trim Opt.)", "cells": 32, "Ah": 28.0, "E_nom_Wh": 403.2, "E_use_Wh": 322.56, "I_cont_A": 64},
    {"pack": "4S10P (Rev C / R3.2)", "cells": 40, "Ah": 35.0, "E_nom_Wh": 504.0, "E_use_Wh": 403.20, "I_cont_A": 80},
    {"pack": "18-h Target Pack", "cells": None, "Ah": None, "E_nom_Wh": 1707.5, "E_use_Wh": 1366.0, "I_cont_A": None},
]

# Operating scenarios (Calculated, eta = 0.311 conservative T200 efficiency, 4S10P usable = 403.2 Wh)
# Scenario C/Rev C full hotel = 75.89 W; Rev C Bench/Pool (no sonar/FLS/SSS/Fathom-X/SATCOM) = 54.14 W
P_revc_pool = 14.80 + 16.28 + 12.00 + 2.25 + 1.25 + 7.56  # wait: 1.25 cam + LEDs@30% 9W -> let's compute cleanly!
P_pool_no_sonar = 14.80 + 16.28 + 0.06 + 12.00 + 2.25 + 1.25 + 9.00  # Pixhawk+Pi4+Bar30+Jetson+Teensy/GbE+Cam+2xLED(30%)
P_pool_low_light = 14.80 + 16.28 + 0.06 + 2.25 + 1.25 + 3.00  # ScA/B no Jetson, LED 10%
scenarios = [
    {"name": "Sc A/B Idle (No Jetson)", "P_hotel_W": round(P_pool_low_light, 2), "P_prop_W": 0.0},
    {"name": "Core Hotel (No Payload)", "P_hotel_W": round(P_core_exact, 2), "P_prop_W": 0.0},
    {"name": "Rev C Pool (Jetson+LEDs)", "P_hotel_W": round(P_pool_no_sonar, 2), "P_prop_W": 0.0},
    {"name": "Full Hotel (Zero Thrust)", "P_hotel_W": round(P_full_exact, 2), "P_prop_W": 0.0},
    {"name": "Hover/Survey (0.5 m/s, CdA=0.02)", "P_hotel_W": round(P_full_exact, 2), "P_prop_W": round(p_prop_ce(0.5, 0.02), 2)},
    {"name": "Survey Ref (0.5 m/s, CdA=0.04)", "P_hotel_W": round(P_full_exact, 2), "P_prop_W": round(p_prop_ce(0.5, 0.04), 2)},
    {"name": "Transit (1.0 m/s, CdA=0.02)", "P_hotel_W": round(P_full_exact, 2), "P_prop_W": round(p_prop_ce(1.0, 0.02), 2)},
    {"name": "Fast Transit (1.0 m/s, CdA=0.04)", "P_hotel_W": round(P_full_exact, 2), "P_prop_W": round(p_prop_ce(1.0, 0.04), 2)},
]
for s in scenarios:
    pt = s["P_hotel_W"] + s["P_prop_W"]
    s["P_total_W"] = round(pt, 2)
    s["endurance_4S10P_h"] = round(403.2 / pt, 2)
    s["endurance_4S6P_h"] = round(241.92 / pt, 2)
    s["endurance_4S4P_h"] = round(161.28 / pt, 2)

out["power_budget"] = {
    "P_core_W": round(P_core_exact, 2),
    "P_payload_W": round(P_payload_exact, 2),
    "P_full_W": round(P_full_exact, 2),
    "T200_eta_0": round(ETA_0, 4),
    "by_group": power_by_group,
    "items": hotel_items,
    "batteries": batts,
    "scenarios": scenarios,
}

# Save endurance vs battery capacity CSV
with open(os.path.join(DATA, "battery_vs_endurance.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["E_nom_Wh", "E_use_80pct_Wh", "t_core_h", "t_full_h", "t_survey_cda002_h", "t_survey_ref_cda004_h", "t_transit_1mps_cda004_h"])
    for enom in np.linspace(150, 2200, 83):
        euse = 0.80 * enom
        w.writerow([
            round(enom, 1), round(euse, 1),
            round(euse / P_core_exact, 3),
            round(euse / P_full_exact, 3),
            round(euse / (P_full_exact + p_prop_ce(0.5, 0.02)), 3),
            round(euse / (P_full_exact + p_prop_ce(0.5, 0.04)), 3),
            round(euse / (P_full_exact + p_prop_ce(1.0, 0.04)), 3),
        ])

# ---------------------------------------------------------------------------
# 5. ACOUSTIC PROPAGATION, FRANCOIS-GARRISON ABSORPTION & SONAR EQUATION
# ---------------------------------------------------------------------------
def alpha_fg(f_kHz, T=25.0, S=35.0, D_km=0.05, pH=8.0):
    """Francois & Garrison (1982) seawater absorption in dB/km."""
    c = 1412.0 + 3.21 * T + 1.19 * S + 0.0167 * D_km * 1000.0
    A1 = (8.86 / c) * 10.0 ** (0.78 * pH - 5.0)
    P1 = 1.0
    f1 = 2.8 * math.sqrt(S / 35.0) * 10.0 ** (4.0 - 1245.0 / (T + 273.0))
    A2 = 21.44 * (S / c) * (1.0 + 0.025 * T)
    P2 = 1.0 - 1.37e-4 * D_km * 1000.0 + 6.2e-9 * (D_km * 1000.0) ** 2
    f2 = (8.17 * 10.0 ** (8.0 - 1990.0 / (T + 273.0))) / (1.0 + 0.0018 * (S - 35.0))
    P3 = 1.0 - 3.83e-5 * D_km * 1000.0 + 4.9e-10 * (D_km * 1000.0) ** 2
    if T <= 20.0:
        A3 = 4.937e-4 - 2.59e-5 * T + 9.11e-7 * T ** 2 - 1.50e-8 * T ** 3
    else:
        A3 = 3.964e-4 - 1.146e-5 * T + 1.45e-7 * T ** 2 - 6.5e-10 * T ** 3
    return (A1 * P1 * f1 * f_kHz ** 2) / (f1 ** 2 + f_kHz ** 2) \
         + (A2 * P2 * f2 * f_kHz ** 2) / (f2 ** 2 + f_kHz ** 2) \
         + A3 * P3 * f_kHz ** 2

c_medwin = 1449.2 + 4.6 * 25.0 - 0.055 * 25.0**2 + 0.00029 * 25.0**3 + (1.34 - 0.010 * 25.0) * (35.0 - 35.0) + 0.016 * 50.0
acoustics_summary = {
    "c_medwin_25C_35psu_50m_mps": round(c_medwin, 2),
    "alpha_115kHz_dBkm": round(alpha_fg(115.0), 2),
    "alpha_750kHz_dBkm": round(alpha_fg(750.0), 2),
    "alpha_1200kHz_dBkm": round(alpha_fg(1200.0), 2),
}
with open(os.path.join(DATA, "sonar_tl_snr.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["range_m", "TL2_115kHz_dB", "TL2_750kHz_dB", "TL2_1200kHz_dB", "SE_115_FOM90_dB", "SE_750_FOM90_dB", "SE_1200_FOM90_dB"])
    for r in np.linspace(2.0, 120.0, 119):
        tl115 = 2.0 * (20.0 * math.log10(r) + alpha_fg(115.0) * r / 1000.0)
        tl750 = 2.0 * (20.0 * math.log10(r) + alpha_fg(750.0) * r / 1000.0)
        tl1200 = 2.0 * (20.0 * math.log10(r) + alpha_fg(1200.0) * r / 1000.0)
        w.writerow([round(r, 1), round(tl115, 2), round(tl750, 2), round(tl1200, 2),
                    round(90.0 - tl115, 2), round(90.0 - tl750, 2), round(90.0 - tl1200, 2)])
out["acoustics"] = acoustics_summary

# ---------------------------------------------------------------------------
# 6. NAVIGATION DEAD-RECKONING DRIFT (ANALYTICAL + MONTE-CARLO)
# ---------------------------------------------------------------------------
random.seed(42)
np.random.seed(42)
distances = np.linspace(0, 600, 61)
u0 = 0.5  # m/s
sigma_v2 = 0.05
f_u = 30.0
dr_rows = []
for d in distances:
    t = d / u0
    rw2 = 2.0 * sigma_v2 * t / f_u
    row = {"d_m": round(d, 1), "rw_only_m": round(math.sqrt(rw2), 3)}
    for lbl, eps, psi_deg in [("opt", 0.01, 1.0), ("medwin", 0.023, 3.0), ("nom", 0.05, 3.0), ("pess", 0.05, 5.0)]:
        sig = math.sqrt(rw2 + (eps * d) ** 2 + (d * math.sin(math.radians(psi_deg))) ** 2)
        row[lbl] = round(sig, 3)
    dr_rows.append(row)
with open(os.path.join(DATA, "ekf_dr_drift.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(dr_rows[0].keys()))
    w.writeheader()
    w.writerows(dr_rows)
out["dr_600m_analytical"] = dr_rows[-1]

# ---------------------------------------------------------------------------
# 7. TELEMETRY CODEC ROUND-TRIP CHECK & SBD RELIABILITY
# ---------------------------------------------------------------------------
def pack_v1(threat, batt, depth, lat, lon):
    lat_s = round((lat + 90.0) * 1e4)
    lon_s = round((lon + 180.0) * 1e4)
    return (threat & 0x3) | ((batt & 0x3F) << 2) | ((depth & 0x3FF) << 8) | ((lat_s & 0x1FFFFF) << 18) | ((lon_s & 0x3FFFFF) << 39)

def unpack_v1(w):
    return (w & 0x3, (w >> 2) & 0x3F, (w >> 8) & 0x3FF, ((w >> 18) & 0x1FFFFF) / 1e4 - 90.0, ((w >> 39) & 0x3FFFFF) / 1e4 - 180.0)

ok = 0
N_MC = 100000
max_lat_err = 0.0
max_lon_err = 0.0
for _ in range(N_MC):
    th = random.randint(0, 3)
    ba = random.randint(0, 63)
    de = random.randint(0, 1023)
    la = random.uniform(-90.0, 90.0)
    lo = random.uniform(-180.0, 180.0)
    w = pack_v1(th, ba, de, la, lo)
    t2, b2, d2, la2, lo2 = unpack_v1(w)
    if (th, ba, de) == (t2, b2, d2):
        ok += 1
    max_lat_err = max(max_lat_err, abs(la - la2))
    max_lon_err = max(max_lon_err, abs(lo - lo2))

out["codec_verification"] = {
    "N_trials": N_MC,
    "exact_integer_matches": ok,
    "max_lat_err_deg": round(max_lat_err, 7),
    "max_lon_err_deg": round(max_lon_err, 7),
    "truncation_100pct_to": 100 & 0x3F,
    "truncation_85pct_to": 85 & 0x3F,
    "truncation_64pct_to": 64 & 0x3F,
    "v1_1_bits_required": 2 + math.ceil(math.log2(101)) + 10 + math.ceil(math.log2(1800001)) + math.ceil(math.log2(3600001)),
}

# ---------------------------------------------------------------------------
# 8. MASS DISTRIBUTION & COST DISTRIBUTION (FOR VERIFIED PIE CHARTS)
# ---------------------------------------------------------------------------
with open("/Users/saptarshimajumder/Desktop/AUSS/Mechanical Design/08_Engineering_Calculations/auss_calculations_results.json") as f:
    r32 = json.load(f)
mass_items = r32["buoyancy_cg_audit"]["mass_items"]
out["mass_total_kg"] = round(sum(m["mass_kg"] for m in mass_items), 3)
out["mass_items"] = mass_items

# Save Rev C green budget distribution from verified Excel
import openpyxl
wb = openpyxl.load_workbook(
    "/Users/saptarshimajumder/Desktop/AUSS/Electrical Diagram Verification and Final Procurement/05_AUSS_Final_Verified_Hardware_Procurement_List.xlsx",
    data_only=True
)
ws = wb["Budget Summary"]
cost_rows = []
for r in range(19, 41):
    cat = ws.cell(r, 1).value
    lines = ws.cell(r, 2).value
    tot = ws.cell(r, 5).value
    if cat and tot is not None:
        cost_rows.append({"category": cat, "lines": int(lines), "total_INR": round(float(tot), 2)})
out["revc_green_cost_total_INR"] = round(sum(c["total_INR"] for c in cost_rows), 2)
out["revc_green_cost_breakdown"] = cost_rows

with open(os.path.join(BASE, "auss_acmesga_verified_results.json"), "w") as f:
    json.dump(out, f, indent=2)

print("=== VERIFICATION SUMMARY ===")
print(f"Hull Option A 100 m: P={hull_matrix[1]['P_std_MPa']} MPa, vm={hull_matrix[1]['vm_i_MPa']} MPa, SF_y={hull_matrix[1]['SF_yield']}")
print(f"  u_o exact = {hull_matrix[1]['u_o_exact_um']} um vs R3.2 sign-bug = {hull_matrix[1]['u_o_R32_bug_um']} um")
print(f"  P_WT(Do) = {hull_matrix[1]['P_WT_Do_MPa']} MPa (SF {hull_matrix[1]['SF_WT_Do']}) | P_WT(Dm) = {hull_matrix[1]['P_WT_Dm_MPa']} MPa (SF {hull_matrix[1]['SF_WT_Dm']})")
print(f"  P_Tim = {hull_matrix[1]['P_Timoshenko_MPa']} MPa (mode n={hull_matrix[1]['mode_n']}, SF {hull_matrix[1]['SF_Timoshenko']}) | P_KD50 = {hull_matrix[1]['P_KD50_MPa']} MPa (SF {hull_matrix[1]['SF_KD50']})")
print(f"Hull Option B 100 m: P_WT(Do) = {hull_matrix[4]['P_WT_Do_MPa']} MPa (SF {hull_matrix[4]['SF_WT_Do']}) | P_KD50 = {hull_matrix[4]['P_KD50_MPa']} MPa (SF {hull_matrix[4]['SF_KD50']})")
print(f"Yield-only t_min (100 m, SF=3) = {out['t_min_yield_100m_SF3_mm']} mm; P_WT(0.65 mm) = {out['P_WT_0p65mm_kPa']} kPa")
print(f"Mixer rank = {rank_F}, SV = {sv_F}, pitch col norm = {out['thruster_mixer']['pitch_col_norm']}")
print(f"Power: core={P_core_exact:.2f} W, payload={P_payload_exact:.2f} W, full={P_full_exact:.2f} W (Rev 8.0 target: 49.64 / 75.89 W)")
print(f"  T200 eta_0 = {ETA_0:.4f}; Survey ref (0.5 m/s, CdA=0.04): P_tot={scenarios[5]['P_total_W']} W, t_4S10P={scenarios[5]['endurance_4S10P_h']} h")
print(f"Acoustics: c={c_medwin:.2f} m/s; alpha(115/750/1200 kHz) = {acoustics_summary['alpha_115kHz_dBkm']}/{acoustics_summary['alpha_750kHz_dBkm']}/{acoustics_summary['alpha_1200kHz_dBkm']} dB/km")
print(f"DR 600 m: {out['dr_600m_analytical']}")
print(f"Codec MC: {ok}/{N_MC} exact, v1.1 bits={out['codec_verification']['v1_1_bits_required']}, 100%-> {out['codec_verification']['truncation_100pct_to']}")
print(f"Mass total = {out['mass_total_kg']} kg; Rev C Green Cost = INR {out['revc_green_cost_total_INR']:,.2f}")
