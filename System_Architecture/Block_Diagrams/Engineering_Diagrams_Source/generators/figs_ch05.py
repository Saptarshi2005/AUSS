from figreg import *
from svgkit import vwire, hwire, sgnd

NETLEG = [("net", "VBAT", "VBAT 14.8 V nom (16.8 V max)"), ("net", "V5", "+5 V regulated"), ("net", "GND", "GND / signal ground"),
          ("net", "PWM", "PWM 1100–1900 µs, 3.3 V"), ("net", "ANA", "Analog V / I sense 0–3.3 V"), ("net", "PHASE", "3-phase motor leads")]

@fig("5.1", "power_distribution_propulsion", "AUSS electrical schematic, Sheet 1 of 2: main battery, power distribution, Pixhawk 6C power and propulsion (6 × ESC / T200)", land=True)
def f():
    c = Canvas(1300, 900)
    c.frame("SHEET 1 — MAIN BATTERY, POWER DISTRIBUTION AND PROPULSION", sheet="Sheet 1 of 2", fig="Figure 5.1")
    # battery, switch, fuse
    top, bot = S.battery(c, 70, 170, 90, "BT1", "4S · 14.8 V nom\n16.8 V full", cells=4)
    c.poly([(70, 170), (70, 150), (110, 150)], net="VBAT")
    S.switch(c, 110, 150, ref="SW1")
    S.fuse(c, 166, 150, ref="F1", val="TBD")
    c.poly([(222, 150), (300, 150)], net="VBAT")
    c.poly([(70, 260), (70, 230 + 50), (240, 280), (240, 230), (300, 230)], net="GND")
    c.text(78, 296, "XT60 (PM02)", 10.5, fill=C['grey'])
    # PM1
    pm = S.ic(c, 300, 120, 170, 140, ref="PM1", name="PM02 V3", sub="60 A cont · 120 A <60 s",
              left=[("IN+", "XT60 +"), ("IN−", "XT60 −")], right=[("OUT+", "+"), ("OUT−", "−")],
              bottom=[(1, "5V"), (2, "5V"), (3, "CUR"), (4, "VOLT"), (5, "GND"), (6, "GND")], stub=0, pinsize=10.5)
    # PDB bars
    hwire(c, 150, 470, 1236, net="VBAT"); c.text(1236, 142, "PDB VBAT bus", 11, "end", "bold", C['vbat'])
    hwire(c, 190, 490, 1236, net="GND"); c.text(1236, 206, "PDB GND bus (single star point)", 11, "end", "bold")
    c.poly([(470, 230), (490, 230), (490, 190)], net="GND"); c.dot(490, 190)
    # ESCs + motors
    escx = [540 + i * 112 for i in range(6)]
    names = ["M1 front-right H", "M2 front-left H", "M3 rear-right H", "M4 rear-left H", "M5 left V", "M6 right V"]
    for i, x in enumerate(escx):
        c.box(x, 240, 90, 80, f"ESC{i+1}", "Basic ESC\n30 A", tsize=12.5, bsize=10.5)
        vwire(c, x + 22, 150, 240, net="VBAT", hops=(190,)); c.dot(x + 22, 150)
        c.poly([(x + 60, 190), (x + 60, 240)], net="GND"); c.dot(x + 60, 190)
        c.text(x + 22, 254, "V+", 9.5, "middle"); c.text(x + 60, 254, "V−", 9.5, "middle")
        # phases
        mx, my = x + 45, 410
        for k, px in enumerate((x + 20, x + 45, x + 70)):
            c.poly([(px, 320), (px, 360), (mx + (k - 1) * 12, my - 18)], net="PHASE")
            c.text(px, 333, "ABC"[k], 9.5, "middle", fill=C['grey'])
        S.motor(c, mx, my, 20)
        c.text(mx, my + 34, names[i].split(" ")[0] + " T200", 10.5, "middle", "bold")
        c.text(mx, my + 47, " ".join(names[i].split(" ")[1:]).replace(" H", " · horiz").replace(" V", " · vert"), 9.5, "middle", fill=C['grey'])
        # signal pins
        c.text(x + 84, 266, "S", 9.5, "end"); c.line(x + 90, 262, x + 98, 262, stroke=NET['PWM'][0], sw=1.6)
        c.text(x + 84, 314, "SG", 9, "middle")
        c.line(x + 84, 320, x + 84, 326, stroke=C['gnd'], sw=1.3); sgnd(c, x + 84, 326, None)
    # Pixhawk U1A
    u = S.ic(c, 290, 470, 220, 290, ref="U1A", name=None, sub=None,
             top=[(1, "5V"), (2, "5V"), (3, "CUR"), (4, "VOLT"), (5, "GND"), (6, "GND")],
             right=[(1, "VDD_SERVO"), (2, "IO_CH1"), (3, "IO_CH2"), (4, "IO_CH3"), (5, "IO_CH4"), (6, "IO_CH5"), (7, "IO_CH6"), (8, "IO_CH7"), (9, "IO_CH8"), (10, "GND")],
             stub=22, pinsize=10.5, pitch=26)
    c.text(298, 504, "POWER1 (JST-GH 6)", 10.5, fill=C['grey']); c.text(330, 640, "PIXHAWK 6C", 15, "middle", "bold", C['navy'], rot=-90); c.text(352, 640, "unit A: power + PWM", 10.5, "middle", fill=C['grey'], rot=-90)
    c.text(450, 815, "I/O PWM OUT (MAIN, JST-GH 10, via PWM breakout)", 10.5, "end", fill=C['grey'])
    nets = ["V5", "V5", "ANA", "ANA", "GND", "GND"]
    for k in range(6):
        x = pm["B" + str(k + 1)][0]
        c.poly([pm[str(k + 1)], (x, u[str(k + 1)][1])] if False else [(x, 260), (x, 448)], net=nets[k])
    c.tag(385, 360, "6-pin JST-GH → POWER1 (supplied cable)", size=10.5)
    # PWM routing
    for i in range(6):
        px, py = u["R" + str(i + 2)]
        chx = escx[i] + 98
        c.poly([(px, py), (chx, py), (chx, 262)], net="PWM")
        c.text(px + 8, py - 4, f"PWM{i+1}", 9.5, fill=NET['PWM'][0])
    c.nc(u['R1'][0] + 6, u['R1'][1]); c.text(u['R1'][0] + 16, u['R1'][1] + 4, "NC — do not power servo rail", 10, fill=C['warnline'])
    for k in ('R8', 'R9'):
        c.nc(u[k][0] + 6, u[k][1]); c.text(u[k][0] + 16, u[k][1] + 4, "spare (lights / tilt)", 10, fill=C['grey'])
    c.line(u['R10'][0], u['R10'][1], u['R10'][0] + 20, u['R10'][1], stroke=C['gnd'], sw=1.3); sgnd(c, u['R10'][0] + 20, u['R10'][1], "SGND (common)")
    # U2 buck and F2 taps
    vwire(c, 1250, 150, 700, net="VBAT", hops=(190,)); c.dot(1250, 150)
    c.text(1258, 236, "AUX", 10, fill=C['vbat'])
    c.poly([(1250, 670), (1180, 670)], net="VBAT"); c.dot(1250, 670)
    b = S.ic(c, 1000, 645, 180, 80, ref="U2", name="5 V buck", sub="VIN 7–28 V → 5.1 V ≥ 3 A", right=[("", "VIN"), ("", "GND")], stub=0, pinsize=10)
    c.poly([(1180, 700), (1200, 700)], net="GND"); c.gnd(1200, 700)
    c.poly([(1000, 665), (980, 665)], net="V5"); c.offsheet(980, 665, "+5V_COMP → Sheet 2 (Pi 4 USB-C)", "left", C['v5'])
    c.line(1000, 705, 985, 705, stroke=C["gnd"], sw=1.4); c.gnd(985, 705)
    S.fuse(c, 1250, 700, "v", 50, "F2", "1 A")
    c.poly([(1250, 750), (1250, 765), (1180, 765)], net="VBAT"); c.offsheet(1180, 765, "VBAT_FX → Sheet 2 (Fathom-X 7–28 V)", "left", C['vbat'])
    c.offsheet(870, 765, "GND_FX → Sheet 2", "left", C['gnd']); c.line(870, 765, 885, 765, stroke=C['gnd'], sw=1.4); c.gnd(885, 765)
    # notes / legend
    c.legend(20, 790, NETLEG, cols=3, colw=290, title="LEGEND")
    return c

