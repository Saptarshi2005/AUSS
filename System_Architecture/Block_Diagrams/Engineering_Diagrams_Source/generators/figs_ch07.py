from figreg import *
from svgkit import vwire, hwire, sgnd
import math

def iface(c, title_l, title_r, rows, y0=80, xl=150, xr=640, pitch=34, statuses=None, devname=None, devstyle="ok"):
    """rows: (pinL, nameL, levelL, net, pinR, nameR, tagL, tagR) ; pinR None => NC"""
    n = len(rows)
    c.rect(xl - 120, y0 - 10, 120, n * pitch + 20, fill=C['fill'], stroke=C['navy'], sw=1.6)
    c.text(xl - 60, y0 - 18, title_l, 11.5, "middle", "bold", C['navy'])
    fills = dict(ok=(C['fill'], C['navy'], None), exp=(C['exp'], C['expline'], "7,4"), opt=(C['fill2'], C['grey'], "2.5,3"))[devstyle]
    c.rect(xr, y0 - 10, 150, n * pitch + 20, fill=fills[0], stroke=fills[1], sw=1.6, dash=fills[2])
    c.text(xr + 75, y0 - 18, title_r, 11.5, "middle", "bold", fills[1])
    for i, (pl, nl, lv, net, pr, nr, tl, tr) in enumerate(rows):
        y = y0 + 8 + i * pitch
        c.text(xl - 8, y + 4, nl, 10.5, "end"); c.text(xl - 112, y + 4, lv, 9.5, fill=C['grey'])
        c.rect(xl, y - 9, 22, 18, fill="#fffdf5", stroke=C['ink'], sw=1); c.text(xl + 11, y + 4, str(pl), 10.5, "middle", "bold")
        if pr is None:
            c.line(xl + 22, y, xl + 50, y, sw=1.2); c.nc(xl + 56, y); c.text(xl + 70, y + 4, tl or "no connection", 10, fill=C['grey'])
            continue
        c.rect(xr - 22, y - 9, 22, 18, fill="#fffdf5", stroke=C['ink'], sw=1); c.text(xr - 11, y + 4, str(pr), 10.5, "middle", "bold")
        c.text(xr + 8, y + 4, nr, 10.5)
        c.poly([(xl + 22, y), (xr - 22, y)], net=net, arrow="end" if net == "TX" else "start" if net == "RX" else None)
        if tl: c.tag(xl + 105, y - 8, tl, size=9)
        if tr: c.tag(xr - 105, y - 8, tr, size=9)
    return y0 + n * pitch + 20

@fig("7.1", "sensor_architecture", "AUSS sensor architecture: each sensor, its physical host, driver and consumers (selected configuration)")
def f():
    c = Canvas(900, 560)
    hdr = [("SENSOR", 30), ("PHYSICAL HOST / PORT", 230), ("DRIVER / FIRMWARE PATH", 450), ("CONSUMERS", 690)]
    for t, x in hdr: c.text(x, 40, t, 11.5, weight="bold", fill=C['navy'])
    rows = [("Bar30 MS5837-30BA", "ok", "Pixhawk I2C bus 2", "AP_Baro → EKF3 Pos Z", "ALT_HOLD; dashboard depth;\nROS /depth/pose via MAVROS (TBD)"),
            ("PMW3901 (Holybro UART)", "exp", "Pixhawk TELEM2 (SERIAL2)", "AP_OpticalFlow CXOF → EKF3 Vel XY", "POSHOLD (exp.); ROS src TBD"),
            ("Ping2 sonar", "opt", "Pixhawk TELEM3 (SERIAL5)", "AP_RangeFinder (type 23)", "flow scaling; SURFTRAK"),
            ("Pixhawk IMU + compass", "ok", "Pixhawk internal", "EKF3 attitude / heading", "ArduSub control; MAVLink"),
            ("BNO085 AHRS", "tbd", "Jetson — bus/pins TBD", "bno08x_driver → /imu/data", "robot_localization imu0"),
            ("PM02 V3 (V / I)", "ok", "Pixhawk POWER1", "BATT_MONITOR = 4", "failsafe; dashboard battery"),
            ("BMS / INA228 (SOC)", "tbd", "Teensy I²C — TBD", "read_bms_battery()", "20 % trigger; SBD payload"),
            ("Conductivity probe", "tbd", "Teensy GPIO/ADC — TBD", "2 s dry gate", "SBD keying"),
            ("GNSS (in radome)", "tbd", "Teensy/Jetson UART — TBD", "navsat_transform (master §5.3)", "EKF X/Y fix; alert lat/lon"),
            ("FLS / SSS sonar", "tbd", "Jetson Ethernet — models TBD", "CFAR → PointCloud2", "OctoMap; YOLOv8"),
            ("Camera (BOM: exploreHD)", "tbd", "Jetson USB UVC — verify", "GStreamer H.264", "YOLOv8; recording; dashboard")]
    for i, (s, st, host, drv, cons) in enumerate(rows):
        y = 56 + i * 44
        c.status_box(20, y, 190, 36, s, None, status=st, tsize=11)
        c.text(230, y + 22, host, 10.5, fill=C['warnline'] if 'TBD' in host else C['ink'])
        c.text(450, y + 22, drv, 10.5)
        for k, ln in enumerate(cons.split("\n")): c.text(690, y + 16 + k * 13, ln, 10, fill=C['warnline'] if 'TBD' in ln else C['ink'])
        c.line(212, y + 18, 226, y + 18, stroke=C['grey'], arrow="end")
    c.legend(20, 545, LEG_STATUS, cols=2, colw=320, title="STATUS", box=False)
    c.h = 610
    return c

