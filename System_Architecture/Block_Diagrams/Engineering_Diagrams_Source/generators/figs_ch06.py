from figreg import *
from svgkit import vwire, hwire, sgnd

@fig("6.1", "controller_comm_flow", "Controller communication flow between Pixhawk 6C, Raspberry Pi 4, Jetson Orin Nano and Teensy 4.1 (documented links solid; unspecified links dashed)")
def f():
    c = Canvas(900, 560)
    B = dict(pix=(40, 70, 230, 140), pi=(360, 70, 180, 100), top=(650, 70, 210, 100), jet=(40, 320, 250, 130), tee=(570, 320, 250, 130))
    c.status_box(*B['pix'], "Pixhawk 6C — ArduSub", "attitude/depth control, EKF3,\nAP_Motors6DOF mixing,\nfailsafes (GCS, pilot, leak)", tsize=13, bsize=11)
    c.status_box(*B['pi'], "Raspberry Pi 4", "BlueOS · MAVLink router\nFC firmware updates", tsize=12.5, bsize=11)
    c.status_box(*B['top'], "Topside PC — QGC 5.x", "joystick → MANUAL_CONTROL\ntelemetry display", tsize=12.5, bsize=11)
    c.status_box(*B['jet'], "Jetson Orin Nano — ROS 2", "robot_localization EKF, Nav2,\nbridge → MAVROS, YOLOv8,\nOctoMap, micro-ROS agent", tsize=13, bsize=11)
    c.status_box(*B['tee'], "Teensy 4.1 — firmware", "surfacing FSM, VBE outputs,\nRockBLOCK SBD job,\nmicro-ROS client", tsize=13, bsize=11)
    c.arrow([(270, 120), (360, 120)], net="USB", arrow="both"); c.text(315, 104, "USB", 10.5, "middle"); c.text(315, 140, "MAVLink 2", 10, "middle", fill=C['grey'])
    c.arrow([(540, 120), (650, 120)], net="TETH", arrow="both"); c.text(595, 104, "Ethernet + tether", 10.5, "middle"); c.text(595, 140, "UDP 14550", 10, "middle", fill=C['grey'])
    c.arrow([(150, 320), (150, 210)], net="TBD", arrow="both"); c.text(160, 250, "MAVROS ↔ ArduSub:", 10.5); c.text(160, 264, "port, baud, fcu_url TBD", 10.5, fill=C['warnline'])
    c.text(160, 280, "(type_mask 1479 rec., §8.10)", 9.5, fill=C['grey'])
    c.arrow([(290, 390), (570, 390)], net="DATA", arrow="both"); c.text(430, 380, "micro-ROS (XRCE-DDS)", 10.5, "middle", "bold", C['navy'])
    c.text(430, 408, "USB serial (bench) → UDP/Ethernet (wet)", 10, "middle", fill=C['grey']); c.text(430, 422, "threat flag → Teensy · FSM state → Jetson", 10, "middle", fill=C['grey'])
    c.arrow([(700, 320), (700, 250), (250, 250), (250, 210)], net="TBD", arrow="end"); c.text(470, 244, "Teensy → Pixhawk: thruster neutral / disarm during surface lock — TBD", 10.5, "middle", fill=C['warnline'])
    c.note(40, 470, ["• Documented (solid): Pixhawk–Pi USB, Pi–Fathom-X–topside Ethernet, Jetson–Teensy micro-ROS (master §4.2.2).",
                     "• Not specified (dashed): Jetson–Pixhawk MAVLink path for MAVROS (MH-EVR-03) and any Teensy–Pixhawk command path (MH-EVR-02).",
                     "• No undocumented interconnection is assumed; resolve both before wet autonomous tests."], size=10.5, w=780)
    return c