@fig("5.2", "pixhawk_power_detail", "Pixhawk 6C power connections: PM02 V3 to POWER1, servo-rail and USB supply rules")
def f():
    c = Canvas(900, 460)
    pm = S.ic(c, 60, 90, 180, 230, ref="PM1", name="PM02 V3", sub="analog power module", namey="top",
              right=[(1, "VDD5V"), (2, "VDD5V"), (3, "CURRENT"), (4, "VOLTAGE"), (5, "GND"), (6, "GND")], stub=0, pitch=26, pinsize=10.5)
    u = S.ic(c, 520, 90, 200, 230, ref="U1A", name="PIXHAWK 6C", sub="POWER1 (JST-GH 6)", namey="top",
             left=[(1, "VDD5V_BRICK"), (2, "VDD5V_BRICK"), (3, "CURRENT"), (4, "VOLTAGE"), (5, "GND"), (6, "GND")], stub=0, pitch=26, pinsize=10.5)
    nets = ["V5", "V5", "ANA", "ANA", "GND", "GND"]; lab = ["+5.2 V (3 A reg.)", "+5.2 V", "0–3.3 V ∝ current", "0–3.3 V ∝ voltage", "0 V", "0 V"]
    for k in range(6):
        a = pm[str(k + 1)]; b = u[str(k + 1)]
        c.poly([a, b], net=nets[k]); c.text((a[0] + b[0]) / 2, a[1] - 4, lab[k], 10, "middle", fill=NET[nets[k]][0])
    c.text(375, 76, "supplied 6-pin JST-GH cable (pin n ↔ pin n)", 11, "middle", "bold", C['navy'])
    c.note(60, 340, ["• ADC mapping: BATT_VOLT_PIN = 8, BATT_CURR_PIN = 4, BATT_MONITOR = 4 (CONFIRMED).",
                     "• Defaults BATT_VOLT_MULT = 18.182, BATT_AMP_PERVLT = 36.364 → calibrate with multimeter / clamp meter (§5.4).",
                     "• I/O PWM OUT pin 1 (VDD_SERVO) is NOT powered; ESCs need signal + ground only.",
                     "• USB from the Raspberry Pi and POWER1 may coexist (board designed for dual 5 V sources); no other 5 V back-feed.",
                     "• Port VCC (pin 1 of I2C/TELEM/GPS) is +5 V; signal pins are 3.3 V logic."], size=10.5, w=780)
    c.box(760, 120, 120, 60, "Raspberry Pi 4", "USB-A", tsize=11.5, bsize=10.5)
    c.arrow([(760, 150), (720, 150)], net="USB", arrow="both", label="USB-C", lpos=(740, 140))
    return c

