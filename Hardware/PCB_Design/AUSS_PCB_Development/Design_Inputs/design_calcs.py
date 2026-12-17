"""AUSS PCB Rev A - design calculations for the as-drawn schematic values.
Each line: id, quantity, value, unit, basis. Basis tags: EXT = manufacturer datasheet value, SRC = AUSS master handbook,
ASM = assumption (to be confirmed), PRO = chosen design value, CALC = derived here.  Run: python3 design_calcs.py"""
import math, json
rows = []
def r(cid, q, v, unit, basis):
    rows.append(dict(id=cid, q=q, v=v, unit=unit, basis=basis))
    return v
# ---------------- bus ----------------
VMAX, VNOM, VMIN = 16.8, 14.8, 11.2
r('B-01', 'Bus range (4S Li-ion, BMS UVP 2.8 V/cell)', '11.2 - 16.8', 'V', 'SRC; battery spec open (D-01)')
# ---------------- 5 V budget (from handbook) ----------------
I5w = 2.16; I5t = 0.65
r('P-01', '+5V_SYS worst-case load (incl. +5V_AUX options)', I5w, 'A', 'CALC handbook Table 8.1 (ASM loads)')
r('P-02', 'Buck rating vs worst case', 5.0 / I5w, 'x', 'EXT TPS54560B 5 A')
# ---------------- TPS54560B ----------------
RT = 191.0
fsw = 92471 * RT ** -0.991
r('C-01', 'Switching frequency, RT = 191 k', fsw, 'kHz', 'EXT f = 92471*RT^-0.991')
Rt, Rb, Vref = 52.3, 10.0, 0.8
Vo = Vref * (1 + Rt / Rb)
r('C-02', 'Output voltage (52.3k/10.0k, Vref 0.8 V)', Vo, 'V', 'EXT Vref 0.8 V +/-1 %')
Vo_max = 0.808 * (1 + Rt * 1.01 / (Rb * 0.99)); r('C-02a', 'Output, worst-case tolerance stack (1 % R, 1 % Vref)', Vo_max, 'V', 'CALC; < 5.4 V RockBLOCK max')
R1, R2, I1, Ih, Ve = 294e3, 38.3e3, 1.2e-6, 3.4e-6, 1.2
Vstart = Ve + R1 * (Ve / R2 - I1); Vstop = Vstart - R1 * Ih
r('C-03', 'EN UVLO start / stop (294k/38.3k)', '%.2f / %.2f' % (Vstart, Vstop), 'V', 'EXT I1 1.2 uA, Ihys 3.4 uA, Vena 1.2 V')
D_max = Vo / VMIN; D_min = Vo / VMAX
ton_min = D_min / (fsw * 1e3)
r('C-04', 'Minimum on-time at 16.8 V (limit 135 ns typ)', ton_min * 1e9, 'ns', 'CALC')
L = 10e-6
for V in (VMIN, VNOM, VMAX):
    dI = (V - Vo) * Vo / (V * L * fsw * 1e3)
    r('C-05', 'Inductor ripple at %.1f V (L = 10 uH)' % V, dI, 'A p-p', 'CALC')