@fig("6.2", "vectored_frame", "Vectored frame (FRAME_CONFIG = 1): thruster positions, motor numbering and AP_Motors6DOF motor factors")
def f():
    c = Canvas(900, 470)
    c.rect(60, 70, 300, 360, fill="#f7f9fc", stroke=C['navy'], sw=1.6, rx=28)
    c.rect(150, 130, 120, 240, fill=C['fill'], stroke=C['navy'], sw=1.2, rx=40); c.text(210, 255, "electronics", 11, "middle", fill=C['grey']); c.text(210, 270, "enclosure", 11, "middle", fill=C['grey'])
    c.line(210, 60, 210, 24, stroke=C['ink'], sw=2, arrow="end"); c.text(220, 30, "FORWARD (+X)", 11, weight="bold")
    pos = {1: (320, 110, 45), 2: (100, 110, -45), 3: (320, 390, -45), 4: (100, 390, 45), 5: (100, 250, 0), 6: (320, 250, 0)}
    for n, (x, y, a) in pos.items():
        if n <= 4:
            c.add(f'<g transform="rotate({a} {x} {y})">'); c.rect(x - 9, y - 22, 18, 44, fill="#37474f", stroke=C['ink'], rx=4); c.add('</g>')
        else:
            c.circle(x, y, 20, fill="#37474f", stroke=C['ink'])
        c.circle(x, y, 13, fill="#ffffff", stroke=C['ink']); c.text(x, y + 5, str(n), 13, "middle", "bold")
    c.text(100, 285, "vertical", 10, "middle", fill=C['grey']); c.text(320, 285, "vertical", 10, "middle", fill=C['grey'])
    c.text(210, 455, "TOP VIEW (schematic)", 11, "middle", "bold", C['navy'])
    hdr = ["Motor", "Roll", "Yaw", "Throttle", "Forward", "Lateral", "Output"]
    rows = [["1", "0", "+1", "0", "−1", "+1", "SERVO1"], ["2", "0", "−1", "0", "−1", "−1", "SERVO2"], ["3", "0", "−1", "0", "+1", "+1", "SERVO3"],
            ["4", "0", "+1", "0", "+1", "−1", "SERVO4"], ["5", "+1", "0", "−1", "0", "0", "SERVO5"], ["6", "−1", "0", "−1", "0", "0", "SERVO6"]]
    x0, y0, cw = 400, 80, [50, 50, 50, 70, 70, 64, 76]
    xs = [x0]
    for w in cw: xs.append(xs[-1] + w)
    c.rect(x0, y0, sum(cw), 26, fill=C['navy'], stroke=C['navy'])
    for i, h in enumerate(hdr): c.text(xs[i] + cw[i] / 2, y0 + 18, h, 11, "middle", "bold", "#ffffff")
    for r, row in enumerate(rows):
        yy = y0 + 26 + r * 24
        c.rect(x0, yy, sum(cw), 24, fill="#f3f6fa" if r % 2 else "#ffffff", stroke=C['lgrey'], sw=0.6)
        for i, v in enumerate(row): c.text(xs[i] + cw[i] / 2, yy + 17, v, 11.5, "middle")
    c.note(400, 260, ["Source: ArduPilot AP_Motors6DOF.cpp, SUB_FRAME_VECTORED",
                      "(pitch factor = 0 for all six motors).",
                      "1 front-right · 2 front-left · 3 rear-right · 4 rear-left (H, 45°)",
                      "5 left vertical · 6 right vertical (roll-factor sign).",
                      "Motor n → SERVOn → IO_CHn → ESCn.",
                      "Correct a reversed thruster with MOT_n_DIRECTION = −1",
                      "(QGC Motors tab 'Reverse'), never by re-mapping outputs.",
                      "Propeller handedness per position: VERIFY (MH-EVR-35)."], size=10.5, w=440)
    return c

