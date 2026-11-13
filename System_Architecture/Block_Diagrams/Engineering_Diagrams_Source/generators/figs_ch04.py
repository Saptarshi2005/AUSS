from figreg import *
from svgkit import vwire, hwire, sgnd

@fig("4.1", "complete_electrical_architecture", "Complete AUSS electrical architecture: power domains, processors, buses and connectors (system level; supply connections shown by net labels)", land=True)
def f():
    c = Canvas(1300, 860)
    c.frame("COMPLETE AUSS ELECTRICAL ARCHITECTURE — power domains, buses, connectors", sheet="Sheet 1 of 1", fig="Figure 4.1")
    c.rect(20, 46, 290, 690, fill="#fbf5f5", stroke=C['vbat'], sw=1, dash="5,3", rx=6); c.text(30, 64, "POWER DOMAIN (PGND)", 12, weight="bold", fill=C['vbat'])
    c.rect(325, 46, 580, 690, fill="#f5f8fc", stroke=C['navy'], sw=1, dash="5,3", rx=6); c.text(335, 64, "AUTOPILOT, COMPANION AND COMPUTE (DGND)", 12, weight="bold", fill=C['navy'])
    c.rect(920, 46, 360, 690, fill="#fffaf2", stroke=C['expline'], sw=1, dash="5,3", rx=6); c.text(930, 64, "SATCOM / VBE CONTROLLER (DGND)", 12, weight="bold", fill=C['expline'])
    # power column (vertical chain)
    rows = [("BT1 4S pack", "14.8 V nom · 16.8 V max", "ok"), ("SW1 → F1", "main switch · fuse TBD", "ok"), ("PM1 PM02 V3", "V/I sense · 5.2 V / 3 A", "ok"),
            ("PDB VBAT / GND bus", "single star point", "ok")]
    for i, (t, b_, st) in enumerate(rows):
        c.status_box(40, 80 + i * 70, 250, 50, t, b_, status=st, tsize=12, bsize=10.5)
        if i: c.arrow([(165, 60 + i * 70), (165, 80 + i * 70)], net="VBAT")
    outs = [("ESC1–6 → T200 M1–M6", "Basic ESC 30 A (Fig. 5.1)", "ok", "PWM ← I/O PWM OUT"), ("U2 5 V buck ≥ 3 A", "+5V_COMP", "ok", "+5V_COMP"),
            ("F2 1 A", "VBAT_FX 7–28 V", "ok", "VBAT_FX"), ("Conditioning chain (Fig. 5.4)", "+5 V / +3.3 V logic", "tbd", "+5V_LOGIC"),
            ("Actuator rail V_ACT (Fig. 5.5)", "fused · voltage TBD", "tbd", "V_ACT"), ("Jetson rail 9–20 V", "fused branch — TBD (BOM)", "tbd", "J_RAIL")]
    c.poly([(30, 335), (30, 720)], net="VBAT")
    c.poly([(40, 335), (30, 335)], net="VBAT")
    for i, (t, b_, st, lab) in enumerate(outs):
        y = 370 + i * 60
        c.status_box(50, y, 200, 46, t, b_, status=st, tsize=11.5, bsize=10)
        c.poly([(30, y + 23), (50, y + 23)], net="VBAT"); c.dot(30, y + 23)
        if i: c.offsheet(252, y + 23, lab, "right", C['v5'] if '5V' in lab else C['vbat'] if lab != 'J_RAIL' else C['grey'], size=9.5)
    c.text(252, 398, "PWM ←", 9.5, fill=C['pwm'])
    # sensors
    c.status_box(345, 120, 120, 44, "U3 Bar30", "I²C 0x76", tsize=11.5, bsize=10)
    c.status_box(345, 180, 120, 44, "U4 PMW3901", "CX-OF 19 200 Bd", status="exp", tsize=11.5, bsize=10)
    c.status_box(345, 240, 120, 44, "U5 Ping2", "115 200 Bd", status="opt", tsize=11.5, bsize=10)
    pix = S.ic(c, 520, 100, 200, 320, ref="U1", name="Pixhawk 6C", sub="ArduSub 4.7.x · EKF3", namey="top",
               left=[("I2C", "I2C"), ("T2", "TELEM2"), ("T3", "TELEM3"), ("P1", "POWER1"), ("PWM", "I/O PWM OUT")],
               right=[("USB", "USB-C"), ("T1", "TELEM1 (spare)")], stub=55, pinsize=11, numcol="#ffffff", pitch=60)
    c.poly([(465, 142), (pix['I2C'][0], 142)] if abs(pix['I2C'][1]-142)<1 else [(465, 142), (480, 142), (480, pix['I2C'][1]), pix['I2C']], net="SDA")
    c.poly([(465, 202), (490, 202), (490, pix['T2'][1]), pix['T2']], net="RX", stroke=C['expline'])
    c.poly([(465, 262), (500, 262), (500, pix['T3'][1]), pix['T3']], net="RX")
    c.offsheet(pix['P1'][0], pix['P1'][1], "PM1 6-pin", "left", C['v5'], size=9.5)
    c.offsheet(pix['PWM'][0], pix['PWM'][1], "→ ESC1–6 S/SG", "left", C['pwm'], size=9.5)
    # Pi / tether
    c.status_box(780, 100, 115, 90, "U6 Pi 4", "BlueOS\n192.168.2.2", tsize=12, bsize=10.5)
    c.poly([pix['USB'], (750, pix['USB'][1]), (750, 150), (780, 150)], net="USB"); c.poly([pix['T1'], (pix['T1'][0] + 12, pix['T1'][1])], net="SIG"); c.nc(pix['T1'][0] + 12, pix['T1'][1])
    c.offsheet(837, 205, "+5V_COMP", "right", C['v5'], size=9.5); c.line(837, 190, 837, 205, stroke=C['v5'], sw=1.8)
    c.status_box(780, 230, 115, 60, "U7 Fathom-X", "vehicle", tsize=12, bsize=10.5)
    c.arrow([(810, 190), (810, 230)], net="ETH", arrow="both")
    c.offsheet(837, 305, "VBAT_FX", "right", C['vbat'], size=9.5); c.line(837, 290, 837, 305, stroke=C['vbat'], sw=1.8)
    c.status_box(780, 340, 115, 70, "Tether →", "U8 Fathom-X\n→ topside QGC", tsize=12, bsize=10.5)
    c.arrow([(810, 290), (810, 340)], net="TETH", arrow="both")
    # Jetson
    c.status_box(520, 470, 375, 120, None)
    c.text(707, 490, "U10 Jetson Orin Nano (ROS 2 Humble)", 13, "middle", "bold", C['navy'])
    for i, t in enumerate(["GbE ×1 · USB 3.2 · MIPI-CSI · M.2 NVMe", "robot_localization · Nav2 · MAVROS · YOLOv8 · OctoMap", "micro-ROS agent (↔ Teensy)", "MAVROS ↔ ArduSub physical link: TBD (MH-EVR-03)"]):
        c.text(532, 512 + i * 18, "▪ " + t, 11, fill=C['warnline'] if 'TBD' in t else C['ink'])
    c.offsheet(707, 470, "J_RAIL", "right", C['grey'], size=9.5)
    c.status_box(345, 620, 130, 46, "BNO085", "bus / pins TBD", status="tbd", tsize=11.5, bsize=10)
    c.status_box(490, 620, 130, 46, "Camera (BOM)", "USB UVC — verify", status="tbd", tsize=11.5, bsize=10)
    c.status_box(635, 620, 260, 46, "FLS · SSS · Ethernet switch (BOM)", "models / ports — To verify", status="tbd", tsize=11.5, bsize=10)
    c.arrow([(410, 620), (410, 530), (520, 530)], net="TBD"); c.arrow([(555, 620), (555, 590)], net="TBD"); c.arrow([(765, 620), (765, 590)], net="TBD")
    c.arrow([(620, 420), (620, 470)], net="TBD", arrow="both")
    # Teensy
    t = S.ic(c, 990, 300, 180, 250, ref="U20", name="Teensy 4.1", sub="3.3 V I/O · 4 mA/pin", namey="top",
             left=[("µROS", "micro-ROS"), ("VIN", "VIN"), ("I2C", "I²C (TBD)"), ("D", "depth src (TBD)")],
             right=[("8", "TX2"), ("7", "RX2"), ("4", "pin 4"), ("5", "pin 5"), ("?", "GPIO TBD")], stub=30, pinsize=11)
    c.poly([(895, 560), (930, 560), (930, t['µROS'][1]), t['µROS']], net="DATA"); c.text(925, t['µROS'][1] - 30, "USB / UDP", 9.5, "end", fill=C['navy'])
    c.offsheet(t['VIN'][0], t['VIN'][1], "+5V_LOGIC", "left", C['v5'], size=9.5)
    c.offsheet(t['I2C'][0], t['I2C'][1], "BMS/INA228", "left", C['grey'], size=9.5)
    c.status_box(1110, 90, 160, 70, "RockBLOCK 9603", "6 TXD(in) · 1 RXD(out)\n8 5V In · 10 GND", tsize=11.5, bsize=10)
    c.poly([t['8'], (1225, t['8'][1]), (1225, 160)], net="TX", arrow="end")
    c.poly([(1250, 160), (1250, t['7'][1]), t['7']], net="RX", arrow="end")
    c.offsheet(1190, 176, "+5V (C5/FB1)", "left", C['v5'], size=9.5); c.line(1190, 160, 1190, 176, stroke=C['v5'], sw=1.8)
    c.status_box(930, 92, 130, 70, "GNSS · probe", "OnOff · feedline\n≥ 8 cores (TBD)", status="tbd", tsize=11, bsize=10)
    c.status_box(995, 600, 130, 56, "Q1 pump drv", "→ M1 pump", tsize=11.5, bsize=10)
    c.status_box(1140, 600, 130, 56, "Q2 solenoid drv", "→ L1 valve", tsize=11.5, bsize=10)
    c.poly([t['4'], (1200, t['4'][1]), (1200, 585), (1060, 585), (1060, 600)], net="SIG")
    c.poly([t['5'], (1235, t['5'][1]), (1235, 600)], net="SIG")
    c.offsheet(1060, 672, "V_ACT", "right", C['vbat'], size=9.5); c.line(1060, 656, 1060, 672, stroke=C['vbat'], sw=1.8)
    c.status_box(940, 690, 330, 36, "Acoustic modem UART (BOM: M64) — host & pins TBD", None, status="tbd", tsize=10.5)
    c.legend(20, 748, [("net", "VBAT", "VBAT / V_ACT"), ("net", "V5", "+5 V"), ("net", "PWM", "PWM"), ("net", "SDA", "I²C"),
                       ("net", "TX", "UART TX"), ("net", "RX", "UART RX"), ("net", "USB", "USB"), ("net", "ETH", "Ethernet"), ("net", "TETH", "Tether"),
                       ("net", "DATA", "micro-ROS"), ("net", "TBD", "not specified")], cols=6, colw=150, title="LEGEND  (pentagon flags = net labels; same name = same net)")
    return c

