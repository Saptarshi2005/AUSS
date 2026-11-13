from figreg import *

@fig("1.1", "overall_vehicle_electronics", "Overall AUSS vehicle electronics block diagram (selected configuration, Rev 8.0)")
def f():
    c = Canvas(900, 1010)
    c.text(450, 24, "AUSS VEHICLE ELECTRONICS — SYSTEM BLOCK DIAGRAM (not a schematic; see Ch. 5–11 for pin-level drawings)", 12.5, "middle", "bold", C['navy'])
    # ---- power column
    c.rect(14, 40, 872, 150, fill="#fbf7f7", stroke=C['vbat'], sw=1, dash="4,3", rx=6)
    c.text(24, 58, "POWER DOMAIN (Ch. 5)", 12, weight="bold", fill=C['vbat'])
    c.status_box(30, 70, 120, 56, "BT1 4S battery", "14.8 V nom / 16.8 V\nchemistry TBD", tsize=12, bsize=10.5)
    c.status_box(178, 70, 100, 56, "SW1 + F1", "main switch\nfuse (rating TBD)", tsize=12, bsize=10.5)
    c.status_box(306, 70, 112, 56, "PM1 PM02 V3", "V/I sense\n5.2 V / 3 A", tsize=12, bsize=10.5)
    c.status_box(446, 70, 100, 56, "PDB", "VBAT bus bars\nstar ground", tsize=12, bsize=10.5)
    c.status_box(574, 70, 132, 56, "ESC1–ESC6", "Basic ESC 30 A\n→ 6 × T200", tsize=12, bsize=10.5)
    c.status_box(734, 70, 140, 56, "M1–M6 T200", "4 horizontal (45°)\n2 vertical", tsize=12, bsize=10.5)
    for x1, x2 in ((150, 178), (278, 306), (418, 446), (546, 574), (706, 734)):
        c.arrow([(x1, 98), (x2, 98)], net="VBAT")
    c.status_box(446, 138, 132, 44, "U2 5 V buck ≥3 A", "→ Raspberry Pi 4", tsize=11.5, bsize=10.5)
    c.status_box(596, 138, 132, 44, "F2 1 A → Fathom-X", "VBAT_FX 7–28 V", tsize=11.5, bsize=10.5)
    c.status_box(30, 138, 250, 44, "BMS / INA228 + shunt → Teensy", "SOC over I²C — pins & sense point TBD", status="tbd", tsize=11.5, bsize=10.5)
    c.status_box(746, 138, 128, 44, "Jetson supply", "9–20 V branch — TBD", status="tbd", tsize=11.5, bsize=10.5)
    c.arrow([(496, 126), (496, 138)], net="VBAT"); c.arrow([(640, 126), (640, 138)], net="VBAT")
    # ---- processors
    px = dict(pix=(30, 240, 260, 250), pi=(330, 240, 230, 130), jet=(600, 240, 270, 250), tee=(330, 560, 260, 260))
    c.status_box(*px['pix'], None)
    c.text(160, 262, "Holybro Pixhawk 6C", 14, "middle", "bold", C['navy'])
    c.text(160, 279, "ArduSub 4.7.x · EKF3 · AP_Motors6DOF", 11, "middle", fill=C['grey'])
    ports = ["I2C (bus 2) ← Bar30", "TELEM2 ← PMW3901 (CX-OF)", "TELEM3 ← Ping2 (optional)", "POWER1 ← PM02 V3",
             "I/O PWM OUT CH1–6 → ESC1–6", "USB-C → Raspberry Pi 4 (SERIAL0)", "Internal IMU + compass + baro"]
    for i, t in enumerate(ports):
        c.text(44, 306 + i * 24, "▪ " + t, 11.5)
    c.status_box(*px['pi'], "Raspberry Pi 4 + BlueOS", "MAVLink router\neth0 192.168.2.2\nUSB ↔ Pixhawk\nEthernet ↔ Fathom-X", tsize=13, bsize=11)
    c.status_box(*px['jet'], None)
    c.text(735, 262, "NVIDIA Jetson Orin Nano", 14, "middle", "bold", C['navy'])
    c.text(735, 279, "Ubuntu 22.04 · ROS 2 Humble (NAV-EVR-01)", 11, "middle", fill=C['grey'])
    jl = ["robot_localization EKF", "Nav2 (X/Y) + depth bridge", "MAVROS → ArduSub (link TBD)", "YOLOv8 TensorRT FP16",
          "Sonar CFAR → PointCloud2 → OctoMap", "micro-ROS agent (↔ Teensy)", "Bulk logs (NVMe)"]
    for i, t in enumerate(jl):
        c.text(614, 306 + i * 24, "▪ " + t, 11.5)
    c.status_box(*px['tee'], None)
    c.text(460, 582, "Teensy 4.1 (600 MHz Cortex-M7)", 13.5, "middle", "bold", C['navy'])
    c.text(460, 599, "SATCOM · VBE · surfacing FSM · micro-ROS client", 11, "middle", fill=C['grey'])
    tl = ["Serial2 (pins 7/8) ↔ RockBLOCK 9603", "pin 4 → pump driver Q1", "pin 5 → solenoid driver Q2",
          "micro-ROS: USB (bench) / UDP-Eth (wet)", "depth source for FSM — TBD", "BMS SOC I²C — TBD", "GNSS UART, probe, OnOff — TBD", "acoustic modem UART — TBD"]
    for i, t in enumerate(tl):
        c.text(344, 626 + i * 23, "▪ " + t, 11.5, fill=C['grey'] if 'TBD' in t else C['ink'])
    # links
    c.arrow([(290, 300), (330, 300)], net="USB", arrow="both", label="USB 2.0", lpos=(310, 292))
    c.status_box(330, 410, 230, 70, "Fathom-X (vehicle)", "HomePlug AV bridge\n→ tether pair → topside", tsize=12.5, bsize=11)
    c.arrow([(445, 370), (445, 410)], net="ETH", arrow="both", label="Ethernet", lpos=(486, 395))
    c.arrow([(735, 490), (735, 640), (590, 640)], net="DATA", arrow="both", label="micro-ROS (XRCE-DDS)", lpos=(680, 632))
    c.arrow([(600, 300), (560, 300)], net="TBD", arrow="end", label="MAVROS ↔ ArduSub physical link TBD", lpos=(580, 226))
    # sensors left
    c.status_box(30, 520, 120, 46, "Bar30 MS5837", "I²C 0x76", tsize=11.5, bsize=10.5)
    c.status_box(30, 576, 120, 46, "PMW3901", "UART 19 200 Bd", status="exp", tsize=11.5, bsize=10.5)
    c.status_box(30, 632, 120, 46, "Ping2 sonar", "UART 115 200 Bd", status="opt", tsize=11.5, bsize=10.5)
    c.arrow([(150, 543), (180, 543), (180, 490)], net="SDA")
    c.arrow([(150, 599), (200, 599), (200, 490)], net="RX", stroke=C['expline'])
    c.arrow([(150, 655), (220, 655), (220, 490)], net="RX")
    # jetson sensors
    c.status_box(610, 520, 125, 46, "BNO085 IMU", "bus/pins TBD", status="tbd", tsize=11.5, bsize=10.5)
    c.status_box(745, 520, 125, 46, "Camera (BOM)", "USB UVC — verify", status="tbd", tsize=11.5, bsize=10.5)
    c.status_box(745, 576, 125, 46, "FLS / SSS sonar", "Ethernet — model TBD", status="tbd", tsize=11.5, bsize=10.5)
    c.arrow([(672, 520), (672, 490)], net="TBD"); c.arrow([(807, 520), (807, 490)], net="TBD"); c.arrow([(870, 599), (885, 599), (885, 470), (870, 470)], net="TBD")
    # teensy peripherals
    c.status_box(30, 760, 250, 56, "RockBLOCK 9603 (in radome)", "Iridium SBD · 5 V ≤450 mA", tsize=12, bsize=10.5)
    c.arrow([(330, 690), (300, 690), (300, 788), (280, 788)], net="TX", arrow="both", label="UART 19 200 8N1", lpos=(255, 720))
    c.status_box(330, 850, 260, 56, "VBE: pump M1 + solenoid L1", "via MOSFET drivers (values TBD)", tsize=12, bsize=10.5)
    c.arrow([(460, 820), (460, 850)], net="SIG")
    c.status_box(620, 760, 250, 56, "Acoustic modem (BOM: M64)", "model & host UART TBD", status="tbd", tsize=12, bsize=10.5)
    c.arrow([(590, 760), (620, 788)], net="TBD", arrow="both")
    c.legend(30, 920, LEG_STATUS + [("net", "TBD", "Link not specified in source")], cols=3, colw=280, title="STATUS")
    return c