@fig("7.2", "bar30_i2c", "MS5837-30BA (Bar30) to Pixhawk 6C I²C interface (straight-through, pin n ↔ pin n)")
def f():
    c = Canvas(900, 420)
    rows = [(1, "VCC", "+5 V", "V5", 1, "Vin (red)", "P:I2C-1", "B30-1"), (2, "I2C2_SCL", "3.3 V", "SCL", 2, "SCL (green!)", "P:I2C-2", "B30-2"),
            (3, "I2C2_SDA", "3.3 V", "SDA", 3, "SDA (white!)", "P:I2C-3", "B30-3"), (4, "GND", "0 V", "GND", 4, "GND (black)", "P:I2C-4", "B30-4")]
    y = iface(c, "PIXHAWK 6C — I2C (JST-GH 4)", "U3 Bar30 (MS5837-30BA)", rows, y0=80, xl=180, xr=620)
    c.text(450, y + 6, "Harness colour code: SCL yellow, SDA green — factory leads differ → wire by PIN NUMBER, never by colour.", 10.5, "middle", fill=C['warnline'])
    c.note(30, y + 24, ["Electrical (CONFIRMED): Vin 2.5–5.5 V ← pin 1 +5 V; I²C logic 2.5–3.6 V = Pixhawk 3.3 V → no level shifter; 0x76; 1.25 mA peak.",
                        "Firmware: I2C port = I2C2 = ArduPilot bus 2 → BARO_EXT_BUS = 2 (default 1 = GPS1). Diagnostic: BARO_EXT_BUS = −1 + BARO_PROBE_EXT = 512.",
                        "Fluid: BARO_SPEC_GRAV = 1.000 fresh / 1.024 sea. Pass: depth in QGC; BARO2_DEVID ≠ 0.",
                        "CONDITIONAL: units with SN suffix ≤ 20221100 → I2C port carries I2C4 (internal baro 0x76/0x77 conflict) → use GPS2 pins 4 (SCL) / 5 (SDA),",
                        "  pin 1 +5 V, pin 6 GND, via 6-to-4-pin adapter; keep BARO_EXT_BUS = 2.  Master rule: keep I²C runs short (≤ 15 cm) — VERIFY (MH-EVR-22)."], size=10.5, w=840)
    return c