@fig("6.3", "pwm_to_esc", "Pixhawk 6C I/O PWM OUT to PWM breakout, six Basic ESCs and six T200 thrusters (pin-level)", land=True)
def f():
    c = Canvas(1300, 760)
    c.frame("PIXHAWK 6C I/O PWM OUT → PWM BREAKOUT → ESC1–ESC6 → T200 M1–M6", sheet="Sheet 1 of 1", fig="Figure 6.3")
    io = S.connector(c, 160, 120, [("1", "VDD_SERVO"), ("2", "IO_CH1"), ("3", "IO_CH2"), ("4", "IO_CH3"), ("5", "IO_CH4"), ("6", "IO_CH5"), ("7", "IO_CH6"), ("8", "IO_CH7"), ("9", "IO_CH8"), ("10", "GND")],
                     ref="U1A I/O PWM OUT", name="JST-GH 10 (Pixhawk 6C)", pitch=40)
    c.rect(330, 100, 150, 440, fill="#fffdf5", stroke=C['ink'], sw=1.4, rx=3)
    c.text(405, 92, "PWM breakout (supplied)", 11.5, "middle", "bold", C['navy']); c.text(405, 560, "3-pin S / + / − headers", 10.5, "middle", fill=C['grey'])
    c.text(405, 574, "silkscreen order: VERIFY", 10.5, "middle", fill=C['warnline'])
    ys = {}
    for k in range(1, 11):
        y = io[str(k)][1]; ys[k] = y
    # cable 10-way
    for k in range(1, 11):
        net = "PWM" if 2 <= k <= 9 else ("GND" if k == 10 else "SIG")
        c.poly([io[str(k)], (330, ys[k])], net=net if k != 1 else "TBD")
    c.text(260, 136, "10-way JST-GH cable", 10, "middle", fill=C['grey'])
    # breakout internal: channel headers
    for i in range(8):
        y = ys[i + 2]
        c.text(345, y + 4, f"CH{i+1}", 10.5, weight="bold")
        for j, lab in enumerate(("S", "+", "−")):
            c.rect(390 + j * 26, y - 8, 20, 16, fill="#ffffff", stroke=C['ink'], sw=1); c.text(400 + j * 26, y + 4, lab, 10, "middle")
    c.poly([(480, ys[10]), (500, ys[10]), (500, ys[10] + 22)], net="GND"); c.text(500, ys[10] + 38, "common '−' rail = pin 10", 9.5, "middle")
    c.nc(170 + 30, ys[1]); c.text(330 + 4, ys[1] - 10, "+ rail NOT powered (VDD_SERVO NC)", 9.5, fill=C['warnline'])
    # ESC + motors (rows aligned to breakout channels)
    for i in range(6):
        y = ys[i + 2]
        ex = 620
        c.rect(ex, y - 14, 170, 34, fill=C['fill'], stroke=C['navy'], sw=1.4, rx=3)
        c.text(ex + 85, y + 7, f"ESC{i+1} · Basic ESC 30 A", 11.5, "middle", "bold", C['navy'])
        c.poly([(410, y), (ex, y)], net="PWM"); c.text(ex - 4, y - 3, "S", 9.5, "end")
        c.poly([(452, y + 8), (452, y + 12), (ex, y + 12)], net="GND"); c.text(ex - 4, y + 22, "−", 10, "end")
        for k, dy in enumerate((-8, 3, 14)):
            c.poly([(ex + 170, y + dy), (900, y + dy * 0.5), (938, y + 3)], net="PHASE") if False else c.poly([(ex + 170, y + dy), (942, y + 3 + dy * 0.4)], net="PHASE")
        c.circle(958, y + 3, 16, fill="#ffffff", stroke=C['ink'], sw=1.5); c.text(958, y + 8, "M", 12, "middle", "bold")
        c.text(982, y + 8, f"M{i+1} T200 " + ("horizontal" if i < 4 else "vertical"), 11, weight="bold")
    c.offsheet(705, ys[2] - 30, "ESC V+/V− from PDB (Fig. 5.1)", "right", C['vbat'], size=9)
    c.text(982, 470, "Motor n ← SERVOn ← IO_CHn", 11.5, weight="bold", fill=C['navy'])
    c.text(982, 488, "(FRAME_CONFIG = 1)", 10.5, fill=C['grey'])
    c.note(560, 560, ["• Factory ESC signal lead is white; drawn orange. Plug orientation: signal on S, black on −.",
                      "• MOT_PWM_MIN = 1100 µs, MOT_PWM_MAX = 1900 µs; neutral 1500 µs fixed; deadband ±25 µs.",
                      "• Phase leads in any order; direction via MOT_n_DIRECTION. CH7/CH8 spare (lights / tilt).",
                      "• ESC power 7–26 V (2–6S), 30 A; '+' pin of every servo plug unused."], size=10.5, w=660)
    c.legend(20, 640, [("net", "PWM", "PWM 3.3 V pulses"), ("net", "GND", "signal ground"), ("net", "PHASE", "motor phases"), ("net", "TBD", "not powered")], cols=4, colw=200, title="LEGEND")
    return c