@fig("5.3", "battery_monitoring", "Battery management and battery-monitoring arrangement: PM02 V3 analog sensing to the Pixhawk and BMS / INA228 state-of-charge path to the Teensy")
def f():
    c = Canvas(900, 470)
    c.status_box(40, 60, 150, 90, "BT1 4S pack", "4S10P Li-ion (BOM rec.)\nor 4S LiPo (ArduSub)\nTBD — MH-EVR-07", tsize=12.5, bsize=10.5)
    c.status_box(240, 60, 150, 90, "4S protection BMS", "≥ 60 A cont. (BOM)\nOVP 4.25 V · UVP ~2.8 V\nmodel TBD", status="tbd", tsize=12.5, bsize=10.5)
    c.status_box(440, 60, 150, 90, "Shunt 0.5 mΩ", "4-terminal, 75 mV/150 A\n(BOM item 53)", status="tbd", tsize=12.5, bsize=10.5)
    c.status_box(640, 60, 220, 90, "SW1 → F1 → PM02 V3 → PDB", "main current path (Fig. 5.1)", tsize=12.5, bsize=10.5)
    for x1, x2 in ((190, 240), (390, 440), (590, 640)):
        c.arrow([(x1, 105), (x2, 105)], net="VBAT")
    c.status_box(440, 220, 150, 80, "INA228 (I²C)", "20-bit, coulomb count\nTeensy bus & addr TBD", status="tbd", tsize=12.5, bsize=10.5)
    c.arrow([(470, 150), (470, 220)], net="ANA", label="Kelvin sense", lpos=(470, 190), lanchor="middle")
    c.arrow([(560, 150), (560, 220)], net="ANA")
    c.status_box(640, 220, 220, 80, "PM02 V3 → POWER1", "pins 3 CUR / 4 VOLT (analog)\n→ ArduSub BATT monitor", tsize=12.5, bsize=10.5)
    c.status_box(640, 350, 220, 80, "Pixhawk 6C / ArduSub", "battery V/I → MAVLink\n→ QGC / dashboard", tsize=12.5, bsize=10.5)
    c.arrow([(750, 300), (750, 350)], net="ANA")
    c.status_box(330, 350, 260, 80, "Teensy 4.1", "SOC% for 20 % latching trigger\n(master §4.7, SAT FSM)", tsize=12.5, bsize=10.5)
    c.arrow([(515, 300), (515, 350)], net="SDA", label="I²C (pins TBD)", lpos=(560, 330), lanchor="start")
    c.arrow([(315, 150), (315, 390), (330, 390)], net="TBD", label="master: custom BMS → SOC\nover I²C — interface TBD", lpos=(60, 240), lanchor="start")
    c.note(40, 300 + 150, ["Two independent monitors exist: ArduSub (PM02, analog) and Teensy (BMS/INA228, I²C). Their agreement, SOC algorithm and the",
                           "source used for the 20 % trigger are not specified — MH-EVR-08. Calibrate PM02 per §5.4 before setting MOT_BAT_CURR_MAX."], size=10.5, w=820, stroke=C['warnline'])
    c.h = 500
    return c