@fig("7.3", "ms5837_option_b", "Option B (CONDITIONAL): bare MS5837-30BA on a custom PCB with 3.3 V LDO and decoupling (ArduSub handbook Sheet 2 inset)")
def f():
    c = Canvas(900, 400)
    j = S.connector(c, 80, 110, [("1", "+5 V"), ("2", "SCL"), ("3", "SDA"), ("4", "GND")], ref="J1", name="I2C (JST-GH 4)", side="R", pitch=50)
    l = S.ic(c, 200, 50, 140, 80, ref="U9", name="LDO 3.3 V", namey="top", top=[], left=[("", "IN")], right=[("", "OUT")], bottom=[("", "GND")], stub=16, pinsize=10)
    c.poly([j['1'], (170, j['1'][1]), (170, 90), l['IN']], net="V5")
    c.dot(170, 135); S.capacitor(c, 170, 135, "v", 40, "C1", "1 µF"); c.gnd(170, 175)
    c.gnd(270, 146)
    c.poly([l['OUT'], (700, 90)], net="V33"); c.text(380, 84, "+3.3 V", 11, weight="bold", fill=C['v33'])
    for x, ref, val, kind in ((400, "C2", "1 µF", "c"), (470, "C3", "100 nF", "c")):
        c.dot(x, 90); S.capacitor(c, x, 90, "v", 40, ref, val); c.gnd(x, 130)
    for x, ref in ((540, "R1"), (620, "R2")):
        c.dot(x, 90); S.resistor(c, x, 90, "v", 70, ref, "4.7k DNP")
    u = S.ic(c, 700, 60, 130, 170, ref="U10", name="MS5837-30BA", sub="0x76", left=[("", "VDD"), ("", "SCL"), ("", "SDA"), ("", "GND")], stub=0, pinsize=10.5, pitch=40)
    c.poly([j['2'], (560, j['2'][1]), (u['SCL'][0], u['SCL'][1])] if abs(j['2'][1] - u['SCL'][1]) < 1 else [j['2'], (510, j['2'][1]), (510, u['SCL'][1]), u['SCL']], net="SCL")
    c.poly([j['3'], (590, j['3'][1]), (590, u['SDA'][1]), u['SDA']], net="SDA")
    c.poly([(540, 160), (540, u['SCL'][1])], net="SCL"); c.dot(540, u['SCL'][1])
    c.poly([(620, 160), (620, u['SDA'][1])], net="SDA"); c.dot(620, u['SDA'][1])
    c.poly([j['4'], (120, j['4'][1]), (120, 300)], net="GND"); c.gnd(120, 300)
    c.poly([u['GND'], (680, u['GND'][1]), (680, 230)], net="GND"); c.gnd(680, 230)
    c.note(30, 330, ["Values from the ArduSub handbook: C1, C2 = 1 µF; C3 = 100 nF; R1, R2 = 4.7 kΩ, DNP unless the bus lacks pull-ups.",
                     "Verify against the TE MS5837 datasheet. The selected build uses the packaged Bar30 (Fig. 7.2); Option B only if a custom PCB is made."], size=10.5, w=840)
    return c