@fig("6.4", "pwm_pulse_definition", "ESC pulse-width definition: 1100 µs full reverse, 1500 µs stop (±25 µs deadband), 1900 µs full forward; 3.3 V pulse level")
def f():
    c = Canvas(900, 330)
    x0, y0, sc = 80, 230, 0.4
    def t2x(t): return x0 + t * sc
    c.line(x0, y0, x0 + 760, y0, stroke=C['grey'], sw=1, arrow="end"); c.text(x0 + 760, y0 + 20, "time (µs)", 10.5, "end")
    for t in (0, 500, 1000, 1500, 2000):
        c.line(t2x(t), y0, t2x(t), y0 + 6, stroke=C['grey']); c.text(t2x(t), y0 + 20, str(t), 10, "middle")
    for i, (w, col, lab) in enumerate(((1100, C['tx'], "1100 µs — full reverse"), (1500, C['ink'], "1500 µs — stop"), (1900, C['okline'], "1900 µs — full forward"))):
        yb = y0 - 30 - i * 55; yt = yb - 36
        c.poly([(x0, yb), (x0, yt), (t2x(w), yt), (t2x(w), yb), (x0 + 760, yb)], stroke=col, sw=2)
        c.text(t2x(w) + 10, yt + 14, lab, 11.5, weight="bold", fill=col) if w < 1900 else c.text(t2x(w) - 10, yt - 6, lab, 11.5, "end", "bold", col)
    c.rect(t2x(1475), 40, t2x(1525) - t2x(1475), 180, fill="#fff4e5", stroke="none", opacity=0.8)
    c.text(t2x(1500), 34, "deadband 1475–1525 µs", 10, "middle", fill=C['expline'])
    c.text(x0 - 8, y0 - 100, "3.3 V", 10.5, "end"); c.text(x0 - 8, y0 - 30, "0 V", 10.5, "end")
    c.text(450, 300, "Pixhawk: 3.3 V pulse level — Basic ESC accepts 3.3–5 V.  Master: 50–400 Hz frame; ArduSub default rate per firmware.", 10.5, "middle")
    return c