@fig("5.4", "power_conditioning", "Regulated supply input stage: transient suppression, ideal-diode reverse-polarity protection, LC π-filters, synchronous buck, SATCOM reservoir and 3.3 V LDO (master §3.5)", land=True)
def f():
    c = Canvas(1300, 740)
    c.frame("LOGIC-SUPPLY CONDITIONING CHAIN (custom motherboard, master §3.5) — simplified functional schematic", sheet="Sheet 1 of 1", fig="Figure 5.4")
    y = 300
    c.offsheet(30, y, "VBAT_IN (feed TBD)", "right", C['vbat']); hwire(c, y, 190, 380, net="VBAT")
    c.dot(260, y); S.diode(c, 260, y, "v_up", 60, "D1", None, kind="tvs"); c.gnd(260, y + 60)
    c.text(280, y + 90, "TVS SMBJ28A / SMCJ30A", 10, fill=C['grey']); c.text(280, y + 104, "re-select for 4S — VERIFY", 10, fill=C['warnline'])
    cx, cy = 420, y - 12
    c.add(f'<g transform="rotate(90 {cx} {cy})">'); S.nmos(c, cx, cy, None, None); c.add('</g>')
    Sx, Dx, Gp = (cx - 34, y), (cx + 34, y), (cx - 12, cy - 30)
    c.text(cx, y + 40, "Q1", 11.5, "middle", "bold"); c.text(cx, y + 54, "N-MOSFET ≤ 2 mΩ", 10, "middle", fill=C['grey']); c.text(cx, y + 67, "(BOM: CSD18540Q5B)", 10, "middle", fill=C['grey'])
    u3 = S.ic(c, 345, 120, 150, 64, ref="U3", name="LM74700-Q1", sub="ideal-diode controller",
              bottom=[("", "ANODE"), ("", "GATE"), ("", "CATHODE")], stub=24, pinsize=10)
    c.poly([u3['ANODE'], (u3['ANODE'][0], y)], net="SIG"); c.dot(u3['ANODE'][0], y)
    c.poly([u3['GATE'], (u3['GATE'][0], Gp[1] - 8), (Gp[0], Gp[1] - 8), Gp], net="SIG")
    c.poly([u3['CATHODE'], (u3['CATHODE'][0], y)], net="SIG"); c.dot(u3['CATHODE'][0], y)
    c.text(510, 140, "GND & support parts per TI datasheet", 10, fill=C['warnline']); c.text(510, 154, "(pin numbers not in source — VERIFY)", 10, fill=C['warnline'])
    hwire(c, y, Dx[0], 560, net="VBAT")
    c.dot(560, y); S.capacitor(c, 560, y, "v", 50, "C1", "22 µF"); c.gnd(560, y + 50)
    S.inductor(c, 560, y, "h", 100, None, None); c.text(610, y - 22, "L1 10 µH (Isat ≥ 6 A)", 10.5, "middle", "bold")
    c.dot(660, y); S.capacitor(c, 660, y, "v", 50, "C2", "22 µF"); c.gnd(660, y + 50)
    c.text(610, y + 90, "input π-filter (22 µF low-ESR ceramic)", 10, "middle", fill=C['grey'])
    hwire(c, y, 660, 740, net="VBAT")
    S.ic(c, 740, y - 50, 170, 120, ref="U4", name="TPS54560", sub=None, left=[("", "VIN")], right=[("", "VOUT")], bottom=[("", "GND")], stub=0, pinsize=10)
    c.text(825, y + 30, "sync buck (alt. LM2596S)", 10, "middle", fill=C["grey"]); c.gnd(825, y + 70); c.text(825, y + 118, "L, C_out, FB divider per datasheet — TBD", 10, "middle", fill=C['warnline'])
    hwire(c, y, 910, 960, net="V5")
    c.dot(960, y); S.capacitor(c, 960, y, "v", 50, "C3", "22 µF"); c.gnd(960, y + 50)
    S.inductor(c, 960, y, "h", 90, None, None); c.text(1005, y - 22, "L2 10 µH", 10.5, "middle", "bold")
    c.dot(1050, y); S.capacitor(c, 1050, y, "v", 50, "C4", "22 µF"); c.gnd(1050, y + 50)
    c.text(1005, y + 104, "output π-filter", 10, "middle", fill=C['grey'])
    hwire(c, y, 1050, 1240, net="V5"); c.supply(1240, y, "+5V CLEAN")
    c.dot(1100, y); c.dot(1170, y)
    vwire(c, 1170, y, y + 150, net="V5"); S.ferrite(c, 1170, y + 150, "h", 56, "FB1", "≥ 2 A")
    c.dot(1226, y + 150); S.capacitor(c, 1226, y + 150, "v", 50, None, None, polar=True); c.gnd(1226, y + 200)
    c.text(1238, y + 168, "C5", 11, weight="bold"); c.text(1130, y + 228, "C5 470 µF low-ESR ≥ 10 V", 10, "middle"); c.text(1130, y + 242, "→ RockBLOCK 5V In (pin 8)", 10.5, "middle", "bold", C['v5'])
    vwire(c, 1100, y, y + 280, net="V5")
    S.ic(c, 1040, y + 280, 130, 70, ref="U5", name="3.3 V LDO", sub=None, top=[("", "IN")], left=[("", "GND")], right=[("", "OUT")], stub=0, pinsize=10)
    c.line(1040, y + 315, 1020, y + 315, stroke=C['gnd'], sw=1.4); c.gnd(1020, y + 315)
    hwire(c, y + 315, 1170, 1220, net="V33"); c.supply(1220, y + 315, "+3.3V")
    c.text(1105, y + 368, "500 mA (BOM: TI TLV75533)", 10, "middle", fill=C['grey'])
    c.legend(30, 420, [("net", "VBAT", "Battery input"), ("net", "V5", "+5 V"), ("net", "V33", "+3.3 V"), ("net", "SIG", "control"), ("net", "GND", "ground")], cols=1, colw=180, title="LEGEND")
    c.note(250, 470, ["• Chain (master §3.5): [Raw V_BAT] → TVS → ideal diode / PFET → LC π-filter → buck → +5 V clean.",
                      "• Values shown are those documented (L 10 µH, C 22 µF, 470 µF + ferrite); all other values and pin numbers → TBD at PCB design.",
                      "• TVS documented for 6S; bus is 4S (16.8 V max) — BOM recommends re-selection (e.g. SMCJ18A family) — VERIFY.",
                      "• RockBLOCK 9603 5 V input is limited to 450 mA (super-capacitor buffered); keep C5 + FB1 (MH-EVR-16).",
                      "• Feed point of this stage within the ArduSub power path (PDB AUX vs own fused branch) is not specified — MH-EVR-12."], size=10.5, w=660)
    return c