@fig("7.4", "depth_architecture", "MS5837-30BA depth-sensor architecture: hydrostatic principle, surface tare and the ArduSub / ROS 2 depth paths")
def f():
    c = Canvas(900, 430)
    c.rect(30, 60, 300, 330, fill=C['water'], stroke="none"); c.line(30, 60, 330, 60, stroke=C['tx'], sw=2)
    c.text(40, 54, "surface: P_atm captured at boot / pressure calibration", 10.5, fill=C['tx'])
    c.rect(150, 240, 60, 30, fill=C['fill'], stroke=C['navy']); c.text(180, 260, "Bar30", 10.5, "middle", "bold")
    c.line(110, 60, 110, 240, stroke=C['navy'], arrow="both"); c.text(104, 160, "h", 13, "end", "bold", C['navy'])
    c.text(180, 300, "P = P_atm + ρ g h", 13, "middle", "bold"); c.text(180, 322, "h = (P − P_atm) / (ρ g)", 13, "middle", "bold")
    c.text(180, 346, "ρ = 1000 kg/m³ × BARO_SPEC_GRAV", 11, "middle")
    c.status_box(380, 70, 230, 70, "MS5837 24-bit conversion", "I²C 0x76 → Pixhawk bus 2", tsize=12, bsize=10.5)
    c.status_box(380, 170, 230, 70, "ArduSub AP_Baro", "water-type, primary baro\nEKF3 Pos Z (noise 0.1)", tsize=12, bsize=10.5)
    c.status_box(380, 270, 230, 70, "Depth Hold (ALT_HOLD)", "refuses without depth sensor", tsize=12, bsize=10.5)
    c.arrow([(495, 140), (495, 170)], net="DATA"); c.arrow([(495, 240), (495, 270)], net="DATA")
    c.status_box(650, 170, 220, 70, "ROS 2 /depth/pose", "PoseWithCovarianceStamped\nsource: via MAVROS (TBD)", status="tbd", tsize=12, bsize=10.5)
    c.status_box(650, 270, 220, 70, "Teensy FSM depth", "read_bar30_depth()\nsource TBD (MH-EVR-06)", status="tbd", tsize=12, bsize=10.5)
    c.arrow([(610, 205), (650, 205)], net="TBD"); c.arrow([(610, 220), (630, 220), (630, 305), (650, 305)], net="TBD")
    c.arrow([(210, 255), (380, 105)], net="SDA")
    c.note(380, 360, ["Fresh water: 1 m → 9 806.65 Pa ≈ 98.07 mbar; 0.2 mbar resolution ≈ 2 mm.",
                      "Sea water (1.024): 1 m → 100.4 mbar; fresh-water ρ in sea over-reads 2.4 %."], size=10.5, w=490)
    return c

@fig("7.7", "pmw3901_uart", "Holybro PMW3901 (UART) to Pixhawk 6C TELEM2 interface (UART crossover) — EXPERIMENTAL")
def f():
    c = Canvas(900, 470)
    rows = [(1, "VCC", "+5 V", "V5", "1?", "VCC", "P:T2-1", "PMW VCC"), (2, "UART5_TX (out)", "3.3 V", "TX", "?", "RXD (in)", "P:T2-2", "PMW RXD"),
            (3, "UART5_RX (in)", "3.3 V", "RX", "?", "TXD (out)", "P:T2-3", "PMW TXD"), (4, "UART5_CTS", "—", None, None, None, "not used", None),
            (5, "UART5_RTS", "—", None, None, None, "not used", None), (6, "GND", "0 V", "GND", "6?", "GND", "P:T2-6", "PMW GND")]
    rows = [(a, b, c_, d, e, f_, g, h) if d else (a, b, c_, "SIG", None, None, g, None) for a, b, c_, d, e, f_, g, h in rows]
    # TX goes FC->sensor, RX sensor->FC: draw RX arrow reversed
    y = iface(c, "PIXHAWK 6C — TELEM2 (SERIAL2)", "U4 PMW3901 (Holybro)", rows, y0=80, xl=180, xr=620, devstyle="exp")
    c.text(450, y + 6, "UART crossover made on the module PCB (factory GH cable). Module pad order NOT published → '?' = VERIFY with a meter.", 10.5, "middle", fill=C['warnline'])
    c.note(30, y + 24, ["Electrical (Holybro data): 3.3–5.2 V, 10 mA; UART 19 200 Bd; 9-byte CX-OF frame 0xFE 0x04 X Y … checksum quality 0xAA @ 95 Hz.",
                        "Pre-power check: (1) find conductors landing on TELEM2 pins 1 and 6; (2) Pixhawk on USB only: +5 V between pin 1 and pin 6 at module end;",
                        "  (3) wrong polarity / no voltage → STOP; (4) after config confirm OPTICAL_FLOW messages in MAVLink Inspector.",
                        "Firmware: SERIAL2_PROTOCOL = 18, SERIAL2_BAUD = 19, FLOW_TYPE = 4 (CXOF) → reboot. Data flows sensor → FC (FC TX may be unused).",
                        "Not supported: FLOW_TYPE = 2 (SPI) on stock 6C firmware; Matek 3901-L0X ranger (VL53L0X, IR) ineffective underwater."], size=10.5, w=840)
    return c