dImax = (VMAX - Vo) * Vo / (VMAX * L * fsw * 1e3)
r('C-06', 'Inductor peak at 3 A out', 3 + dImax / 2, 'A', 'CALC')
r('C-07', 'XAL1010-103 Isat (30 %) vs HS current limit max 9.5 A', 17.5, 'A', 'EXT Coilcraft; EXT TI 6.3/7.9/9.5 A')
r('C-08', 'XAL1010-103 copper loss at 3 A (DCR 14.8 mOhm max)', 3 ** 2 * 0.0148, 'W', 'CALC')
Ceff = 60e-6  # 2 x 47 uF 10 V X7R at 5 V bias (ASM ~ 64 % retained)
r('C-09', 'Effective Cout (2 x 47 uF 10 V X7R at 5 V)', 60, 'uF', 'ASM DC-bias derating ~35 %; confirm with Murata SimSurfing')
fp = 3.0 / (2 * math.pi * Vo * Ceff); fz = 1 / (2 * math.pi * 0.0025 * Ceff)
fco = math.sqrt(math.sqrt(fp * fz) * math.sqrt(fp * fsw * 1e3 / 2))
r('C-10', 'Modulator pole / ESR zero', '%.2f kHz / %.0f kHz' % (fp / 1e3, fz / 1e3), '', 'EXT TI design equations')
r('C-11', 'Target crossover (geometric mean)', fco / 1e3, 'kHz', 'CALC')
gmps, gmea = 17.0, 350e-6
Rc = 2 * math.pi * fco * Ceff * Vo / (gmps * Vref * gmea)
Cc = 1 / (2 * math.pi * Rc * fp)
Cc2 = max(1 / (math.pi * Rc * fsw * 1e3), Ceff * 0.0025 / Rc)
r('C-12', 'Rcomp calc / fitted', '%.2f k / 11.3 k' % (Rc / 1e3), '', 'EXT gm_ps 17 A/V, gm_ea 350 uA/V')
r('C-13', 'Ccomp calc / fitted', '%.2f nF / 8.2 nF' % (Cc * 1e9), '', 'CALC')
r('C-14', 'Ccomp2 calc / fitted', '%.1f pF / 56 pF' % (Cc2 * 1e12), '', 'CALC')
r('C-15', 'Output ripple (ceramic)', dImax / (8 * fsw * 1e3 * Ceff) * 1e3, 'mV p-p', 'CALC')
Vf = 0.5
Pd = Vf * 3.0 * (1 - D_min)
r('C-16', 'D102 B560C conduction loss at 3 A, 16.8 V (Vf 0.5 V)', Pd, 'W', 'ASM Vf; SMC on pour')
eta = 0.85
r('C-17', 'Buck input current at 3 A out, 11.2 V (eta 0.85)', 5 * 3 / eta / VMIN, 'A', 'ASM eta')
# input pi filter
L1 = 10e-6; Cf = 3 * 6.5e-6
Z0 = math.sqrt(L1 / Cf); f0 = 1 / (2 * math.pi * math.sqrt(L1 * Cf))
Zin = VMIN ** 2 / (5 * 3 / eta)
r('C-18', 'Input filter (L101 10 uH, 3 x 10 uF eff 6.5 uF): f0 / Z0', '%.1f kHz / %.2f Ohm' % (f0 / 1e3, Z0), '', 'CALC; ASM 10 uF 50 V at 16 V ~ 6.5 uF')
r('C-19', 'Converter |Zin| at 11.2 V, 15 W in', Zin, 'Ohm', 'CALC; Middlebrook: filter Zout peak must be << |Zin|')
Rd_opt = Z0; Q_undamped = Z0 / 0.02
r('C-20', 'Undamped Q (DCR+ESR ~ 20 mOhm) -> peak', '%.0f -> %.1f Ohm' % (Q_undamped, Z0 * Q_undamped), '', 'CALC: unacceptable, hence C109')
r('C-21', 'C109 100 uF FK (ESR ~0.3 Ohm ASM) damping: peak Zout approx', 'about 1 - 2', 'Ohm', 'CALC (Rd ~ Z0, Cd/C ~ 5); verify in V-06')
# ---------------- protection ----------------
r('T-01', 'D101 SMCJ18CA VRWM / VBR min / VC @ Ipp', '18 / 20.0 / 29.2', 'V', 'EXT Littelfuse SMCJ (CA = bidirectional)')
r('T-02', 'Margin VRWM vs 16.8 V bus', 18 - VMAX, 'V', 'CALC')
r('T-03', 'Clamp vs LM74700 (65 V), TPS54560B (60 V op/65 V abs), TPS1663 (60 V op, 67 V abs)', 'VC 29.2 < 60', 'V', 'EXT')
r('T-04', 'Clamp vs Jetson carrier 20 V max: protected by U104 OVP', 'OVP 18.7 V rising', '', 'CALC; D-05')
Ra, Rb2, Rc2 = 274e3, 16.9e3, 20e3
Rtot = Ra + Rb2 + Rc2
uv_r, uv_f = 1.2 * Rtot / (Rb2 + Rc2), 1.122 * Rtot / (Rb2 + Rc2)
ov_r, ov_f = 1.2 * Rtot / Rc2, 1.122 * Rtot / Rc2
r('E-01', 'TPS1663 UVLO rising / falling (274k/16.9k/20k)', '%.2f / %.2f' % (uv_r, uv_f), 'V', 'EXT thresholds 1.2 / 1.122 V +/-2 %')
r('E-02', 'TPS1663 OVP rising / falling', '%.2f / %.2f' % (ov_r, ov_f), 'V', 'EXT')
r('E-03', 'Divider current at 16.8 V (leakage 150 nA max -> error)', '%.1f uA (%.2f %%)' % (VMAX / Rtot * 1e6, 0.15 / (VMAX / Rtot * 1e6) * 100), '', 'CALC')
for name, R_ in (('U104 Jetson', 4.53), ('U105 V_ACT (provisional)', 3.57)):
    r('E-04', 'ILIM %s: R = %.2f k' % (name, R_), 18 / R_, 'A (+/-7 %)', 'EXT I = 18/R(kOhm), 3-30 k')