@fig("4.3", "grounding_isolation", "Grounding and domain-isolation diagram: PDB star point, power ground (PGND) and digital ground (DGND) domains and the PWM signal-ground reference")
def f():
    c = Canvas(900, 600)
    c.rect(20, 40, 400, 420, fill="#fbf5f5", stroke=C['vbat'], sw=1, dash="5,3", rx=6); c.text(30, 60, "POWER DOMAIN — PGND (high di/dt returns)", 11.5, weight="bold", fill=C['vbat'])
    c.rect(480, 40, 400, 420, fill="#f5f8fc", stroke=C['navy'], sw=1, dash="5,3", rx=6); c.text(490, 60, "DIGITAL DOMAIN — DGND (logic, sensors)", 11.5, weight="bold", fill=C['navy'])
    sx, sy = 450, 520
    c.circle(sx, sy, 12, fill=C['ink']); c.text(sx, sy + 34, "STAR POINT: PDB GND bus at battery input", 12, "middle", "bold")
    c.text(sx, sy + 50, "custom PCB: PGND–DGND joined only here via 0 Ω / 2-pad net tie (master §3.4)", 10.5, "middle", fill=C['grey'])
    P = [("BT1 negative", 90), ("ESC1–ESC6 V−", 140), ("PM02 V3 OUT−", 190), ("U2 5 V buck GND", 240), ("Fathom-X GND (GND_FX)", 290), ("TVS / buck primary (PCB)", 340), ("VBE drivers Q1/Q2 source", 390)]
    for i, (t, y) in enumerate(P):
        c.status_box(40, y - 18, 220, 36, t, None, tsize=11.5)
        c.poly([(260, y), (300 + i * 6, y), (300 + i * 6, 470), (sx - 6, sy - 8)], net="GND")
    D = [("Pixhawk 6C (POWER1 pins 5, 6)", 90), ("Raspberry Pi 4 (USB / buck GND)", 140), ("Jetson Orin Nano", 190), ("Teensy 4.1 GND", 240), ("Bar30 / PMW3901 / Ping2 port GND", 290), ("RockBLOCK pin 10 GND", 340), ("BNO085 / INA228 (TBD)", 390)]
    for i, (t, y) in enumerate(D):
        c.status_box(640, y - 18, 220, 36, t, None, tsize=11.5, status="tbd" if "TBD" in t else "ok")
        c.poly([(640, y), (600 - i * 6, y), (600 - i * 6, 470), (sx + 6, sy - 8)], net="GND")
    c.poly([(430, 150), (520, 150)], net="PWM", arrow="end"); c.text(475, 140, "PWM + SGND", 10, "middle", fill=C['pwm'])
    c.text(475, 172, "(I/O PWM pin 10)", 9.5, "middle", fill=C['grey'])
    c.note(330, 196, ["ArduSub wiring: PWM direct,", "signal ground shared (no", "isolator) — master requires", "isolators → MH-EVR-11"], size=10, w=190, stroke=C['warnline'])
    c.note(30, 470 - 0 + 120, ["Rules: twist each ESC +/− pair; keep ESC leads short and away from I²C/UART; never route a signal over a split plane."], size=10.5, w=840)
    c.h = 640
    return c