@fig("7.5", "optical_flow_architecture", "PMW3901 optical-flow measurement architecture: image motion, rotation compensation and range scaling to horizontal velocity (not a DVL)")
def f():
    c = Canvas(900, 400)
    steps = [("Lit, textured seabed", "≥ 60 lux; clear water", "exp"), ("PMW3901", "image motion → ω", "exp"),
             ("Rotation comp.", "ω − ω_body (gyro)", "ok"), ("Range scaling", "× h_range (Ping2)", "ok"), ("Velocity v_x, v_y", "relative; drifts", "exp")]
    for i, (t, b_, st) in enumerate(steps):
        x = 20 + i * 176
        c.status_box(x, 80, 160, 80, t, b_, status=st, tsize=11.5, bsize=10)
        if i < 4: c.arrow([(x + 160, 120), (x + 176, 120)], net="DATA")
    c.text(450, 50, "v ≈ (ω − ω_body) × h_range   (Eq. 7.4)", 14, "middle", "bold", C['navy'])
    c.status_box(200, 220, 220, 60, "ArduSub EKF3", "EK3_SRC1_VELXY = 5 → POSHOLD", status="exp", tsize=12, bsize=10.5)
    c.status_box(480, 220, 220, 60, "ROS 2 twist0 (/optical_flow/twist)", "source path TBD (MH-EVR-05)", status="tbd", tsize=11, bsize=10)
    c.arrow([(810, 160), (810, 190), (310, 190), (310, 220)], net="DATA"); c.arrow([(590, 190), (590, 220)], net="TBD")
    c.note(20, 300, ["PMW3901 is NOT a Doppler Velocity Log: it measures apparent image motion, not acoustic seabed velocity, and provides no absolute XYZ velocity.",
                     "Limitations: underwater operation experimental; needs seabed illumination & texture; needs distance to seabed; flat port narrows FOV (Fig. 7.6);",
                     "air-designed optics (focus shift); turbidity/backscatter cause false motion. Position hold must pass the bench & tank procedure (§7.3.7, §14.3 T8)."], size=10.5, w=860, stroke=C['warnline'])
    return c

@fig("7.6", "flat_port_fov", "Narrowing of the PMW3901 field of view behind a flat port in water (Snell's law, n ≈ 1.333)")
def f():
    c = Canvas(900, 400)
    c.rect(40, 40, 360, 90, fill="#ffffff", stroke=C['ink'], sw=1); c.text(50, 58, "air (inside enclosure)", 10.5, fill=C['grey'])
    c.rect(40, 130, 360, 10, fill="#cfe8ff", stroke=C['ink']); c.text(390, 156, "flat acrylic port", 10.5, "end")
    c.rect(40, 140, 360, 220, fill=C['water'], stroke="none"); c.text(50, 352, "water, n ≈ 1.333", 10.5, fill=C['tx'])
    cx = 220; c.rect(cx - 20, 70, 40, 24, fill=C['exp'], stroke=C['expline']); c.text(cx, 86, "PMW3901", 9.5, "middle")
    for sgn in (-1, 1):
        xa = cx + sgn * math.tan(math.radians(21)) * 46
        c.line(cx, 94, xa, 140, stroke=C['grey'], dash="4,3")
        xw = xa + sgn * math.tan(math.radians(15.6)) * 210
        c.line(xa, 140, xw, 350, stroke=C['tx'], sw=1.6)
        xa2 = xa + sgn * math.tan(math.radians(21)) * 210
        c.line(xa, 140, xa2, 350, stroke=C['grey'], sw=1, dash="2,3")
    c.text(cx + 30, 120, "θa = 21°", 10.5); c.text(cx + 40, 250, "θw ≈ 15.6°", 10.5, fill=C['tx'])
    c.note(440, 50, ["n_air sin θ_air = n_water sin θ_water   (Eq. 7.5)",
                     "FOV in air 42° → half-angle 21°",
                     "θ_w = asin(sin 21° / 1.333) = 15.6° → FOV ≈ 31°",
                     "",
                     "Seabed footprint at height H:",
                     "  air 2H tan 21° = 0.768 H; water 2H tan 15.6° = 0.558 H",
                     "",
                     "Each pixel subtends ≈ 1/n of its in-air angle →",
                     "sensor over-reports angular rate by ≈ n (1.33).",
                     "Paraxial start: FLOW_FXSCALER = FLOW_FYSCALER ≈ −250",
                     "(0.1 % steps → ×0.75) — calibrate in the tank.",
                     "Port thickness: no angle change, but focus shift."], size=10.5, w=420)
    return c