@fig("6.5", "sensors_companion_tether_sheet2", "AUSS electrical schematic, Sheet 2 of 2: Pixhawk 6C sensor ports, companion computer and Fathom-X tether communication", land=True)
def f():
    c = Canvas(1300, 860)
    c.frame("SHEET 2 — SENSORS, COMPANION COMPUTER AND TETHER COMMUNICATION", sheet="Sheet 2 of 2", fig="Figure 6.5")
    c.rect(330, 60, 200, 560, fill=C['fill'], stroke=C['navy'], sw=1.6)
    c.text(430, 54, "U1B — PIXHAWK 6C (unit B: sensors + comms)", 11.5, "middle", "bold", C['navy'])
    def port(y0, title, pins, x=530):
        c.text(x - 8, y0 - 6, title, 10.5, "end", "bold", C['navy'])
        out = {}
        for i, (n, nm) in enumerate(pins):
            y = y0 + 12 + i * 22
            c.text(x - 6, y + 4, nm, 10, "end", fill=C['grey'] if nm in ("CTS", "RTS", "pin 4*", "pin 5*") else C['ink'])
            c.line(x, y, x + 20, y, sw=1.3); c.text(x + 4, y - 3, n, 9, fill=C['grey'])
            out[n] = (x + 20, y)
        return out
    i2c = port(90, "I2C (JST-GH 4)", [("1", "VCC +5V"), ("2", "SCL (I2C2)"), ("3", "SDA (I2C2)"), ("4", "GND")])
    t2 = port(210, "TELEM2 (JST-GH 6)", [("1", "VCC +5V"), ("2", "UART5_TX"), ("3", "UART5_RX"), ("4", "CTS"), ("5", "RTS"), ("6", "GND")])
    t3 = port(375, "TELEM3 (JST-GH 6)", [("1", "VCC +5V"), ("2", "USART2_TX"), ("3", "USART2_RX"), ("4", "pin 4*"), ("5", "pin 5*"), ("6", "GND")])
    c.text(430, 560, "USB-C (SERIAL0)", 10.5, "middle", "bold", C['navy']); c.line(430, 620, 430, 640, sw=1.4)
    # Bar30
    b = S.connector(c, 640, 90, [("1", None), ("2", None), ("3", None), ("4", None)], ref="U3 Bar30 (MS5837-30BA)", name=None, side="L", pitch=22)
    for k, net, lab in (("1", "V5", "Vin"), ("2", "SCL", "SCL"), ("3", "SDA", "SDA"), ("4", "GND", "GND")):
        c.poly([i2c[k], b[k]], net=net); c.text(672, b[k][1] + 4, lab, 10.5)
    c.text(720, 118, "Vin 2.5–5.5 V · I²C 2.5–3.6 V · 0x76", 10, fill=C['grey']); c.text(720, 132, "factory leads: red Vin, green SCL,", 10, fill=C['warnline']); c.text(720, 146, "white SDA, black GND → wire by pin", 10, fill=C['warnline'])
    # PMW3901
    p = S.connector(c, 640, 210, [("1", None), ("2", None), ("3", None), ("4", None), ("5", None), ("6", None)], ref=None, side="L", pitch=22)
    c.text(653, 202, "U4 PMW3901 (Holybro UART) — EXPERIMENTAL", 11, "start", "bold", C['expline'])
    for k, net, lab in (("1", "V5", "VCC"), ("2", "TX", "RXD (in)"), ("3", "RX", "TXD (out)"), ("6", "GND", "GND")):
        c.poly([t2[k], p[k]], net=net, arrow=None); c.text(672, p[k][1] + 4, lab, 10.5)
    c.nc(t2['4'][0] + 8, t2['4'][1]); c.nc(t2['5'][0] + 8, t2['5'][1]); c.text(590, t2['4'][1] + 14, "not used", 9.5, "middle", fill=C['grey'])
    c.text(760, 250, "3.3–5.2 V, 10 mA · 19 200 Bd · CX-OF", 10, fill=C['grey']); c.text(760, 266, "module pad order not published —", 10, fill=C['warnline']); c.text(760, 280, "confirm pins 1 & 6 with a meter (§7.3)", 10, fill=C['warnline'])
    # Ping2
    g = S.connector(c, 640, 375, [("1", None), ("2", None), ("3", None), ("4", None), ("5", None), ("6", None)], ref=None, side="L", pitch=22)
    c.text(653, 367, "U5 Ping2 sonar via BR-100112 adapter — OPTIONAL", 11, "start", "bold", C['grey'])
    for k, net, lab in (("1", "V5", "Vin"), ("2", "TX", "RX (in)"), ("3", "RX", "TX (out)"), ("6", "GND", "GND")):
        c.poly([t3[k], g[k]], net=net); c.text(672, g[k][1] + 4, lab, 10.5)
    c.nc(t3['4'][0] + 8, t3['4'][1]); c.nc(t3['5'][0] + 8, t3['5'][1])
    c.text(760, 415, "4.5–5.5 V, 0.9 A peak · 115 200 Bd · 3.3 V logic", 10, fill=C['grey']); c.text(760, 431, "adapter pin order not published — VERIFY", 10, fill=C['warnline'])
    c.text(760, 445, "factory: red Vin, black GND, white TX, green RX", 10, fill=C['warnline'])
    # Pi, Fathom, topside
    c.box(330, 660, 200, 80, "U6 Raspberry Pi 4", "BlueOS · MAVLink router\neth0 192.168.2.2", tsize=12, bsize=10.5)
    c.text(436, 650, "USB 2.0 (USB-A ↔ USB-C)", 10, "start", fill=C['usb']); c.poly([(430, 640), (430, 660)], net="USB")
    c.offsheet(330, 690, "+5V_COMP (Sheet 1)", "left", C['v5'], size=9.5); c.offsheet(330, 720, "GND (Sheet 1)", "left", C['gnd'], size=9.5)
    c.box(620, 660, 190, 80, "U7 Fathom-X", "onboard · HomePlug AV\nTB VIN 7–28 V · TB GND", tsize=12, bsize=10.5)
    c.poly([(530, 700), (620, 700)], net="ETH"); c.text(575, 694, "Eth", 10, "middle", fill=C['eth'])
    c.poly([(715, 740), (715, 790)], net="VBAT"); c.offsheet(715, 790, "VBAT_FX (Sheet 1)", "left", C['vbat'], size=9.5)
    c.poly([(760, 740), (760, 770), (790, 770)], net="GND"); c.offsheet(790, 770, "GND_FX", "right", C['gnd'], size=9.5)
    # tether twisted pair
    for k in range(6):
        x1 = 810 + k * 20
        c.path(f"M{x1},690 C{x1+5},680 {x1+15},710 {x1+20},700", stroke=C['teth'], sw=2.2)
        c.path(f"M{x1},700 C{x1+5},710 {x1+15},680 {x1+20},690", stroke=C['teth'], sw=2.2)
    c.text(875, 650, "TETHER: 1 twisted pair,", 10, "middle", "bold", C["teth"]); c.text(875, 663, "12–30 AWG, ≤ 300 m", 10, "middle", "bold", C["teth"])
    c.box(940, 660, 170, 80, "U8 Fathom-X", "topside · 5 V via USB mini-B", tsize=12, bsize=10.5)
    c.box(1130, 500, 150, 110, "Topside PC", "QGroundControl 5.x\nstatic 192.168.2.1/24\nUDP 14550", tsize=12, bsize=10.5)
    c.poly([(1110, 690), (1150, 690), (1150, 610)], net="ETH"); c.poly([(1180, 610), (1180, 680), (1110, 680)], net="USB")
    c.box(1130, 380, 150, 60, "Joystick / gamepad", "USB HID (required)", tsize=11.5, bsize=10)
    c.poly([(1205, 440), (1205, 500)], net="USB")
    c.legend(20, 60, [("net", "V5", "+5 V port VCC"), ("net", "GND", "GND"), ("net", "SCL", "I²C SCL"), ("net", "SDA", "I²C SDA"), ("net", "TX", "UART TX from FC"),
                      ("net", "RX", "UART RX to FC"), ("net", "USB", "USB"), ("net", "ETH", "Ethernet"), ("net", "TETH", "tether pair"), ("net", "VBAT", "VBAT_FX")], cols=1, colw=280, title="LEGEND")
    c.note(20, 300 + 50, ["* TELEM3 pins 4/5 = I2C4 on SN XXXX 001 XXXXXX", "  — leave unconnected on all units.", "Bar30 alt. on older units: GPS2 pins 4/5 (I2C2).",
                          "✖ NOT SUPPORTED: TELEM UART → Fathom-X directly", "  (Fathom-X bridges Ethernet only).", "Alt. FC link: TELEM1 ↔ Pi GPIO14/15, cross TX/RX,", "  SERIAL1_PROTOCOL = 2 (OPTIONAL)."], size=10.5, w=290)
    return c