@fig("4.4", "esc_signal_isolation", "Digital-isolator signal interface for Teensy-generated PWM (master §3.4): ISO77x-family isolator with isolated 5 V supply (pin numbers per datasheet — VERIFY)")
def f():
    c = Canvas(900, 430)
    c.rect(20, 40, 420, 320, fill="#f5f8fc", stroke=C['navy'], dash="5,3", rx=5); c.text(30, 60, "SIDE 1 — DGND (Teensy logic)", 11.5, weight="bold", fill=C['navy'])
    c.rect(460, 40, 420, 320, fill="#fbf5f5", stroke=C['vbat'], dash="5,3", rx=5); c.text(470, 60, "SIDE 2 — PGND (ESC / light reference)", 11.5, weight="bold", fill=C['vbat'])
    t = S.ic(c, 50, 120, 140, 150, ref="U20", name="Teensy 4.1", sub="3.3 V GPIO", right=[("", "3.3V"), ("TBD", "PWM out"), ("", "GND")], stub=30, pinsize=10.5)
    iso = S.ic(c, 370, 100, 180, 200, ref="U21", name="ISO77x", sub="digital isolator", namey="top",
               left=[("", "VCC1"), ("", "INA"), ("", "GND1")], right=[("", "VCC2"), ("", "OUTA"), ("", "GND2")], stub=30, pinsize=10.5)
    c.line(460, 140, 460, 290, stroke=C['grey'], sw=2, dash="3,3"); c.text(460, 318, "isolation barrier", 10, "middle", fill=C['grey'])
    c.poly([t['PWM out'], iso['INA']], net="PWM")
    c.poly([t['3.3V'], (260, t['3.3V'][1]), (260, iso['VCC1'][1]), iso['VCC1']], net="V33")
    c.poly([t['GND'], (300, t['GND'][1]), (300, iso['GND1'][1]), iso['GND1']], net="GND"); c.gnd(300, 270)
    b = S.ic(c, 640, 240, 150, 95, ref="U22", name="B0505S-1W", sub="isolated DC-DC (BOM)", namey="top", left=[("", "Vin"), ("", "GND")], right=[("", "+Vo"), ("", "0V")], stub=20, pinsize=10, pitch=26)
    c.offsheet(b["Vin"][0], b["Vin"][1], "+5V_LOGIC", "left", C["v5"], size=9); c.offsheet(b["GND"][0], b["GND"][1], "DGND", "left", C["gnd"], size=9)
    c.poly([b['+Vo'], (830, b['+Vo'][1]), (830, 90), (600, 90), (600, iso['VCC2'][1]), iso['VCC2']], net="V5")
    c.poly([b['0V'], (850, b['0V'][1]), (850, 330)], net="GND"); c.gnd(850, 330)
    c.poly([iso['GND2'], (590, iso['GND2'][1])], net="GND"); c.gnd(590, iso['GND2'][1])
    c.poly([iso['OUTA'], (700, iso['OUTA'][1])], net="PWM", arrow="end"); c.text(706, iso['OUTA'][1] + 4, "→ ESC / light S (5 V)", 11, weight="bold", fill=C['pwm'])
    c.note(20, 372, ["Selected propulsion: ESCs driven by Pixhawk I/O PWM directly with shared signal ground — no isolator.",
                     "Isolation applies to PWM generated by the Teensy (e.g. Lumen light PWM, BOM item 88). Decoupling values & pins: per datasheet — TBD."], size=10.5, w=860)
    c.h = 430
    return c