@fig("7.8", "ping2_uart", "Blue Robotics Ping2 sonar to Pixhawk 6C TELEM3 via BR-100112 adapter (OPTIONAL, recommended for optical-flow scaling)")
def f():
    c = Canvas(900, 440)
    rows = [(1, "VCC", "+5 V", "V5", "AD-1", "Vin (red)", "P:T3-1", None), (2, "USART2_TX (out)", "3.3 V", "TX", "AD-2", "RX in (green)", "P:T3-2", None),
            (3, "USART2_RX (in)", "3.3 V", "RX", "AD-3", "TX out (white)", "P:T3-3", None), (4, "NC / I2C4*", "—", "SIG", None, None, "leave open", None),
            (5, "NC / I2C4*", "—", "SIG", None, None, "leave open", None), (6, "GND", "0 V", "GND", "AD-6", "GND (black)", "P:T3-6", None)]
    y = iface(c, "PIXHAWK 6C — TELEM3 (SERIAL5)", "U5 Ping2 (via BR-100112)", rows, y0=80, xl=180, xr=620, devstyle="opt")
    c.text(450, y + 6, "BR-100112 adapter pin order not published — check continuity end-to-end (VERIFY).", 10.5, "middle", fill=C['warnline'])
    c.note(30, y + 24, ["Ping2: 4.5–5.5 V, 100 mA typ / 0.9 A peak (CONDITIONAL on port pin 1 — feed from 5 V buck rail if resets occur); 115 200 Bd; 3.3 V logic (5 V tol.).",
                        "Firmware: SERIAL5_PROTOCOL = 9, SERIAL5_BAUD = 115, RNGFND1_TYPE = 23, RNGFND1_ORIENT = 25 (down), RNGFND1_MIN = 0.3, RNGFND1_MAX = test depth.",
                        "Ping2 firmware ≥ 3.28. Range 0.3–100 m, 25° beam. Enables SURFTRAK below SURFTRAK_DEPTH (default −50 cm).",
                        "* TELEM3 pins 4/5 = I2C4 on some 6C units — never connect non-I²C devices."], size=10.5, w=840)
    return c

@fig("7.9", "ping2_range_reference", "Ping2 range-reference arrangement: depth below surface (Bar30) versus altitude above seabed (Ping2) used to scale optical flow")
def f():
    c = Canvas(900, 400)
    c.rect(40, 50, 820, 300, fill=C['water'], stroke="none"); c.line(40, 50, 860, 50, stroke=C['tx'], sw=2); c.text(50, 44, "surface", 10.5, fill=C['tx'])
    c.path("M40,350 Q200,330 400,345 T860,335 L860,380 L40,380 Z", fill="#d7ccc8", stroke="#795548"); c.text(700, 372, "seabed (textured, lit)", 10.5)
    c.rect(330, 150, 200, 50, fill=C['fill'], stroke=C['navy'], rx=20); c.text(430, 180, "AUSS", 12, "middle", "bold", C['navy'])
    c.rect(360, 200, 20, 12, fill=C['fill2'], stroke=C['grey']); c.text(370, 230, "Ping2", 10, "middle")
    c.rect(470, 200, 20, 12, fill=C['exp'], stroke=C['expline']); c.text(480, 230, "PMW3901", 10, "middle")
    c.poly([(370, 212), (370 - math.tan(math.radians(12.5)) * 128, 340), (370 + math.tan(math.radians(12.5)) * 128, 340)], closed=True, fill="#bbdefb", stroke=C['tx'], sw=1, dash="4,3")
    c.text(300, 300, "25° beam", 10.5, "end", fill=C['tx'])
    c.line(620, 50, 620, 150, stroke=C['navy'], sw=1.4, arrow="both"); c.text(630, 104, "depth h (Bar30, from surface)", 11, fill=C['navy'])
    c.line(620, 200, 620, 340, stroke=C['okline'], sw=1.4, arrow="both"); c.text(630, 274, "h_range (Ping2, to seabed)", 11, fill=C['okline'])
    c.note(40, 395, ["Depth below the surface is NOT height above the seabed.",
                                               "Optical flow needs h_range → downward acoustic altimeter (Ping2). IR ToF rangers (VL53L0X/L1X, ~940 nm) are absorbed in water.",
                                               "Pool fallback (BNO handbook): pool depth − MS5837 depth (flat floor only; include sensor offsets) — NAV-EVR-07."], size=10.5, w=820)
    c.h = 470
    return c