tdv = 20.8e3 * VMAX * 22e-9
r('E-05', 'Output slew time, C_dVdT 22 nF at 16.8 V', tdv * 1e3, 'ms', 'EXT t = 20.8e3*Vin*C')
r('E-06', 'Inrush into 470 uF load at that slew', 470e-6 * VMAX / tdv, 'A', 'CALC (carrier input C unknown, D-05)')
r('E-07', 'IMON full scale: 6 A x 27.9 uA/A x 16.9 k', 6 * 27.9e-6 * 16.9e3, 'V', 'EXT gain; max 30.14 uA/A -> %.2f V' % (6 * 30.14e-6 * 16.9e3))
r('E-08', 'TPS1663 dissipation at 4 A / 6 A (31 mOhm typ, ASM 45 mOhm hot)', '%.2f / %.2f' % (16 * 0.045, 36 * 0.045), 'W', 'CALC; RthJA 31.4 C/W -> %.0f C rise at 6 A' % (36 * 0.045 * 31.4))
r('E-09', 'SHDN pull-down: internal source ~10 uA; 10 k -> V at pin', 10e-6 * 10e3, 'V', 'EXT V_SHUTF 0.8 V; 100 k would give ~1 V (fails)')
# LM74700 / Q101
for I in (6.6, 11.9):
    r('Q-01', 'Q101 conduction loss at %.1f A (2.2 mOhm max at 10 V)' % I, I * I * 0.0022, 'W', 'EXT CSD18540Q5B')
r('Q-02', 'LM74700 VCAP >= 10 x Ciss(max 4.23 nF)', 0.0423, 'uF (0.1 uF fitted)', 'EXT')
r('Q-03', 'Q101 Vth max vs LM74700 guidance (2 V max)', 2.3, 'V', 'EXT - flag: Vth max 2.3 V exceeds 2 V guidance; gate drive 15 V clamps; review item R-07')
# fuses
r('F-01', 'F101 3 A on +5V_CTRL (PCB-02 worst ~1.0 A)', 3.0, 'A', 'PRO; 466-series I2t vs 22 AWG harness to confirm')
r('F-02', 'F102 2 A on +5V_AUX (Ethernet switch <=0.4 A, Ping2 0.9 A pk)', 2.0, 'A', 'PRO')
r('F-03', 'F201 PTC 0.5 A hold on +5V_DRV (load < 30 mA)', 0.5, 'A', 'PRO')
r('F-04', 'Upstream F_E 15 A vs J101 XT60 (30 A cont.) and 14 AWG', 'coordinated', '', 'EXT XT60 rating; SRC F_E')
# PCB-03
for I in (2.0, 6.0):
    r('D-01', 'Q301 conduction at %.0f A (Rds 3.3 mOhm max at 4.5 V, x1.5 hot)' % I, I * I * 0.0033 * 1.5, 'W', 'EXT; CALC')
r('D-02', 'Gate charge 20 nC at 4.5 V via SN74LV1T125 (~8 mA) -> edge', 20e-9 / 8e-3 * 1e6, 'us', 'EXT')
r('D-03', 'Valve clamp Vds peak = V_ACT + Vf + Vz (24 V)', VMAX + 0.7 + 24, 'V', 'CALC vs 60 V rating (%.0f %%)' % ((VMAX + 24.7) / 60 * 100))
Lc, Ic, Rc_ = 50e-3, 0.8, 15.0
r('D-04', 'Coil energy (ASM 50 mH, 0.8 A)', 0.5 * Lc * Ic ** 2 * 1e3, 'mJ', 'ASM coil data (D-12)')
r('D-05', 'Decay time diode only / diode + 24 V Zener (to 10 %)', '%.1f / %.1f' % (Lc / Rc_ * math.log(10) * 1e3 * 1, Lc * Ic / (24 + 0.7 + Ic * Rc_ / 2) * 1e3 * 1.15), 'ms', 'CALC approximations; ASM R 15 Ohm')
r('D-06', 'Coil power ratio 12 V coil on 16.8 V bus', (VMAX / 12) ** 2, 'x', 'CALC - D-13 decision required')
# shunt
Rsh = 0.5e-3
for I in (7, 62, 100, 150):
    r('S-01', 'Shunt Vsh / P at %d A' % I, '%.1f mV / %.1f W' % (I * Rsh * 1e3, I * I * Rsh), '', 'CALC; INA228 ADCRANGE 0 = +/-163.84 mV')