@fig("6.7", "microros_client_agent", "micro-ROS client–agent integration: Teensy 4.1 client (static memory, rclc executor) and Jetson micro_ros_agent bridging to the ROS 2 DDS graph")
def f():
    c = Canvas(900, 380)
    c.status_box(40, 70, 300, 230, None)
    c.text(190, 92, "Teensy 4.1 — micro-ROS CLIENT", 13, "middle", "bold", C['navy'])
    for i, t in enumerate(["PlatformIO · micro_ros_platformio", "static allocation at compile time", "rclc_support / node / executor", "node: auss_teensy_flight_controller", "sub: cmd_vel (geometry_msgs/Twist)*", "pub: auss/imu (sensor_msgs/Imu)*", "SATCOM handbook: threat flag sub,", "FSM state pub (to be written)"]):
        c.text(56, 120 + i * 21, "▪ " + t, 11)
    c.status_box(560, 70, 300, 230, None)
    c.text(710, 92, "Jetson Orin Nano — AGENT", 13, "middle", "bold", C['navy'])
    for i, t in enumerate(["micro_ros_agent (Humble)", "serial /dev/ttyACM0 115200", "→ standard ROS 2 topics (DDS)", "consumers: YOLOv8 / mission planner,", "nav stack, FSM monitor"]):
        c.text(576, 120 + i * 21, "▪ " + t, 11)
    c.arrow([(340, 150), (560, 150)], net="USB", arrow="both"); c.text(450, 140, "USB serial — bench", 10.5, "middle"); c.text(450, 170, "UCLIENT_PROFILE_SERIAL=1", 9.5, "middle", fill=C["grey"])
    c.arrow([(340, 230), (560, 230)], net="ETH", arrow="both"); c.text(450, 220, "UDP / Ethernet — wet", 10.5, "middle")
    c.text(450, 260, "(transport switch after bench validation, master §4.2.2)", 10, "middle", fill=C['grey'])
    c.note(40, 315, ["* Master Rev 7 skeleton: cmd_vel→thruster and IMU publishing are superseded in the selected configuration (thrusters on Pixhawk;",
                     "  IMU = BNO085 on the Jetson). The client/agent transport is retained for Teensy ↔ Jetson exchange (threat flag, FSM state)."], size=10.5, w=820)
    return c