@fig("7.11", "bno085_interface", "BNO085 integration interface to the Jetson Orin Nano (electrical bus, pins, address and supply NOT specified in source — no pin-level schematic drawn)")
def f():
    c = Canvas(900, 360)
    c.status_box(60, 90, 220, 150, "BNO085 AHRS", "on-chip sensor fusion\nquaternion · gyro · accel\nI²C or SPI (source)\nmounting frame: imu_link", status="tbd", tsize=13, bsize=11)
    c.status_box(620, 90, 220, 150, "Jetson Orin Nano", "40-pin header / carrier\nI²C or SPI controller\nbno08x_driver (ROS 2)\n→ /imu/data", tsize=13, bsize=11)
    labels = ["SUPPLY  — TBD", "GND  — TBD", "BUS (I²C SDA/SCL or SPI) — TBD", "INT / RST  — TBD", "ADDRESS / PULL-UPS — TBD"]
    for i, t in enumerate(labels):
        y = 110 + i * 26
        c.line(280, y, 620, y, stroke=C['grey'], sw=1.3, dash="5,4"); c.tag(450, y - 6, "TBD — ELECTRICAL CONNECTION NOT SPECIFIED IN SOURCE" if i == 2 else t, size=9.5, color=C['warnline'])
    c.note(60, 270, ["Source (BNO085 handbook §1.6 / App. C): only 'I2C/SPI' is stated. Bus, pin mapping to the Jetson header, supply voltage, I²C address,",
                     "interrupt/reset pins and pull-ups must be specified from the selected breakout and carrier documentation before wiring (MH-EVR-27).",
                     "Driver note (NAV-EVR-03): bno08x_driver 0.1.0 lists Humble; I²C implemented, SPI/UART not confirmed → prefer I²C unless verified."], size=10.5, w=780, stroke=C['warnline'])
    c.h = 410
    return c

@fig("7.10", "bno085_architecture", "BNO085 sensor architecture: orientation, angular-velocity and acceleration fields, covariance check and EKF fusion selection")
def f():
    c = Canvas(900, 380)
    c.status_box(30, 130, 170, 100, "BNO085", "internal fusion\n(dynamic calibration)", status="tbd", tsize=13, bsize=11)
    c.status_box(240, 140, 170, 80, "bno08x_driver", "sensor_msgs/Imu\n/imu/data", tsize=12, bsize=10.5)
    c.arrow([(200, 180), (240, 180)], net="DATA")
    fields = [("orientation (quaternion)", "cov diag [0,4,8] = 0.01", "FUSED: roll, pitch, yaw", C['okline']),
              ("angular_velocity", "small non-zero", "FUSED: rates", C['okline']),
              ("linear_acceleration", "0.05", "NOT fused (drift)", C['warnline'])]
    for i, (fl, cv, fu, col) in enumerate(fields):
        y = 70 + i * 90
        c.box(450, y, 200, 60, fl, "cov: " + cv, tsize=11.5, bsize=10)
        c.arrow([(410, 180), (430, 180), (430, y + 30), (450, y + 30)], net="DATA")
        c.text(670, y + 34, fu, 11.5, weight="bold", fill=col)
    c.box(700, 330, 170, 50, "robot_localization", "imu0 (§8.5)", tsize=11.5, bsize=10)
    c.h = 400
    c.note(30, 270, ["Covariance must be non-zero; orientation_covariance[0] = −1", "means 'not provided' → orientation dropped (NAV-EVR-04)."], size=10.5, w=400)
    return c

if __name__ == "__main__":
    render()