CL = 150 / 2 ** 19
r('S-02', 'CURRENT_LSB for 150 A', CL * 1e6, 'uA', 'EXT eq. 3')
r('S-03', 'SHUNT_CAL = 13107.2e6 x LSB x R', 13107.2e6 * CL * Rsh, '', 'EXT eq. 2 (=1875)')
r('S-04', 'Filter 2 x 10 Ohm + 100 nF differential: fc', 1 / (2 * math.pi * 20 * 100e-9) / 1e3, 'kHz', 'CALC; R <= 100 Ohm per TI')
# I2C / logic
Cb, tr_max, Vol, Iol, Vdd = 100e-12, 300e-9, 0.4, 3e-3, 3.3
Rmax = tr_max / (0.8473 * Cb); Rmin = (Vdd - Vol) / Iol
r('I-01', 'I2C pull-up range (Fm, Cb 100 pF ASM)', '%.0f - %.0f' % (Rmin, Rmax), 'Ohm', 'CALC NXP UM10204')
r('I-02', 'Rise time with 2.2 k', 0.8473 * 2.2e3 * Cb * 1e9, 'ns', 'CALC')
r('I-03', 'SN74LV1T125 at VCC 5 V: VIH min for 3.3 V input', 2.0, 'V', 'EXT LV1T family (3.3 V logic compatible)')
r('I-04', 'RockBLOCK OnOff: Q201 off-state leakage (BSS138 Idss) vs 1 uA limit', '<= 0.5 at 25 C (verify hot)', 'uA', 'EXT onsemi; EXT Ground Control')
r('I-05', 'NetAv clamp current if module drives 5 V: (5 - 3.6)/4.7k', (5 - 3.6) / 4.7e3 * 1e3, 'mA', 'CALC; BAT54S to +3V3_P')
r('I-06', 'TLV75533 dissipation (5.0 -> 3.3 V at 150 mA ASM)', 1.7 * 0.15, 'W', 'CALC; SOT-23-5 RthJA ~ 200 C/W -> ~50 C rise')
r('I-07', 'U202 rise time with CT 10 nF at 5 V (SR = 0.55 CT + 30 us/V)', (0.55 * 10000 + 30) * 5 / 1e3, 'ms', 'EXT TPS22918')
r('I-08', 'Inrush into C201 470 uF at that slew', 470e-6 * 5 / ((0.55 * 10000 + 30) * 5e-6), 'A', 'CALC')
r('I-09', 'QOD discharge tau with 100 R + ~24 R (470 uF)', 124 * 470e-6 * 1e3, 'ms', 'CALC; 100 R 0805 peak 0.2 W')
# copper (IPC-2221 external, dT 20 C)
def w_ipc(I, oz, dT=20, k=0.048):
    A = (I / (k * dT ** 0.44)) ** (1 / 0.725)  # mil^2
    return A / (oz * 1.378) * 0.0254
for I, oz in ((12, 2), (6, 2), (4, 2), (3, 2), (3, 1), (1, 1)):
    r('W-01', 'IPC-2221 external width for %d A, %d oz, dT 20 C' % (I, oz), w_ipc(I, oz), 'mm', 'IPC-2221 (conservative; IPC-2152 not used)')
r('W-02', 'Via 0.3 mm drill, 25 um plating, 1.6 mm: resistance', 1.72e-8 * 1.6e-3 / (math.pi * 0.3e-3 * 25e-6) * 1e3, 'mOhm', 'CALC; current per via ~1 A design')
r('W-03', 'Mast feed: 24 AWG paired, 2 m, 0.5 A -> drop each way', 0.5 * 84.2e-3 * 2 / 2, 'V', 'CALC (2 cores per conductor)')
r('W-04', 'Micro-Fit 3.0 per-contact rating (18 AWG, 2-ckt) vs 4 A Jetson on 2 contacts', '8.5 A rated; 2 A per contact', '', 'EXT Molex 43045 series; derate per multi-circuit chart')
json.dump(rows, open('/home/claude/cad/calc/design_calcs.json', 'w'), indent=1)
for x in rows:
    v = x['v']; vs = ('%.4g' % v) if isinstance(v, (int, float)) else v
    print('%-5s %-78s %-24s %-10s %s' % (x['id'], x['q'], vs, x['unit'], x['basis']))