@fig("5.5", "satcom_power_distribution", "SATCOM / actuator power distribution (SATCOM handbook Diagram 4): battery, BMS, kill switch, fused branches and regulated rails")
def f():
    c = Canvas(900, 520)
    top, bot = S.battery(c, 60, 120, 90, "BT", "pack V_BAT\n(TBD)", cells=4)
    c.poly([(60, 120), (60, 80), (90, 80)], net="VBAT"); S.fuse(c, 90, 80, ref="F0", val="main TBD A")
    c.poly([(146, 80), (180, 80)], net="VBAT")
    c.status_box(180, 55, 120, 50, "BMS", "custom (source)", tsize=12, bsize=10.5)
    c.poly([(300, 80), (330, 80)], net="VBAT"); S.switch(c, 330, 80, ref="kill switch")
    c.poly([(386, 80), (420, 80), (420, 470)], net="VBAT"); c.text(430, 74, "main bus V_BAT", 11, weight="bold", fill=C['vbat'])
    c.poly([(60, 210), (60, 480)], net="GND"); c.gnd(60, 480); c.text(76, 498, "star ground", 10.5)
    br = [("5 V buck regulator", "output current TBD", ["Teensy 4.1 VIN (5 V)", "RockBLOCK 5V In (≤ 450 mA)", "Bar30 via Teensy 3.3 V"]),
          ("Actuator rail V_ACT", "voltage TBD", ["Pump Q1 / solenoid Q2"]),
          ("Jetson supply", "per Jetson spec (9–20 V, BOM)", ["Jetson Orin Nano"]),
          ("ESC / thruster rail", "per ESC spec", ["ESCs (selected: PM02 + PDB)"])]
    for i, (t, sub, loads) in enumerate(br):
        y = 140 + i * 95
        c.dot(420, y + 20); S.fuse(c, 420, y + 20, ref=None, val=None, L=60); c.text(450, y + 8, "TBD A", 10, "middle", fill=C['warnline'])
        c.status_box(500, y, 170, 50, t, sub, tsize=12, bsize=10.5, status="tbd" if i else "ok")
        c.poly([(480, y + 20), (500, y + 20)], net="VBAT")
        for j, ld in enumerate(loads):
            c.arrow([(670, y + 10 + j * 16), (690, y + 10 + j * 16)], net="V5" if i == 0 else "VBAT", sw=1.2)
            c.text(694, y + 14 + j * 16, ld, 10)
    c.note(40, 520, ["Every branch is fused; logic/SATCOM supply separated from actuator and thruster switching. All values TBD (SATCOM handbook)."], size=10.5, w=820)
    c.h = 560
    return c