@fig("1.2", "mission_control_c2_architecture", "AUSS Mission Control and End-to-End Command & Control Architecture", land=True)
def f():
    W, H = 1300, 900
    c = Canvas(W, H)
    c.frame("AUSS MISSION CONTROL AND END-TO-END COMMAND & CONTROL ARCHITECTURE", sheet="Sheet 1 of 1", fig="Figure 1.2")
    cols = [("1 · VEHICLE DATA SOURCES", 20, 250), ("2 · VEHICLE COMMS", 290, 150), ("3 · BEARER", 460, 165),
            ("4 · GROUND SEGMENT", 645, 170), ("5 · BACKEND & PERSISTENCE", 835, 200), ("6 · MISSION CONTROL", 1055, 225)]
    for t, x, w in cols:
        c.rect(x, 44, w, 32, fill=C['navy'], stroke=C['navy'], rx=3)
        c.text(x + w / 2, 65, t, 11, "middle", "bold", "#ffffff")
    # lanes
    lanes = [("A  LIVE TETHER PATH (development & tank trials)", 86, 172, "#f4f8fc"),
             ("B  SATELLITE SBD EVENT PATH (surface only, store-and-forward)", 266, 230, "#fff8f0"),
             ("C  ACOUSTIC PATH (submerged, low rate)", 504, 110, "#f6f6f6"),
             ("D  BULK OFFLOAD (Ethernet at dock)", 622, 110, "#f4fbf6")]
    for t, y, h, f in lanes:
        c.rect(14, y, 1032, h, fill=f, stroke=C['lgrey'], sw=0.8, rx=4)
        c.text(22, y + 15, t, 11.5, weight="bold", fill=C['navy'])
    # Lane A
    c.status_box(28, 108, 228, 140, None)
    c.text(142, 126, "Pixhawk 6C / ArduSub", 12.5, "middle", "bold", C['navy'])
    for i, t in enumerate(["attitude, heading (EKF3)", "depth (Bar30), mode, arming", "battery V / I (PM02 V3)", "servo/thruster outputs", "optical-flow / range (exp./opt.)"]):
        c.text(36, 146 + i * 18, "▪ " + t, 11)
    c.status_box(290, 120, 150, 60, "Raspberry Pi 4", "BlueOS MAVLink\nrouter", tsize=12, bsize=11)
    c.status_box(290, 190, 150, 50, "Fathom-X (vehicle)", "HomePlug AV", tsize=12, bsize=11)
    c.status_box(460, 140, 165, 70, "Tether twisted pair", "≤ 80 Mb/s practical\n≤ 300 m tested", tsize=12, bsize=11)
    c.status_box(645, 110, 170, 60, "Fathom-X (topside)", "USB-powered", tsize=12, bsize=11)
    c.status_box(645, 178, 170, 70, "Topside PC", "QGroundControl 5.x\n192.168.2.1 · UDP 14550", tsize=12, bsize=11)
    c.status_box(835, 150, 200, 70, "Live telemetry adapter", "MAVLink → backend\nINTEGRATION REQUIREMENT", status="exp", tsize=12, bsize=10.5)
    c.arrow([(256, 150), (290, 150)], net="USB", arrow="both", label="USB", lpos=(273, 143))
    c.arrow([(365, 180), (365, 190)], net="ETH", arrow="both")
    c.arrow([(440, 215), (460, 190)], net="ETH", arrow="both")
    c.arrow([(625, 165), (645, 140)], net="TETH", arrow="both")
    c.arrow([(730, 170), (730, 178)], net="ETH", arrow="both")
    c.arrow([(815, 213), (835, 200)], net="TBD", arrow="end")
    c.arrow([(815, 125), (1055, 125)], net="TBD", arrow="end", label="MAVLink → dashboard: TBD", lpos=(935, 118))
    c.arrow([(1035, 185), (1055, 185)], net="TBD", arrow="end")
    c.arrow([(645, 236), (600, 236), (600, 252), (250, 252), (250, 248)], net="DATA", arrow="end", label="pilot commands (MANUAL_CONTROL) ← joystick", lpos=(430, 248))
    # Lane B
    c.status_box(28, 288, 228, 200, None)
    c.text(142, 306, "Teensy 4.1 surfacing FSM", 12.5, "middle", "bold", C['navy'])
    for i, t in enumerate(["trigger: threat flag (Jetson)", "  or battery ≤ 20 % (BMS)", "VBE ascent → surface lock (5 s)",
                           "pack 8-byte payload v1:", "  threat 2b · battery 6b · depth 10b", "  lat 23b · lon 23b", "non-blocking AT/SBD job", "dive or await ACK (MH-EVR-14)"]):
        c.text(36, 326 + i * 18, ("▪ " if not t.startswith("  ") else "   ") + t.strip(), 11)
    c.status_box(290, 300, 150, 72, "RockBLOCK 9603", "in GRP radome on\nfixed mast (Topology B)", tsize=12, bsize=11)
    c.status_box(290, 386, 150, 50, "Conductivity probe", "2 s dry before keying", tsize=11.5, bsize=10.5)
    c.status_box(460, 300, 165, 82, "Iridium constellation", "L-band 1616–1626.5 MHz\nMO ≤ 340 B · MT ≤ 270 B\n20 s … minutes", tsize=12, bsize=10.5)
    c.status_box(645, 300, 170, 82, "Ground Control", "HTTP_POST (form) or\nHTTP_JSON; 200 OK ≤ 3 s;\nretry 1 min, ×2 back-off", tsize=12, bsize=10.5)
    c.status_box(835, 288, 200, 130, None)
    c.text(935, 306, "FastAPI backend", 12.5, "middle", "bold", C['navy'])
    for i, t in enumerate(["POST /iridium-webhook", "persist raw first (§12.4)", "idempotent on MOMSN / seq", "decode 8-byte v1 payload", "verify JWT (SAT-EVR-20)", "broadcast JSON → /ws"]):
        c.text(845, 326 + i * 16.5, "▪ " + t, 11)
    c.status_box(835, 426, 200, 62, "ACK service", "MT 0x81 · seq echo · HMAC\nSPECIFIED §12.5 — not in v1", status="exp", tsize=11.5, bsize=10.5)
    c.arrow([(256, 336), (290, 336)], net="TX", arrow="both", label="UART", lpos=(273, 296))
    c.arrow([(365, 372), (365, 386)], net="SIG", arrow="start")
    c.arrow([(440, 330), (460, 330)], net="RF", arrow="end", label="MO", lpos=(450, 296))
    c.arrow([(625, 330), (645, 330)], net="RF", arrow="end")
    c.arrow([(815, 330), (835, 330)], net="DATA", arrow="end", label="HTTPS", lpos=(825, 296))
    c.arrow([(1035, 350), (1055, 350)], net="DATA", arrow="end")
    # return ACK path
    c.arrow([(835, 470), (730, 470), (730, 382)], net="TBD", arrow="end", stroke=C['expline'])
    c.arrow([(645, 368), (625, 368)], net="RF", arrow="end", stroke=C['expline'])
    c.arrow([(460, 368), (440, 368)], net="RF", arrow="end", stroke=C['expline'], label="MT", lpos=(450, 396))
    c.arrow([(290, 355), (256, 355)], net="TX", arrow="end", stroke=C['expline'])
    c.text(560, 494, "Return path: MT acknowledgement retrieved in the same SBD session (master §7.4.4) — SPECIFIED, not implemented in the v1 firmware/backend (MH-EVR-13/14)", 10.5, "middle", italic=True, fill=C['expline'])
    # Lane C
    c.status_box(28, 524, 228, 82, "Vehicle acoustic frame", "same 8-byte bit-packed layout\n(threat, battery, depth, lat, lon)\nhost UART TBD", tsize=12, bsize=10.5)
    c.status_box(290, 530, 150, 70, "Acoustic modem", "vehicle unit\n(BOM: Water Linked M64)", status="tbd", tsize=12, bsize=10.5)
    c.status_box(460, 530, 165, 70, "Water column", "100–500 bps (master)\n64 bps (M64) → ~1 s/frame", tsize=12, bsize=10.5)
    c.status_box(645, 530, 170, 70, "Topside modem + interface", "USB-UART (BOM item 28)", status="tbd", tsize=12, bsize=10.5)
    c.status_box(835, 530, 200, 70, "Acoustic ingestion", "INTEGRATION REQUIREMENT", status="exp", tsize=12, bsize=10.5)
    for x1, x2 in ((256, 290), (440, 460), (625, 645), (815, 835)):
        c.arrow([(x1, 565), (x2, 565)], net="TBD", arrow="end")
    c.arrow([(1035, 565), (1055, 565)], net="TBD", arrow="end")
    # Lane D
    c.status_box(28, 642, 228, 82, "Jetson onboard logs", "filtered odometry, YOLOv8 detections,\nsonar logs, OctoMap, video (NVMe)\nTeensy failsafe log (microSD)", tsize=12, bsize=10.5)
    c.status_box(290, 650, 150, 66, "Dock Ethernet", "offload when docked", tsize=12, bsize=10.5)
    c.status_box(460, 650, 165, 66, "Wired link", "GB per mission", tsize=12, bsize=10.5)
    c.status_box(645, 650, 170, 66, "Offload host", "mission-ID keyed upload", status="tbd", tsize=12, bsize=10.5)
    c.status_box(835, 636, 200, 92, "Object storage + TS index", "keyed by mission ID\nretention policy applies\nreconcile vs SBD events", tsize=12, bsize=10.5)
    for x1, x2 in ((256, 290), (440, 460), (625, 645), (815, 835)):
        c.arrow([(x1, 683), (x2, 683)], net="ETH", arrow="end")
    c.arrow([(1035, 683), (1055, 683)], net="DATA", arrow="end")
    # Mission control column
    c.rect(1055, 86, 225, 642, fill="#f7f9fc", stroke=C['navy'], sw=1.4, rx=5)
    c.text(1167, 106, "Mission Control Dashboard", 13, "middle", "bold", C['navy'])
    c.text(1167, 122, "(React/Vue + Leaflet/Mapbox per source)", 10.5, "middle", fill=C['grey'])
    mods = ["Live vehicle status", "Tactical location map", "Battery % / voltage", "Depth & pressure", "Attitude / orientation",
            "Velocity & filtered odometry", "Navigation / mission state", "Thruster & propulsion", "Sensor health", "Sonar & environment",
            "Camera / detections", "Threat classification & alerts", "SATCOM link & MO/MT status", "VBE & surfacing state",
            "Low-battery failsafe", "ACK status & countdown", "Telemetry history", "Mission replay", "Detection records"]
    for i, m in enumerate(mods):
        c.text(1068, 146 + i * 21.5, "▢ " + m, 11.2)
    c.rect(1063, 560, 209, 70, fill="#ffffff", stroke=C['grey'], sw=0.8, rx=3)
    c.text(1070, 576, "Freshness flag on every value:", 10.5, weight="bold")
    c.text(1070, 592, "LIVE · DELAYED · STALE ·", 10.5); c.text(1070, 607, "UNAVAILABLE · SIMULATED", 10.5)
    c.text(1070, 622, "(definitions: Table 12.6)", 10.5, fill=C['grey'])
    c.status_box(1063, 646, 209, 70, "Operator / duty officer", "independent paging channel\nfor low-battery alerts (§12.8)", status="green", tsize=12, bsize=10.5)
    # legend
    c.legend(20, 748, [("net", "ETH", "Ethernet / tether LAN"), ("net", "TETH", "Tether pair (HomePlug AV)"), ("net", "RF", "Iridium L-band RF"),
                       ("net", "TX", "UART"), ("net", "USB", "USB"), ("net", "DATA", "IP / application data"),
                       ("net", "TBD", "Not specified — integration requirement")] + LEG_STATUS, cols=3, colw=330, title="LEGEND")
    c.text(1060, 760, "SBD carries only small event\nmessages (≤ 340 B MO).\nRaw video, high-rate sonar\nand continuous streams use\nthe tether (live) or dock\nEthernet (bulk) — never SATCOM.", 11, fill=C['warnline'], weight="bold")
    return c

if __name__ == "__main__":
    render()