@fig("4.2", "pixhawk_port_map", "Pixhawk 6C connector and pin-out reference for AUSS (pin 1 marked ▲; signal pins 3.3 V, pin-1 VCC +5 V)", land=True)
def f():
    c = Canvas(1300, 680)
    c.frame("PIXHAWK 6C PORT MAP — AUSS ALLOCATION (Holybro pin-out; pin 1 on the right as viewed on the FC)", sheet="Sheet 1 of 1", fig="Figure 4.2")
    ports = [("I2C (JST-GH 4) — bus 2*", "CONDITIONAL", [("1", "VCC", "+5 V", "Bar30 Vin"), ("2", "I2C2_SCL*", "3.3 V", "Bar30 SCL"), ("3", "I2C2_SDA*", "3.3 V", "Bar30 SDA"), ("4", "GND", "0 V", "Bar30 GND")]),
             ("TELEM2 (JST-GH 6) — SERIAL2 / UART5", "EXPERIMENTAL", [("1", "VCC", "+5 V", "PMW3901 VCC"), ("2", "UART5_TX (out)", "3.3 V", "PMW RXD"), ("3", "UART5_RX (in)", "3.3 V", "PMW TXD"), ("4", "UART5_CTS", "—", "NC"), ("5", "UART5_RTS", "—", "NC"), ("6", "GND", "0 V", "PMW GND")]),
             ("TELEM3 (JST-GH 6) — SERIAL5 / USART2", "OPTIONAL", [("1", "VCC", "+5 V", "Ping2 Vin"), ("2", "USART2_TX (out)", "3.3 V", "Ping2 RX"), ("3", "USART2_RX (in)", "3.3 V", "Ping2 TX"), ("4", "NC / I2C4**", "—", "leave open"), ("5", "NC / I2C4**", "—", "leave open"), ("6", "GND", "0 V", "Ping2 GND")]),
             ("POWER1 (JST-GH 6) — battery monitor 1", "CONFIRMED", [("1", "VDD5V_BRICK", "+5 V", "PM02 5V"), ("2", "VDD5V_BRICK", "+5 V", "PM02 5V"), ("3", "CURRENT", "0–3.3 V", "PM02 CUR"), ("4", "VOLTAGE", "0–3.3 V", "PM02 VOLT"), ("5", "GND", "0 V", "PM02 GND"), ("6", "GND", "0 V", "PM02 GND")]),
             ("I/O PWM OUT (JST-GH 10) — SERVO1–8 via IOMCU", "CONFIRMED", [("1", "VDD_SERVO", "—", "NC (no BEC)"), ("2", "IO_CH1", "3.3 V", "ESC1 S → M1"), ("3", "IO_CH2", "3.3 V", "ESC2 S → M2"), ("4", "IO_CH3", "3.3 V", "ESC3 S → M3"), ("5", "IO_CH4", "3.3 V", "ESC4 S → M4"), ("6", "IO_CH5", "3.3 V", "ESC5 S → M5"), ("7", "IO_CH6", "3.3 V", "ESC6 S → M6"), ("8", "IO_CH7", "3.3 V", "spare"), ("9", "IO_CH8", "3.3 V", "spare"), ("10", "GND", "0 V", "ESC signal GND")]),
             ("GPS2 (JST-GH 6) — alternative Bar30 port", "CONDITIONAL", [("1", "VCC", "+5 V", "Bar30 Vin (old units)"), ("4", "I2C2_SCL", "3.3 V", "Bar30 SCL"), ("5", "I2C2_SDA", "3.3 V", "Bar30 SDA"), ("6", "GND", "0 V", "Bar30 GND")]),
             ("TELEM1 (JST-GH 6) — SERIAL1 / UART7", "OPTIONAL", [("1", "VCC", "+5 V", "—"), ("2", "UART7_TX", "3.3 V", "alt. Pi GPIO15 RXD"), ("3", "UART7_RX", "3.3 V", "alt. Pi GPIO14 TXD"), ("6", "GND", "0 V", "Pi GND")]),
             ("USB-C — SERIAL0 (OTG1)", "CONFIRMED", [("—", "USB 2.0", "5 V", "Pi 4 USB-A (MAVLink)")])]
    pos = [(30, 60), (30, 205), (30, 405), (450, 60), (450, 260), (870, 60), (870, 205), (870, 350)]
    for (title, st, rows), (x, y) in zip(ports, pos):
        w = 400
        c.rect(x, y, w, 26, fill=C['navy'], stroke=C['navy']); c.text(x + 8, y + 18, title, 11, weight="bold", fill="#ffffff")
        c.badge(x + w - 106, y + 44, st.replace(" ", "_"), st.replace(" ", "_")) if False else None
        for i, (p, nm, lv, use) in enumerate(rows):
            yy = y + 26 + i * 21
            c.rect(x, yy, w, 21, fill="#ffffff" if i % 2 else "#f3f6fa", stroke=C['lgrey'], sw=0.6)
            if p == "1": c.poly([(x + 4, yy + 4), (x + 14, yy + 4), (x + 9, yy + 14)], closed=True, fill=C['warnline'], stroke=C['warnline'])
            c.text(x + 30, yy + 15, p, 11, "middle", "bold"); c.text(x + 48, yy + 15, nm, 11); c.text(x + 200, yy + 15, lv, 10.5, fill=C['grey']); c.text(x + 262, yy + 15, use, 10.5)
        c.text(x + w - 4, y + 26 + len(rows) * 21 + 14, st, 10.5, "end", "bold", dict(CONFIRMED=C['okline'], CONDITIONAL="#8a6d00", EXPERIMENTAL=C['expline'], OPTIONAL=C['grey'])[st])
    c.note(30, 560, ["* I2C port: units with serial suffix ≤ 20221100 route pins 2/3 to I2C4 (internal bus, on-board baro 0x76/0x77) — use GPS2 pins 4/5 (I2C2) on those units.",
                     "** TELEM3 pins 4/5 carry I2C4 on units with serial 'XXXX 001 XXXXXX' — AUSS leaves them unconnected on all units.",
                     "ArduPilot identities: SERIAL_ORDER OTG1 UART7 UART5 USART1 UART8 USART2 USART3 OTG2; I2C_ORDER I2C4 I2C1 I2C2 (bus 0 internal).",
                     "PWM breakout: 3-pin S/+/− headers — confirm the breakout silkscreen supplied with the kit (VERIFY). Record FC serial number before wiring (App. K)."], size=10.5, w=840)
    return c

if __name__ == "__main__":
    render()