@fig("5.6", "pcb_stackup", "Custom 4-layer FR4 motherboard stack-up (2 oz outer / 1 oz inner)")
def f():
    c = Canvas(900, 330)
    layers = [("L1 Top — signal & low-power (2 oz, 70 µm)", "#e8a87c", "diff pairs, I²C, SPI, UART, headers"),
              ("prepreg", "#d7e3c8", ""), ("L2 Inner 1 — solid GND plane (1 oz)", "#bdbdbd", "100 % unbroken reference; no signals"),
              ("core FR4", "#d7e3c8", ""), ("L3 Inner 2 — power planes (1 oz)", "#ef9a9a", "split: VBAT, +5 V, +3.3 V"),
              ("prepreg", "#d7e3c8", ""), ("L4 Bottom — high-current power (2 oz, 70 µm)", "#e8a87c", "wide pours for ESC/VBAT feeds (if routed on-board)")]
    y = 30
    for name, col, fn in layers:
        h = 34 if "L" in name[:2] else 20
        c.rect(60, y, 420, h, fill=col, stroke=C['ink'], sw=1)
        c.text(70, y + h / 2 + 4, name, 11.5 if h > 20 else 10.5, weight="bold" if h > 20 else "normal")
        if fn: c.text(500, y + h / 2 + 4, fn, 11)
        y += h + 2
    c.note(60, y + 20, ["Via transitions L4→L3: one 0.3 mm via ≈ 1.5–2 A → stitching arrays of 8–12 vias (3×3 or 4×4) at every high-current point.",
                        "In the selected configuration thruster current flows through the PDB (Fig. 5.1); on-board ESC pours apply only if ESC feeds",
                        "are routed on the motherboard — decision TBD (MH-EVR-12)."], size=10.5, w=780)
    return c

if __name__ == "__main__":
    render()