@fig("6.6", "pid_loop", "Discrete-time PID control loop with integral anti-windup and output clamping (100 Hz, Δt = 0.01 s)")
def f():
    c = Canvas(900, 310)
    c.circle(120, 140, 16, fill="#ffffff"); c.text(120, 145, "Σ", 14, "middle", "bold"); c.text(100, 128, "+", 12); c.text(124, 170, "−", 13)
    c.arrow([(30, 140), (104, 140)], net="DATA", label="setpoint", lpos=(60, 132))
    c.arrow([(136, 140), (200, 140)], net="DATA", label="e_k", lpos=(168, 132))
    for i, (t, eq) in enumerate((("P", "K_p · e_k"), ("I", "I_{k−1} + K_i e_k Δt  (clamped)"), ("D", "K_d (e_k − e_{k−1}) / Δt"))):
        y = 60 + i * 80
        c.box(240, y, 200, 50, t, eq, tsize=12, bsize=10.5)
        c.poly([(200, 140), (220, 140), (220, y + 25), (240, y + 25)], net="DATA", arrow="end")
        c.poly([(440, y + 25), (470, y + 25), (470, 140), (486, 140)], net="DATA")
    c.circle(500, 140, 14, fill="#ffffff"); c.text(500, 145, "Σ", 13, "middle", "bold")
    c.box(540, 115, 120, 50, "clamp", "U_k ∈ [−1, 1]", tsize=12, bsize=10.5)
    c.arrow([(514, 140), (540, 140)], net="DATA")
    c.box(700, 115, 160, 50, "actuator / plant", "thrust → vehicle", tsize=12, bsize=10.5)
    c.arrow([(660, 140), (700, 140)], net="DATA", label="U_k", lpos=(680, 132))
    c.poly([(860, 140), (880, 140), (880, 280), (120, 280), (120, 156)], net="DATA", arrow="end")
    c.text(500, 296, "measured state (sensor feedback)", 10.5, "middle", fill=C['grey'])
    return c

@fig("6.8", "teensy_firmware_arch", "Teensy 4.1 firmware architecture: non-blocking loop, micro-ROS executor, sensor inputs, surfacing FSM, SBD job and VBE outputs")
def f():
    c = Canvas(900, 420)
    c.status_box(330, 40, 240, 50, "loop() — non-blocking", "no delay(); millis() timers", tsize=12.5, bsize=10.5)
    mods = [("rclc_executor_spin_some", "10 ms; threat flag in", 40, 140), ("sensor drivers", "depth (src TBD), BMS SOC (TBD)", 250, 140),
            ("execute_surfacing_sequence()", "FSM (Listing G.10)", 460, 140), ("thrusters_enabled flag", "→ thruster neutral: path TBD", 670, 140)]
    for t, b_, x, y in mods:
        c.status_box(x, y, 190, 56, t, b_, status="tbd" if "TBD" in b_ else "ok", tsize=11.5, bsize=10)
        c.arrow([(450, 90), (450, 115), (x + 95, 115), (x + 95, y)], net="DATA")
    c.status_box(380, 250, 200, 56, "pack_telemetry()", "8-byte v1 payload", tsize=12, bsize=10.5)
    c.status_box(600, 250, 200, 56, "sat_update()", "AT / SBDWB / SBDIX job", tsize=12, bsize=10.5)
    c.status_box(160, 250, 200, 56, "VBE outputs", "pin 4 pump · pin 5 valve", tsize=12, bsize=10.5)
    c.arrow([(555, 196), (480, 250)], net="DATA"); c.arrow([(555, 196), (700, 250)], net="DATA"); c.arrow([(555, 196), (260, 250)], net="DATA")
    c.status_box(600, 340, 200, 50, "Serial2 19 200 8N1", "→ RockBLOCK 9603", tsize=11.5, bsize=10)
    c.status_box(160, 340, 200, 50, "MOSFET drivers Q1 / Q2", "→ pump M1 / valve L1", tsize=11.5, bsize=10)
    c.arrow([(700, 306), (700, 340)], net="TX", arrow="both"); c.arrow([(260, 306), (260, 340)], net="SIG")
    return c

if __name__ == "__main__":
    render()
