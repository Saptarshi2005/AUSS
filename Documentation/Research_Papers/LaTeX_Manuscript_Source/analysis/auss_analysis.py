#!/usr/bin/env python3
"""
AUSS manuscript -- analytical and computational evaluation.

Every number reported in the manuscript's analytical sections is produced by
this script and written to results.json.  Inputs are taken from the AUSS
Master Engineering Reference Handbook, Rev 8.0 (AUSS-MERH-001), or from
manufacturer data; every ASSUMED parameter is labelled ASSUMED below and in
the manuscript.  Nothing here is a measurement.

Run:  python3 auss_analysis.py      (writes results.json and data/*.csv)
"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data"); os.makedirs(DATA, exist_ok=True)
R = {}

# ---------------------------------------------------------------- constants
g = 9.80665            # m/s^2
rho_sw = 1025.0        # kg/m^3, seawater (handbook Eq. 2.1)
rho_fw = 1000.0
P_atm = 101325.0       # Pa

# ---------------------------------------------------------------- 1. hydrostatics
depth = np.linspace(0, 160, 161)
P_gauge = rho_sw * g * depth                     # Pa
np.savetxt(os.path.join(DATA, "pressure_vs_depth.csv"),
           np.c_[depth, P_gauge/1e6], delimiter=",", header="depth_m,P_gauge_MPa", comments="")
R["P_gauge_100m_MPa"] = rho_sw*g*100/1e6
R["P_gauge_150m_MPa"] = rho_sw*g*150/1e6
R["P_gauge_5m_kPa"] = rho_sw*g*5/1e3
# Depth-sensor relations (handbook Eqs. 7.1-7.3)
R["dP_per_m_fresh_mbar"] = rho_fw*g/100.0
R["dP_per_m_sea_mbar"] = 1024*g/100.0
R["bar30_res_mm_fresh"] = 0.2*100/(rho_fw*g)*1000     # 0.2 mbar resolution
R["specgrav_error_pct"] = (1.024-1.0)/1.0*100
R["air_1m_mbar"] = 1.2*g*1/100.0

# ---------------------------------------------------------------- 2. pressure hull
E_al, nu_al, sy_al = 68.9e9, 0.33, 276e6   # Al 6061-T6 (handbook: yield 276 MPa)
ri, t_w, L_h = 0.060, 0.005, 0.400          # handbook: ID 120, wall 5, L 400 mm
ro = ri + t_w
Pd, Pp = R["P_gauge_100m_MPa"]*1e6, R["P_gauge_150m_MPa"]*1e6
# thin-wall
R["hoop_thin_MPa"] = Pd*(ri+t_w/2)/t_w/1e6
R["tmin_yield_SF3_mm"] = 1e6*0.060/(sy_al/3)*1e3          # handbook Eq 3.2 with 1 MPa
# Lame thick-wall, external pressure only (stresses compressive, magnitude)
def lame(P, ri, ro):
    k = ro**2/(ro**2-ri**2)
    s_theta_i = -2*P*k                       # at inner surface
    s_theta_o = -P*(ro**2+ri**2)/(ro**2-ri**2)
    s_z = -P*k                               # closed ends
    return s_theta_i, s_theta_o, s_z
sti, sto, sz = lame(Pd, ri, ro)
R["lame_hoop_inner_MPa"] = sti/1e6
R["lame_hoop_outer_MPa"] = sto/1e6
R["lame_axial_MPa"] = sz/1e6
# von Mises at inner surface (sigma_r = 0 there)
vm = math.sqrt(0.5*((sti-sz)**2 + (sz-0)**2 + (0-sti)**2))
R["vonmises_inner_MPa"] = vm/1e6
R["SF_yield_design"] = sy_al/vm
R["SF_yield_proof"] = sy_al/(vm*Pp/Pd)
# buckling
def p_long(t, Dm, E=E_al, nu=nu_al):
    return 2*E/(1-nu**2)*(t/Dm)**3
def p_wt(t, Do, L, E=E_al, nu=nu_al):
    """Windenburg-Trilling (US EMB) short-cylinder elastic collapse pressure."""
    return 2.42*E*(t/Do)**2.5/((1-nu**2)**0.75*(L/Do-0.45*(t/Do)**0.5))
Dm = 2*ri + t_w; Do = 2*ro
R["Pcr_long_MPa"] = p_long(t_w, Dm)/1e6
R["Pcr_WT_MPa"] = p_wt(t_w, Do, L_h)/1e6
R["Py_thin_MPa"] = sy_al*t_w/(ri+t_w/2)/1e6
R["SF_buckle_WT_design"] = p_wt(t_w, Do, L_h)/Pd
R["SF_buckle_WT_proof"] = p_wt(t_w, Do, L_h)/Pp
R["SF_buckle_long_design"] = p_long(t_w, Dm)/Pd
# the 0.65 mm yield-only wall
t065 = 0.65e-3
R["Pcr_long_065_kPa"] = p_long(t065, 2*ri+t065)/1e3
R["Pcr_WT_065_kPa"] = p_wt(t065, 2*(ri+t065), L_h)/1e3
# wall-thickness sweep
ts = np.linspace(0.5e-3, 8e-3, 300)
pw = np.array([p_wt(t, 2*(ri+t), L_h) for t in ts])
pl = np.array([p_long(t, 2*ri+t) for t in ts])
py = sy_al*ts/(ri+ts/2)
np.savetxt(os.path.join(DATA, "hull_thickness_sweep.csv"),
           np.c_[ts*1e3, pw/1e6, pl/1e6, py/1e6], delimiter=",",
           header="t_mm,Pcr_WT_MPa,Pcr_long_MPa,P_yield_MPa", comments="")
# minimum t for SF=3 on min(WT, yield) at design pressure and SF=1.5 at proof (=same)
pc = np.minimum(pw, py)
R["tmin_SF3_design_mm"] = float(ts[np.argmax(pc >= 3*Pd)]*1e3)
R["tmin_SF3_long_mm"] = float(ts[np.argmax(np.minimum(pl, py) >= 3*Pd)]*1e3)
# radial deformation and hull compressibility (closed-end, outer surface)
u_o = -(Pd*ro/E_al)*((ro**2+ri**2)/(ro**2-ri**2) - nu_al)
eps_z = (sz - nu_al*(-Pd + sto))/E_al
dV_V_hull = 2*u_o/ro + eps_z
R["u_outer_um"] = u_o*1e6
R["dV_over_V_hull_per_100m"] = dV_V_hull
K_sw = 2.34e9           # seawater bulk modulus (Pa), textbook value
R["drho_over_rho_water_per_100m"] = Pd/K_sw
R["net_buoyancy_change_hull_100m_N"] = rho_sw*g*math.pi*ro**2*L_h*(dV_V_hull + Pd/K_sw)
# end-cap (flat circular plate, uniform pressure, Roark)
a_seal = 0.060
for name, factor in (("ss", 3*(3+nu_al)/8), ("cl", 3/4)):
    t_req = math.sqrt(factor*Pd*a_seal**2/(sy_al/3))
    R[f"endcap_tmin_SF3_{name}_mm"] = t_req*1e3
R["endcap_axial_force_kN"] = Pd*math.pi*a_seal**2/1e3
R["endcap_axial_force_kgf"] = Pd*math.pi*a_seal**2/g
# tie-rods under internal over-pressure (per 0.1 MPa)
A_M6 = 20.1e-6
F_int = 0.1e6*math.pi*a_seal**2
R["tierod_force_per_bar_N"] = F_int
R["tierod_stress_per_bar_4xM6_MPa"] = F_int/(4*A_M6)/1e6
# O-ring gland (handbook Eqs 3.5-3.6 and BOM check)
CS = 3.53; groove_root = 114.24; bore = 120.00
gap = (bore-groove_root)/2
R["oring_radial_gap_mm"] = gap
R["oring_squeeze_pct"] = (CS-gap)/CS*100
R["oring_fill_pct"] = (math.pi/4*CS**2)/(gap*4.75)*100
R["oring_ID_stretch2_mm"] = groove_root/1.02
R["oring_ID_stretch5_mm"] = groove_root/1.05
R["extrusion_radial_clearance_mm"] = (120.00-119.90)/2
# hull displacement and Archimedes (handbook Eqs 3.3-3.4)
V_out = math.pi*ro**2*L_h; V_in = math.pi*ri**2*L_h
R["V_hull_out_L"] = V_out*1e3; R["V_hull_in_L"] = V_in*1e3
R["FB_hull_N"] = rho_sw*V_out*g; R["FB_hull_kg"] = rho_sw*V_out
R["tube_mass_kg"] = 2700*(V_out-V_in)

# ---------------------------------------------------------------- 3. propulsion and drag
T_fwd16, T_rev16, P_full16 = 5.25*g, 4.1*g, 390.0     # Blue Robotics T200 @16 V
D_prop = 0.076; A_disk = math.pi*(D_prop/2)**2
P_ideal = T_fwd16**1.5/math.sqrt(2*rho_sw*A_disk)
R["T200_Tfwd_N"] = T_fwd16; R["T200_Trev_N"] = T_rev16
R["T200_ideal_power_W"] = P_ideal
R["T200_overall_eff_fullthrottle"] = P_ideal/P_full16
R["T200_gpw_full"] = 5250/390
c45 = math.cos(math.radians(45))
R["surge_thrust_allfwd_N"] = 4*T_fwd16*c45
R["surge_thrust_allrev_N"] = 4*T_rev16*c45
R["surge_thrust_mixed_N"] = 2*(T_fwd16+T_rev16)*c45
R["heave_thrust_N"] = 2*T_fwd16
R["thrusters_theoretical_max_A"] = 6*24
# current limit (handbook example MOT_BAT_CURR_MAX = 55 A)
I_lim, V_bus = 55.0, 16.0
def thruster_power(T, model):
    """Electrical power of one T200 for thrust T (N); two bounding models."""
    T = np.abs(T)
    if model == "momentum":       # ideal actuator disc scaled to full-throttle point
        return P_full16*(T/T_fwd16)**1.5
    else:                         # constant full-throttle efficiency (13.5 g/W)
        return P_full16*(T/T_fwd16)
# ASSUMED drag-area range (C_D*A), m^2: streamlined faired body ... open frame
CDA = [0.01, 0.02, 0.04, 0.10]
v = np.linspace(0, 2.0, 201)
rows = [v]
hdr = ["v_mps"]
for cda in CDA:
    FD = 0.5*rho_sw*cda*v**2
    Tper = FD/(4*c45)
    rows += [FD, 4*thruster_power(Tper, "momentum"), 4*thruster_power(Tper, "consteff")]
    hdr += [f"FD_N_CDA{cda}", f"Pmom_W_CDA{cda}", f"Pce_W_CDA{cda}"]
np.savetxt(os.path.join(DATA, "drag_power.csv"), np.c_[tuple(rows)], delimiter=",",
           header=",".join(hdr), comments="")
nu_k = 1.0e-6   # ASSUMED kinematic viscosity of seawater ~20-25 C
R["Re_0p5mps_L0p6"] = 0.5*0.6/nu_k
R["Re_1p5mps_L0p8"] = 1.5*0.8/nu_k
# speed at which drag equals current-limited available surge thrust
P_hotel_full = None  # filled below
# ---------------------------------------------------------------- 4. power budget
loads = [  # name, W, basis, group
    ("Pixhawk 6C + port loads", 1.0*14.8, "<=1.0 A at VBAT (upper bound) [Tab.5.1]", "autopilot"),
    ("Raspberry Pi 4 (BlueOS)", 1.1*14.8, "~1.1 A at VBAT, 85% buck (upper bound)", "autopilot"),
    ("Fathom-X (vehicle)", 2.5, "<=2.5 W", "autopilot"),
    ("Ping2 sonar", 0.5, "100 mA typ at 5 V", "autopilot"),
    ("Bar30 + PMW3901", 0.06, "1.25 mA + 10 mA at 5 V", "autopilot"),
    ("Jetson Orin Nano (15 W mode avg)", 12.0, "BOM estimate [Tab.5.2]", "compute"),
    ("Teensy 4.1 + isolators", 0.6, "estimate", "compute"),
    ("GNSS + BME280 + INA228s", 0.15, "estimate", "compute"),
    ("Ethernet switch", 1.5, "estimate", "compute"),
    ("RockBLOCK 9603 quiescent", 0.25, "~50 mA at 5 V", "comms"),
    ("VBE pump/valve (duty-cycled)", 1.0, "placeholder", "comms"),
    ("Forward-looking sonar", 5.0, "vendor max (model TBD)", "payload"),
    ("Side-scan sonar", 10.0, "vendor max (model TBD)", "payload"),
    ("Acoustic modem", 1.0, "placeholder", "payload"),
    ("Camera", 1.25, "vendor 5 V 250 mA", "payload"),
    ("2 x lights at 30% PWM", 9.0, "vendor 15 W each", "payload"),
]
P_core = sum(w for n, w, b, gp in loads if gp != "payload")
P_full = sum(w for n, w, b, gp in loads)
R["P_hotel_core_W"] = P_core; R["P_hotel_full_W"] = P_full
R["loads"] = [dict(name=n, W=w, basis=b, group=gp) for n, w, b, gp in loads]
E_nom = 14.4*35.0           # 4S10P INR18650-35E candidate (MH-EVR-07)
E_use = 0.8*E_nom           # to the 20 % failsafe
R["E_pack_nom_Wh"] = E_nom; R["E_pack_usable_Wh"] = E_use
R["E_reserve20_Wh"] = 0.2*E_nom
Pp = np.linspace(0, 150, 151)
np.savetxt(os.path.join(DATA, "endurance.csv"),
           np.c_[Pp, E_use/(P_core+Pp), E_use/(P_full+Pp), 2*E_use/(P_full+Pp)],
           delimiter=",", header="P_prop_W,t_core_h,t_full_h,t_full_2xpack_h", comments="")
R["t_core_noprop_h"] = E_use/P_core; R["t_full_noprop_h"] = E_use/P_full
R["E_for_18h_full_Wh_nominal"] = 18*P_full/0.8
R["E_for_18h_full_plus20W_Wh_nominal"] = 18*(P_full+20)/0.8
# cruise propulsion at 0.5 and 1.0 m/s for CDA=0.04 (both models)
for vv in (0.5, 1.0):
    for cda in (0.02, 0.04):
        FD = 0.5*rho_sw*cda*vv**2; Tp = FD/(4*c45)
        R[f"Pprop_v{vv}_cda{cda}_mom_W"] = float(4*thruster_power(Tp, "momentum"))
        R[f"Pprop_v{vv}_cda{cda}_ce_W"] = float(4*thruster_power(Tp, "consteff"))
        R[f"t_full_v{vv}_cda{cda}_mom_h"] = E_use/(P_full+R[f"Pprop_v{vv}_cda{cda}_mom_W"])
        R[f"t_full_v{vv}_cda{cda}_ce_h"] = E_use/(P_full+R[f"Pprop_v{vv}_cda{cda}_ce_W"])
# current-limited maximum speed
P_avail = I_lim*V_bus - P_full
Tper_lim = T_fwd16*min(1.0, (P_avail/4/P_full16))**(2/3)
F_lim = 4*Tper_lim*c45
R["P_avail_prop_W"] = P_avail; R["T_per_thruster_currentlimited_N"] = Tper_lim
R["F_surge_currentlimited_N"] = F_lim
for cda in CDA:
    R[f"vmax_currentlimited_cda{cda}"] = math.sqrt(2*F_lim/(rho_sw*cda))
# electrical protection
I_hotel = P_full/14.8
R["I_hotel_A"] = I_hotel
R["F1_min_continuous_A"] = (I_lim + I_hotel)
R["F1_min_rating_derate0p8_A"] = (I_lim + I_hotel)/0.8
R["dV_10AWG_1m_loop_55A_V"] = 55*3.277e-3*1.0
def ipc_width_mm(I, k=0.048, dT=10, oz=2):
    A = (I/(k*dT**0.44))**(1/0.725)          # mil^2
    return A/(1.378*oz)*0.0254               # width in mm
R["ipc_25A_2oz_mm"] = ipc_width_mm(25); R["ipc_50A_2oz_mm"] = ipc_width_mm(50)
R["F2_FathomX_I_at_7V_A"] = 2.5/7.0
# sensitivity (tornado) of endurance at a reference operating point
def endur(E=E_use, Ph=P_full, cda=0.04, vv=0.5, model="consteff"):
    FD = 0.5*rho_sw*cda*vv**2
    return E/(Ph + float(4*thruster_power(FD/(4*c45), model)))
base = endur()
sens = {}
for key, lo, hi in (("E", 0.8*E_use, 1.2*E_use), ("Ph", 0.8*P_full, 1.2*P_full),
                    ("cda", 0.02, 0.08), ("vv", 0.3, 1.0)):
    sens[key] = (endur(**{key: lo}), endur(**{key: hi}))
R["endurance_ref_h"] = base; R["sensitivity"] = sens

# ---------------------------------------------------------------- 5. variable buoyancy engine
R["dB_per_L_N"] = rho_sw*g*1e-3
R["dp_pump_5m_bar"] = rho_sw*g*5/1e5
R["dp_pump_100m_bar"] = rho_sw*g*100/1e5
R["Phyd_100m_200mlmin_W"] = rho_sw*g*100*200e-6/60
R["Ehyd_100m_0p8L_J"] = rho_sw*g*100*0.8e-3
R["Ehyd_5m_0p8L_J"] = rho_sw*g*5*0.8e-3
V_emerge = 0.7e-3                        # BOM audit estimate for mast + 70 mm radome
R["dB_emerge_N"] = rho_sw*g*V_emerge
for Q in (50, 100, 200, 350):
    R[f"t_fill_emerge_Q{Q}_s"] = V_emerge/(Q*1e-6/60)
R["Q_needed_emerge_in_120s_mLmin"] = V_emerge/120*60*1e6

def vbe_ascent(z0, Q_mlmin, cda=0.04, m_eff=40.0, dB0=0.0, Vmax=0.8e-3, dt=0.01, tmax=3000):
    """1-DOF heave: m_eff*dw/dt = dB(t) - 0.5*rho*CDA*|w|w ; z positive down.
    Pump runs until z<=0.2 m (handbook FSM surface threshold) -- returns time
    to reach 0.2 m, and dB at that instant.  m_eff includes added mass (ASSUMED)."""
    Q = Q_mlmin*1e-6/60
    z, w, t, Vp = z0, 0.0, 0.0, 0.0
    traj = []
    while t < tmax:
        Vp = min(Vmax, Vp + Q*dt)
        dB = rho_sw*g*Vp + dB0                        # net upward force (N)
        a = (dB - 0.5*rho_sw*cda*abs(w)*w)/m_eff      # w positive upward
        w += a*dt; z -= w*dt; t += dt
        if z < 0: z = 0
        if int(t/dt) % 50 == 0: traj.append((t, z, dB))
        if z <= 0.2:
            traj.append((t, z, dB)); return t, dB, np.array(traj)
    return float("nan"), dB, np.array(traj)

asc = {}
for z0 in (5.0, 50.0, 100.0):
    for Q in (50, 100, 200):
        for cda in (0.02, 0.08):
            tt, dBs, tr = vbe_ascent(z0, Q, cda)
            asc[f"z{int(z0)}_Q{Q}_cda{cda}"] = dict(t_s=tt, dB_N=dBs)
            if cda == 0.08 and z0 in (5.0, 50.0):
                np.savetxt(os.path.join(DATA, f"ascent_z{int(z0)}_Q{Q}.csv"), tr,
                           delimiter=",", header="t_s,depth_m,dB_N", comments="")
# sensitivity to effective mass (shows insensitivity)
asc["mass_sens_z5_Q100"] = {str(m): vbe_ascent(5.0, 100, 0.04, m_eff=m)[0] for m in (20, 40, 80)}
# slightly heavy vehicle (-1 N residual)
asc["heavy_z5_Q50_cda0.08"] = vbe_ascent(5.0, 50, 0.08, dB0=-1.0)[0]
R["ascent"] = asc

# ---------------------------------------------------------------- 6. acoustics
def c_medwin(T, S, z):
    return 1449.2 + 4.6*T - 0.055*T**2 + 0.00029*T**3 + (1.34-0.01*T)*(S-35) + 0.016*z
def alpha_fg(f_khz, T=25.0, S=35.0, z=10.0, pH=8.0):
    """Francois-Garrison (1982) absorption, dB/km; f in kHz."""
    c = 1412 + 3.21*T + 1.19*S + 0.0167*z
    A1 = 8.86/c*10**(0.78*pH-5); P1 = 1.0
    f1 = 2.8*math.sqrt(S/35)*10**(4-1245/(T+273))
    A2 = 21.44*S/c*(1+0.025*T); P2 = 1-1.37e-4*z+6.2e-9*z**2
    f2 = 8.17*10**(8-1990/(T+273))/(1+0.0018*(S-35))
    P3 = 1-3.83e-5*z+4.9e-10*z**2
    if T <= 20:
        A3 = 4.937e-4-2.59e-5*T+9.11e-7*T**2-1.50e-8*T**3
    else:
        A3 = 3.964e-4-1.146e-5*T+1.45e-7*T**2-6.5e-10*T**3
    f = np.asarray(f_khz, float)
    return A1*P1*f1*f**2/(f1**2+f**2) + A2*P2*f2*f**2/(f2**2+f**2) + A3*P3*f**2
def alpha_thorp(f):
    f = np.asarray(f, float)
    return 0.11*f**2/(1+f**2) + 44*f**2/(4100+f**2) + 2.75e-4*f**2 + 0.003
R["c_medwin_25C_35psu"] = c_medwin(25, 35, 5)
R["c_medwin_28C_fresh"] = c_medwin(28, 0, 1)
R["c_scale_error_1500_pct"] = (R["c_medwin_25C_35psu"]-1500)/1500*100
fk = np.logspace(0, np.log10(2000), 300)
np.savetxt(os.path.join(DATA, "absorption.csv"), np.c_[fk, alpha_fg(fk), alpha_thorp(fk)],
           delimiter=",", header="f_kHz,alpha_FG_dBkm,alpha_Thorp_dBkm", comments="")
for f in (10, 25, 115, 750, 1200):
    R[f"alpha_FG_{f}kHz_dBkm"] = float(alpha_fg(f))
R["alpha_thorp_25kHz"] = float(alpha_thorp(25))
r = np.linspace(1, 300, 600)
cols = [r]; hh = ["r_m"]
for f in (25, 115, 750, 1200):
    TL2 = 2*(20*np.log10(r) + alpha_fg(f)*r/1000)
    cols.append(TL2); hh.append(f"TL2_{f}kHz_dB")
np.savetxt(os.path.join(DATA, "two_way_TL.csv"), np.c_[tuple(cols)], delimiter=",",
           header=",".join(hh), comments="")
def rmax(fom, f):
    rr = np.linspace(0.5, 5000, 200000)
    TL2 = 2*(20*np.log10(rr) + alpha_fg(f)*rr/1000)
    idx = np.where(TL2 <= fom)[0]
    return float(rr[idx[-1]]) if len(idx) else 0.0
R["rmax_table"] = {f"{f}kHz_FOM{fom}": rmax(fom, f) for f in (115, 750, 1200) for fom in (80, 100)}
R["range_res_cm_B30kHz"] = 1500/(2*30e3)*100
R["tof_100m_ms"] = 2*100/1500*1000
# RF attenuation in seawater (handbook Eq. 2.8)
eps0, mu0 = 8.854e-12, 4e-7*math.pi
def rf_loss_dbm(f, sigma, er=81):
    w = 2*math.pi*f; eps = er*eps0
    a = w*math.sqrt(mu0*eps/2)*math.sqrt(math.sqrt(1+(sigma/(w*eps))**2)-1)
    return 8.686*a
for s in (3, 4, 5):
    R[f"rf_loss_1621MHz_sigma{s}_dBpm"] = rf_loss_dbm(1621e6, s)
R["rf_depth_100dB_sigma4_cm"] = 100/rf_loss_dbm(1621e6, 4)*100
fr = np.logspace(3, 10, 200)
np.savetxt(os.path.join(DATA, "rf_attenuation.csv"),
           np.c_[fr, [rf_loss_dbm(x, 3) for x in fr], [rf_loss_dbm(x, 5) for x in fr]],
           delimiter=",", header="f_Hz,loss_s3_dBpm,loss_s5_dBpm", comments="")
# CA-CFAR scale factor
for N in (16, 32):
    for pfa in (1e-3, 1e-4):
        R[f"cfar_alpha_N{N}_pfa{pfa}"] = N*(pfa**(-1/N)-1)

# ---------------------------------------------------------------- 7. optical flow
n_w = 1.333
half_air = 21.0
half_w = math.degrees(math.asin(math.sin(math.radians(half_air))/n_w))
R["flow_half_angle_water_deg"] = half_w; R["flow_fov_water_deg"] = 2*half_w
R["flow_footprint_air_perH"] = 2*math.tan(math.radians(half_air))
R["flow_footprint_water_perH"] = 2*math.tan(math.radians(half_w))
R["flow_scale_paraxial"] = 1/n_w
R["ping2_footprint_radius_perH"] = math.tan(math.radians(12.5))

# ---------------------------------------------------------------- 8. telemetry payload (executed round trip)
def encode(threat, batt, depth_m, lat, lon):
    t = int(threat) & 0x3
    b = max(0, min(63, int(round(batt))))
    d = max(0, min(1023, int(round(depth_m))))
    la = int(round((lat+90)*1e4)); lo = int(round((lon+180)*1e4))
    v = t | (b << 2) | (d << 8) | (la << 18) | (lo << 41)
    return v.to_bytes(8, "little").hex().upper()
def decode(hx):
    v = int.from_bytes(bytes.fromhex(hx), "little")
    return dict(threat=v & 0x3, battery=(v >> 2) & 0x3F, depth=(v >> 8) & 0x3FF,
                lat=((v >> 18) & 0x7FFFFF)/1e4-90, lon=((v >> 41) & 0x7FFFFF)/1e4-180)
vec = {}
for hx in ("FD0578B544EEE551", "490578B544EEE551", "45C22A8F3B000000"):
    vec[hx] = decode(hx)
R["payload_decodes"] = vec
# re-encode check
re = {hx: encode(**{"threat": d["threat"], "batt": d["battery"], "depth_m": d["depth"],
                    "lat": d["lat"], "lon": d["lon"]}) for hx, d in vec.items()}
R["payload_reencode_match"] = {hx: (re[hx] == hx) for hx in vec}
# Monte-Carlo round-trip of random valid states (10^5)
rng = np.random.default_rng(2026)
N = 100000
errs_lat, errs_lon, ok = [], [], 0
for _ in range(N):
    th = int(rng.integers(0, 4)); bt = int(rng.integers(0, 64)); dp = int(rng.integers(0, 1024))
    la = float(rng.uniform(-90, 90)); lo = float(rng.uniform(-180, 180))
    d = decode(encode(th, bt, dp, la, lo))
    ok += (d["threat"] == th and d["battery"] == bt and d["depth"] == dp)
    errs_lat.append(abs(d["lat"]-la)); errs_lon.append(abs(d["lon"]-lo))
R["mc_roundtrip_N"] = N; R["mc_roundtrip_int_ok"] = ok
R["mc_max_lat_err_deg"] = max(errs_lat); R["mc_max_lon_err_deg"] = max(errs_lon)
R["lat_res_m"] = 1e-4*math.pi/180*6371000
R["lon_res_m_22p57N"] = R["lat_res_m"]*math.cos(math.radians(22.57))
# 6-bit battery truncation (source behaviour) vs saturation
R["battery_truncation_examples"] = {p: p & 0x3F for p in (100, 85, 80, 64, 63)}
# bit budget of a re-allocation (proposed v1.1)
need = dict(threat=2, battery=math.ceil(math.log2(101)), depth=10,
            lat=math.ceil(math.log2(1800001)), lon=math.ceil(math.log2(3600001)))
R["bits_needed"] = need; R["bits_needed_total"] = sum(need.values())
R["sbd_checksum_example"] = None
pl = bytes.fromhex("490578B544EEE551"); cs = sum(pl) % 65536
R["sbd_checksum_490578B544EEE551"] = f"{cs:04X}"
for Rb in (64, 100, 500):
    R[f"t_acoustic_64bit_{Rb}bps_s"] = 64/Rb
R["string_38B_100bps_s"] = 38*8/100
R["mo_utilisation_v1_pct"] = 8/340*100; R["mo_utilisation_v2_pct"] = 26/340*100
# type_mask arithmetic (MAVLink bits)
bits_2019 = [0, 1, 5, 6, 7, 8, 9, 10]; bits_1479 = [0, 1, 2, 6, 7, 8, 10]
R["typemask_2019"] = sum(2**b for b in bits_2019); R["typemask_1479"] = sum(2**b for b in bits_1479)

# ---------------------------------------------------------------- 9. SBD delivery reliability
for Nn in (5, 6):
    R[f"p_min_95pct_N{Nn}"] = 1-0.05**(1/Nn)
p = np.linspace(0.01, 0.99, 99)
np.savetxt(os.path.join(DATA, "sbd_reliability.csv"),
           np.c_[p, 1-(1-p)**1, 1-(1-p)**3, 1-(1-p)**5, 1-(1-p)**6], delimiter=",",
           header="p,N1,N3,N5,N6", comments="")
R["surface_hold_energy_full_Wh"] = P_full*12/60
R["surface_hold_energy_core_Wh"] = P_core*12/60
R["surface_hold_frac_reserve_full_pct"] = R["surface_hold_energy_full_Wh"]/R["E_reserve20_Wh"]*100
R["sbd_session_energy_J"] = 5.0*0.45*60       # upper bound: 450 mA input for 60 s
# thrust-held surface vs VBE
Tz = R["dB_emerge_N"]/2
R["thrust_hold_power_mom_W"] = float(2*thruster_power(Tz, "momentum"))
R["thrust_hold_power_ce_W"] = float(2*thruster_power(Tz, "consteff"))
R["thrust_hold_12min_Wh_range"] = (R["thrust_hold_power_mom_W"]*0.2, R["thrust_hold_power_ce_W"]*0.2)

# ---------------------------------------------------------------- 10. thruster mixing (ArduSub Vectored factors, Table 6.2)
M = np.array([  # roll, pitch, yaw, throttle, forward, lateral
    [0, 0, 1, 0, -1, 1],
    [0, 0, -1, 0, -1, -1],
    [0, 0, -1, 0, 1, 1],
    [0, 0, 1, 0, 1, -1],
    [1, 0, 0, -1, 0, 0],
    [-1, 0, 0, -1, 0, 0]], float)
R["mix_rank"] = int(np.linalg.matrix_rank(M))
R["mix_pitch_column_norm"] = float(np.linalg.norm(M[:, 1]))
Mh = M[:4][:, [2, 4, 5]]
ns = np.linalg.svd(Mh.T)[2][-1]
R["mix_horizontal_nullspace"] = (ns/np.max(np.abs(ns))).round(6).tolist()
R["mix_horizontal_singular_values"] = np.linalg.svd(Mh)[1].round(6).tolist()
R["mix_columns_orthogonal"] = bool(np.allclose(M.T @ M - np.diag(np.diag(M.T @ M)), 0))

# ---------------------------------------------------------------- 11. dead-reckoning drift (Monte-Carlo, ASSUMED error parameters)
def dr_mc(eps_s, sig_psi_deg, sig_v=math.sqrt(0.05), f_u=30.0, v0=0.5, T=1200, n=2000, seed=1):
    rg = np.random.default_rng(seed)
    t = np.arange(0, T+1, 10.0)
    s = rg.normal(0, eps_s, n); psi = np.radians(rg.normal(0, sig_psi_deg, n))
    d = v0*t
    along = np.outer(s, d); cross = np.outer(np.sin(psi), d)
    rw = rg.normal(0, 1, (n, len(t)))*sig_v*np.sqrt(t/f_u)
    rw2 = rg.normal(0, 1, (n, len(t)))*sig_v*np.sqrt(t/f_u)
    e = np.sqrt((along+rw)**2 + (cross+rw2)**2)
    return t, d, np.sqrt(np.mean(e**2, axis=0)), np.percentile(e, 50, axis=0)
cases = [(0.01, 1.0), (0.023, 3.0), (0.05, 3.0), (0.05, 5.0)]
cols = None
out = {}
for es, sp in cases:
    t_, d_, rms, cep = dr_mc(es, sp)
    if cols is None: cols = [t_, d_]
    cols.append(rms); out[f"eps{es}_psi{sp}"] = dict(rms_600m=float(rms[-1]), cep_600m=float(cep[-1]),
                                                      rms_300m=float(rms[np.searchsorted(d_, 300)]))
np.savetxt(os.path.join(DATA, "dead_reckoning.csv"), np.c_[tuple(cols)], delimiter=",",
           header="t_s,dist_m," + ",".join(f"rms_eps{a}_psi{b}" for a, b in cases), comments="")
R["dead_reckoning"] = out
R["rw_only_sigma_600s_m"] = math.sqrt(0.05)*math.sqrt(600/30)
# ---------------------------------------------------------------- 12. control relations
R["pwm_deadband_fraction"] = 25/400
# heave closed-loop example in symbols only (no AUSS mass identified)

with open(os.path.join(HERE, "results.json"), "w") as f:
    json.dump(R, f, indent=1, default=lambda o: float(o) if isinstance(o, (np.floating,)) else str(o))
print(json.dumps({k: R[k] for k in list(R)[:200] if not isinstance(R[k], (list, dict))}, indent=1, default=str))

# ---------------------------------------------------------------- 13. depth-control illustration (COMPUTATIONAL, ASSUMED parameters)
def depth_sim(antiwindup=True, Ki=0.12, Kp=0.55, Kd=0.9, step=5.0, dB_up=3.0, T=90.0, dt=0.01,
              m=40.0, dl=20.0, dq=40.0, Tdn=2*T_fwd16, Tup=2*T_rev16, Kaw=2.0):
    """Normalised discrete PID (100 Hz) with back-calculation anti-windup, output
    saturation and +/-25 us ESC deadband; heave model (m+ma) z'' + dl z' + dq|z'|z' = Tz - dB_up
    (z positive down; dB_up = residual positive buoyancy).  Illustrative only."""
    z = w = 0.0; I = 0.0; e_prev = step; u_prev = ub_prev = 0.0
    out = []
    for k in range(int(T/dt)):
        t = k*dt
        r = step
        e = r - z
        I = (I + Ki*e*dt + (Kaw*(ub_prev-u_prev)*dt if antiwindup else 0.0)) if Ki > 0 else 0.0
        u = Kp*e + I + Kd*(e-e_prev)/dt*0.0 + (-Kd*w)       # derivative on measurement
        ub = max(-1.0, min(1.0, u))
        db = 0.0625
        if abs(ub) < db: Tz = 0.0
        else: Tz = (abs(ub)-db)/(1-db)*(Tdn if ub > 0 else Tup)*np.sign(ub)
        a = (Tz - dB_up - dl*w - dq*abs(w)*w)/m
        w += a*dt; z += w*dt
        e_prev, u_prev, ub_prev = e, u, ub
        if k % 10 == 0: out.append((t, z, ub, I))
    out = np.array(out)
    zz = out[:, 1]
    os_ = (zz.max()-step)/step*100
    inb = np.where(np.abs(zz-step) > 0.02*step)[0]
    ts = out[inb[-1]+1, 0] if len(inb) and inb[-1]+1 < len(out) else float("nan")
    ess = step - zz[-1]
    return out, dict(overshoot_pct=float(os_), settling_s=float(ts), ess_m=float(ess))
res_aw, m_aw = depth_sim(True)
res_naw, m_naw = depth_sim(False)
res_p, m_p = depth_sim(True, Ki=0.0)
np.savetxt(os.path.join(DATA, "depth_pid.csv"),
           np.c_[res_aw[:, 0], res_aw[:, 1], res_naw[:, 1], res_p[:, 1], res_aw[:, 2], res_naw[:, 2]],
           delimiter=",", header="t,z_aw,z_noaw,z_P_D,u_aw,u_noaw", comments="")
R["pid_metrics"] = dict(antiwindup=m_aw, no_antiwindup=m_naw, PD_only=m_p)
# analytical PD steady-state error for comparison: e_ss = dB/(Kp*Tdn_eff) in metres
R["pid_ess_PD_analytical_m"] = (0.0625 + 3.0/(2*T_fwd16)*(1-0.0625))/0.55   # incl. deadband

# ---------------------------------------------------------------- 14. correlated SBD sessions (Gilbert-Elliott, ANALYTICAL Markov chain)
def ge_delivery(pbar, lam, N=6, pG=1.0, pB=0.0):
    # stationary P(G)=piG s.t. piG*pG+(1-piG)*pB = pbar ; lam = 1-a-b (state persistence)
    piG = (pbar-pB)/(pG-pB); piB = 1-piG
    s = 1-lam                     # a+b
    a = s*piB; b = s*piG          # G->B, B->G
    P = np.array([[1-a, a], [b, 1-b]])
    fail = np.diag([1-pG, 1-pB])
    v = np.array([piG, piB]) @ fail
    for _ in range(N-1):
        v = v @ P @ fail
    return 1 - v.sum()
lams = np.linspace(0, 0.95, 96)
cols = [lams]
for pb in (0.4, 0.5, 0.6):
    cols.append([ge_delivery(pb, l) for l in lams])
np.savetxt(os.path.join(DATA, "sbd_correlated.csv"), np.c_[tuple(cols)], delimiter=",",
           header="lambda,p0.4,p0.5,p0.6", comments="")
R["ge_table"] = {f"p{pb}_lam{l}": float(ge_delivery(pb, l)) for pb in (0.4, 0.5, 0.6) for l in (0.0, 0.5, 0.8, 0.9)}
# minimum mean p for 95 % with N=6 at lambda=0.8
pp = np.linspace(0.3, 0.999, 700)
R["ge_pmin95_lam0.5"] = float(pp[np.argmax([ge_delivery(x, 0.5) >= 0.95 for x in pp])])
R["ge_pmin95_lam0.8"] = float(pp[np.argmax([ge_delivery(x, 0.8) >= 0.95 for x in pp])])

with open(os.path.join(HERE, "results.json"), "w") as f:
    json.dump(R, f, indent=1, default=lambda o: float(o) if isinstance(o, (np.floating,)) else str(o))

# ---------------------------------------------------------------- 15. thermal resistance network and internal pressure (ANALYTICAL, ASSUMED h ranges)
A_hull_out = 2*math.pi*ro*L_h                 # m^2 cylindrical surface (end-caps neglected)
A_hull_in = 2*math.pi*ri*L_h
k_al = 167.0                                   # W/m/K, 6061-T6
R_wall = math.log(ro/ri)/(2*math.pi*k_al*L_h)
th = {}
for h_ext in (100.0, 500.0):                   # external convection to water, ASSUMED
    for h_int in (3.0, 10.0):                  # internal natural convection in air, ASSUMED
        R_air = 1/(h_int*A_hull_in); R_ext = 1/(h_ext*A_hull_out)
        th[f"hext{int(h_ext)}_hint{int(h_int)}"] = dict(R_air=R_air, R_ext=R_ext,
            dT_air_76W=P_full*(R_air+R_wall+R_ext))
R["thermal_air_path"] = th
R["R_wall_KpW"] = R_wall
# conductive path: Jetson -> gap pad -> Al plate -> hull wall -> water
R_pad = 1e-3/(6.0*0.100*0.080)                 # 1 mm pad, 6 W/mK, 100x80 mm (BOM B-32)
R_plate = 0.05/(k_al*0.080*0.005)              # 50 mm conduction length in 80x5 mm section (ASSUMED geometry)
for h_ext in (100.0, 500.0):
    R_ext = 1/(h_ext*A_hull_out)
    R["thermal_cond_hext%d" % int(h_ext)] = dict(R_pad=R_pad, R_plate=R_plate,
        dT_jetson_12W=12*(R_pad+R_plate+R_wall+R_ext), dT_jetson_25W=25*(R_pad+R_plate+R_wall+R_ext))
# internal gas pressure rise for a sealed hull (ideal gas, isochoric)
for dT in (10, 20, 30):
    R[f"p_int_rise_dT{dT}_kPa"] = 101.325*dT/298.15
    R[f"tierod_force_dT{dT}_N"] = (101.325e3*dT/298.15)*math.pi*a_seal**2
# CRC vs truncated HMAC
R["crc16_undetected"] = 2**-16
R["hmac32_forgery"] = 2**-32
with open(os.path.join(HERE, "results.json"), "w") as f:
    json.dump(R, f, indent=1, default=lambda o: float(o) if isinstance(o, (np.floating,)) else str(o))
