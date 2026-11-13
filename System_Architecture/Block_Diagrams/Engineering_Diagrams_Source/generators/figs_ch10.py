from figreg import *
from svgkit import vwire, hwire, sgnd
import flowkit as FK

# ---------------------------------------------------------------- 10.1
@fig("10.1", "bimodal_comms", "Communication architecture: live tether link (development / tethered trials), acoustic link (submerged, low rate), Iridium SBD (surfaced, event messages) and dock Ethernet (bulk offload)")
def f():
    c = Canvas(900, 640)
    cols = [("LINK", 20, 150), ("WHEN AVAILABLE", 175, 165), ("BEARER / RATE", 345, 175), ("CARRIES", 525, 200), ("MUST NOT CARRY", 730, 150)]
    for t, x, w in cols:
        c.rect(x, 20, w, 30, fill=C['navy'], stroke=C['navy'], rx=3); c.text(x + w / 2, 40, t, 11.5, "middle", "bold", "#ffffff")
    rows = [
        ("Tether (Fathom-X)", "ok", "bench, tank, tethered\ntrials only", "HomePlug AV, 1 pair\n≤ 80 Mb/s practical\n≤ 300 m tested", "MAVLink (QGC UDP 14550),\nBlueOS web UI, video (BlueOS)", "— (no untethered use)"),
        ("Acoustic modem", "tbd", "submerged, local\nsurface asset in range", "100–500 bps (master)\n64 bps (BOM cand. M64)\n8-byte frame", "threat type, battery,\ndepth, lat/lon, ACK_TIMEOUT\nflag, failsafe state", "video, sonar images,\nfree text / JSON / ROS"),
        ("Iridium SBD\n(RockBLOCK 9603)", "ok", "surfaced only, antenna\nin air, mast upright,\nprobe dry ≥ 2 s", "store-and-forward\nMO ≤ 340 B · MT ≤ 270 B\n20 s … minutes", "event messages: low-battery\nalert / threat event (v1 8 B);\nMT acknowledgement (§12.5)", "raw video, sonar,\ncontinuous telemetry\nstreams"),
        ("Dock Ethernet", "tbd", "docked (after mission)", "wired, GB per mission\n(interface TBD)", "bulk logs: odometry,\ndetections, OctoMap,\nsonar, video, FSM log", "—"),
    ]
    y = 62
    for name, st, when, bearer, carries, nott in rows:
        h = 102
        c.status_box(20, y, 150, h, name, None, status=st, tsize=12.5)
        for (t, x, w) in zip((when, bearer, carries, nott), (175, 345, 525, 730), (165, 175, 200, 150)):
            c.rect(x, y, w, h, fill="#ffffff", stroke=C['lgrey'], sw=1)
            lines = t.split("\n")
            for i, ln in enumerate(lines):
                c.text(x + 8, y + h / 2 - (len(lines) - 1) * 7.5 + 4 + i * 15, ln, 10.8, fill=C['warnline'] if x == 730 and ln != "—" else C['ink'])
        y += h + 8
    c.note(20, y + 6, ["Division of labour (master §7.1): the links are NOT redundant. The acoustic modem is the continuous",
                       "low-rate channel while submerged; SBD is reserved for events that justify surfacing; bulk data never",
                       "crosses SBD. Tether: development / tethered-trial link only (ArduSub HB §13)."], size=10.8, w=860)
    c.legend(20, y + 72, [("box", (C['fill'], C['navy'], None), "Documented / CONFIRMED interface"), ("box", (C['tbd'], C['tbdline'], "5,4"), "Model / interface TBD (see register)")], cols=2, colw=330, title="STATUS")
    return c

# ---------------------------------------------------------------- 10.2
@fig("10.8", "packet_64bit_layout", "64-bit (8-byte) bit-packed telemetry layout used by the acoustic frame (master §7.2.2) and the SBD v1 payload (SATCOM HB Ch. 8): bit positions, scaling and little-endian byte order")
def f():
    c = Canvas(900, 470)
    fields = [("threat", 2, 0, "#e8eef7"), ("battery", 6, 2, "#fdecea"), ("depth (m)", 10, 8, "#e8f5e9"), ("lat_scaled", 23, 18, "#fff4e5"), ("lon_scaled", 23, 41, "#f3e5f5")]
    x0, W = 30, 840; px = W / 64
    c.text(30, 40, "BIT POSITION (LSB = bit 0, transmitted in byte 0)", 11.5, weight="bold", fill=C['navy'])
    for nm, n, s, col in fields:
        x = x0 + s * px
        c.rect(x, 60, n * px, 60, fill=col, stroke=C['navy'], sw=1.4)
        c.text(x + n * px / 2, 86, nm if n > 3 else "thr", 12 if n > 3 else 10, "middle", "bold")
        c.text(x + n * px / 2, 104, f"{n} bit" if n > 3 else "2b", 10.5, "middle", fill=C['grey'])
        c.text(x, 134, str(s), 10, "middle", fill=C['grey'])
    c.text(x0 + W, 134, "64", 10, "middle", fill=C['grey'])
    # byte ruler
    for b in range(8):
        x = x0 + b * 8 * px
        c.rect(x, 150, 8 * px, 26, fill="#ffffff", stroke=C['grey'], sw=1)
        c.text(x + 4 * px, 168, f"byte {b}", 11, "middle")
    c.text(x0, 195, "Wire order: byte 0 first (Cortex-M7 little-endian); backend: int.from_bytes(…, 'little').", 10.5, fill=C['grey'])
    c.text(x0, 210, "The modem receives the 8 bytes via AT+SBDWB=8 followed by a 2-byte checksum.", 10.5, fill=C['grey'])
    rows = [("threat_type", "0–1", "0 Clear · 1 Diver · 2 Mine · 3 USO", "source FW sends only 0/1 (SAT-EVR-11)"),
            ("battery_lvl", "2–7", "0–63 (% — cannot hold 64–100)", "saturate / scale (SAT-EVR-10)"),
            ("depth", "8–17", "0–1023 m, integer", "clamp before cast"),
            ("lat_scaled", "18–40", "lat = scaled/10⁴ − 90 (Eq. 10.3)", "≈ 11 m resolution"),
            ("lon_scaled", "41–63", "lon = scaled/10⁴ − 180", "position source TBD (MH-EVR-19)")]
    y = 236
    for i, h in enumerate(["Field", "Bits", "Range / scaling", "Note"]):
        c.text([34, 200, 290, 620][i], y, h, 11, weight="bold", fill=C['navy'])
    for r in rows:
        y += 24
        c.line(30, y - 16, 870, y - 16, stroke=C['lgrey'], sw=0.8)
        for i, t in enumerate(r):
            c.text([34, 200, 290, 620][i], y, t, 10.8, mono=(i == 0), fill=C['warnline'] if i == 3 and "EVR" in t else C['ink'])
    c.note(30, y + 18, ["Worked example (SATCOM HB desk check): threat 1, battery 63, depth 5 m, 22.5726° N, 88.3639° E",
                        "→ FD0578B544EEE551 (hex, byte 0 first). Layout verified with arm-none-eabi-g++ 13.2 static_asserts",
                        "(packed: 8 B; without packed: 12 B). Explicit shift/mask packer: Listing G.9."], size=10.5, w=840)
    return c

# ---------------------------------------------------------------- 10.3
@fig("10.2", "satcom_topologies", "SATCOM topology selection: (A) acoustic hop to a surface relay buoy, (B) integrated surfacing mast — SELECTED, (C) expendable message capsule — rejected")
def f():
    c = Canvas(900, 470)
    for i, (t, st) in enumerate([("(A) Surface relay buoy / tethered buoy — REJECTED", "warn"), ("(B) Integrated surfacing mast — SELECTED", "green"), ("(C) Message capsule — REJECTED", "warn")]):
        x = 20 + i * 293
        c.rect(x, 20, 280, 340, fill="#f6fbff" if st == "green" else "#ffffff", stroke=C['okline'] if st == "green" else C['grey'], sw=2 if st == "green" else 1, rx=5)
        c.text(x + 140, 42, t.split(" — ")[0], 12, "middle", "bold", C['navy'])
        c.text(x + 140, 58, t.split(" — ")[1], 11, "middle", "bold", C['okline'] if st == "green" else C['warnline'])
        c.rect(x + 8, 160, 264, 192, fill=C['water'], stroke="none")
        c.line(x + 8, 160, x + 272, 160, stroke="#1565c0", sw=1.4)
        c.text(x + 266, 154, "sea surface", 9.5, "end", fill="#1565c0")
        # satellite
        c.rect(x + 120, 72, 40, 16, fill="#ffffff", stroke=C['navy']); c.line(x + 100, 80, x + 120, 80); c.line(x + 160, 80, x + 180, 80)
        c.rect(x + 86, 75, 14, 10, fill=C['lgrey'], stroke=C['navy']); c.rect(x + 180, 75, 14, 10, fill=C['lgrey'], stroke=C['navy'])
        c.text(x + 140, 104, "Iridium", 9.5, "middle", fill=C['grey'])
    # A
    x = 20
    c.ellipse(x + 80, 158, 30, 9, fill="#ffe0b2", stroke=C['expline']); c.text(x + 80, 145, "buoy", 10, "middle")
    c.ellipse(x + 160, 290, 60, 18, fill=C['fill'], stroke=C['navy']); c.text(x + 160, 294, "AUSS (submerged)", 10, "middle")
    c.line(x + 80, 167, x + 140, 274, stroke=C['grey'], sw=1.2, dash="4,3"); c.text(x + 40, 230, "acoustic /\ntether", 10, fill=C['grey'])
    c.line(x + 80, 149, x + 130, 90, stroke=C['rf'], sw=1.2, dash="2,3")
    # B
    x = 313
    c.ellipse(x + 140, 172, 80, 16, fill=C['fill'], stroke=C['navy']); c.text(x + 140, 200, "AUSS surfaced (VBE)", 10, "middle")
    c.rect(x + 136, 120, 8, 40, fill=C['lgrey'], stroke=C['navy']); c.path(f"M{x+126},{120} a14,14 0 0 1 28,0 z", fill="#fff4e5", stroke=C['expline'], sw=1.4)
    c.line(x + 140, 104, x + 140, 92, stroke=C['rf'], sw=1.4, dash="2,3", arrow="end")
    c.text(x + 160, 126, "radome", 9.5, fill=C['expline'])
    # C
    x = 606
    c.ellipse(x + 90, 156, 12, 8, fill="#ffe0b2", stroke=C['expline']); c.text(x + 90, 143, "capsule", 10, "middle")
    c.ellipse(x + 170, 290, 60, 18, fill=C['fill'], stroke=C['navy']); c.text(x + 170, 294, "AUSS", 10, "middle")
    c.line(x + 92, 164, x + 150, 276, stroke=C['grey'], sw=1.2, dash="4,3"); c.text(x + 30, 240, "ejected,\nsingle use", 10, fill=C['grey'])
    c.line(x + 92, 148, x + 130, 90, stroke=C['rf'], sw=1.2, dash="2,3")
    c.text(x + 140, 336, "transmit-only: cannot receive", 10, "middle", fill=C['warnline']); c.text(x + 140, 350, "the §11.5 acknowledgement", 10, "middle", fill=C['warnline'])
    c.text(20 + 140, 336, "snag hazard; winch + dynamic gland;", 10, "middle", fill=C['warnline']); c.text(160, 350, "fouled tether immobilises vehicle", 10, "middle", fill=C['warnline'])
    c.text(313 + 140, 336, "fixed mast: no moving parts, no", 10, "middle", fill=C['okline']); c.text(453, 350, "sliding seal; vehicle gives up depth", 10, "middle", fill=C['okline'])
    c.note(20, 372, ["Master §7.4.1 evaluated A, B and C and selected B. The SATCOM HB labels A 'Recommended' but develops only B;",
                     "this handbook follows the master: Topology B is the only SATCOM architecture.",
                     "Path B: AUSS → Iridium → Ground Control gateway → FastAPI backend. Costs of B are paid once at design",
                     "time: permanent mast drag (§2.3) and reduced BG from the mast mass (§2.1)."], size=10.5, w=860)
    return c

# ---------------------------------------------------------------- 10.4
@fig("10.4", "teensy_rockblock_uart", "Teensy 4.1 to RockBLOCK 9603 UART interface (SATCOM HB Diagram 2): Serial2 at 19 200 Bd 8N1, 3-wire, flow control disabled (AT&K0)", land=True)
def f():
    c = Canvas(1300, 780)
    c.frame("TEENSY 4.1 ↔ ROCKBLOCK 9603 — SBD MODEM INTERFACE", sheet="Sheet 1 of 1", fig="Figure 10.4")
    t = S.ic(c, 120, 140, 260, 380, ref="U20", name="Teensy 4.1", sub="i.MX RT1062 · 3.3 V I/O (NOT 5 V tolerant)",
             right=[(8, "TX2 (Serial2)"), (7, "RX2 (Serial2)"), ("VIN", "VIN 5 V"), ("GND", "GND"), ("TBD", "GPIO — OnOff (TBD)"), ("TBD ", "GPIO — NetAv (TBD)")],
             pitch=54, stub=30, namey="top")
    r = S.ic(c, 820, 120, 280, 460, ref="U23", name="RockBLOCK 9603", sub="Iridium 9603N · 10-pin Molex PicoBlade · 3.3 V LVTTL",
             left=[(6, "TXD (input)"), (1, "RXD (output)"), (8, "5V In"), (10, "GND"), (7, "OnOff (sleep)"), (4, "NetAv"), (5, "RI"), (2, "CTS"), (3, "RTS"), (9, "Li-Ion In")],
             pitch=40, stub=30, namey="top")
    # TX
    a = t["8"]; b = r["6"]
    c.poly([a, (600, a[1]), (600, b[1]), b], net="TX", arrow="end"); c.text(500, a[1] - 8, "AT commands + 8-byte payload →", 11, "middle", fill=C['tx'])
    a = t["7"]; b = r["1"]
    c.poly([b, (640, b[1]), (640, a[1]), a], net="RX", arrow="end"); c.text(500, a[1] - 8, "← OK / READY / 0 / +SBDIX", 11, "middle", fill=C['rx'])
    # power
    a = t["VIN"]; b = r["8"]
    c.poly([a, (520, a[1])], net="V5"); c.poly([(520, a[1]), (700, a[1]), (700, b[1]), b], net="V5"); c.dot(520, a[1])
    c.poly([(520, a[1]), (520, 548)], net="V5"); c.offsheet(520, 548, "+5V_LOGIC (Fig. 5.4 / 5.5)", "left", C['v5'], 10.5)
    a = t["GND"]; b = r["10"]
    c.poly([a, (560, a[1])], net="GND"); c.poly([(560, a[1]), (740, a[1]), (740, b[1]), b], net="GND"); c.dot(560, a[1])
    c.poly([(560, a[1]), (560, 600)], net="GND"); c.gnd(560, 600); c.text(570, 612, "common ground (star point, Fig. 4.3)", 10.5, fill=C['grey'])
    # TBD lines
    for k, rp in (("TBD", "7"), ("TBD ", "4")):
        a = t[k]; b = r[rp]
        c.poly([a, (780, a[1]) if False else (600, a[1])], net="TBD")
        c.poly([(760, b[1]), b], net="TBD")
        c.text(605, a[1] + 4, "TBD — not in source", 10.5, fill=C['warnline'])
    # unused pins
    for p in ("5", "2", "3", "9"):
        x, y = r[p]; c.nc(x - 6, y)
    c.text(770, r["5"][1] - 6, "not used", 10, "end", fill=C['grey']); c.text(770, r["2"][1] - 6, "not used (AT&K0)", 10, "end", fill=C['grey'])
    c.text(770, r["3"][1] - 6, "not used (AT&K0)", 10, "end", fill=C['grey']); c.text(770, r["9"][1] - 6, "not used (5 V path)", 10, "end", fill=C['grey'])
    c.note(120, 640, ["Signal names are from the MODEM's point of view: TXD (pin 6) is an INPUT, RXD (pin 1) an OUTPUT.",
                      "Connect Teensy TX2 (pin 8) → RockBLOCK pin 6; Teensy RX2 (pin 7) ← RockBLOCK pin 1. RockBLOCK 5 V In: 4.5–5.4 V, ≤ 450 mA.",
                      "Serial2 @ 19 200 Bd 8N1; Iridium commands end with CR (\\r). Firmware: Listings G.9–G.10.",
                      "Cable: through radome-base and aft-cap potted penetrators (Fig. 3.6, 3.7); cores MH-EVR-18."], size=10.6, w=640)
    c.legend(820, 600, [("net", "TX", "UART Teensy → modem"), ("net", "RX", "UART modem → Teensy"), ("net", "V5", "+5 V"), ("net", "GND", "GND"), ("net", "TBD", "TBD — not specified")], cols=2, colw=200)
    return c

# ---------------------------------------------------------------- 10.5
@fig("10.5", "satcom_hw_interconnection", "SATCOM and VBE hardware interconnection (SATCOM HB Diagrams 1 and 5, reconciled with the selected Pixhawk / ArduSub configuration)", land=True)
def f():
    c = Canvas(1300, 860)
    c.frame("SATCOM / VBE ELECTRICAL ARCHITECTURE AND HARDWARE INTERCONNECTION (system level)", sheet="Sheet 1 of 1", fig="Figure 10.5")
    # power column
    c.status_box(40, 80, 220, 60, "BT1 4S pack", "chemistry / capacity TBD (MH-EVR-07)", tsize=13, bsize=10.5)
    c.status_box(40, 170, 220, 60, "BMS (custom / 4S ≥ 60 A)", "battery % → Teensy: I²C TBD", status="tbd", tsize=12.5, bsize=10.5)
    c.status_box(40, 260, 220, 70, "Power distribution", "SW1 · F1 · PM02 V3 · PDB (Fig. 5.1)\nkill switch · fused branches", tsize=12.5, bsize=10.5)
    c.status_box(40, 370, 220, 60, "+5V_LOGIC buck", "Teensy VIN + RockBLOCK 5 V\n≥ 450 mA + Teensy + margin", tsize=12.5, bsize=10.5)
    c.status_box(40, 470, 220, 60, "V_ACT actuator rail", "fused (F3), voltage TBD", status="tbd", tsize=12.5, bsize=10.5)
    for y1, y2 in ((140, 170), (230, 260), (330, 370)):
        c.arrow([(150, y1), (150, y2)], net="VBAT")
    c.arrow([(260, 300), (290, 300), (290, 500), (260, 500)], net="VACT")
    # Teensy
    tb = c.box(470, 200, 300, 330, "U20 Teensy 4.1", None, title_top=True, tsize=15)
    rows = ["Serial2 TX2 pin 8 / RX2 pin 7 → RockBLOCK", "pin 4 → Q1 gate (pump driver)", "pin 5 → Q2 gate (solenoid driver)",
            "micro-ROS ↔ Jetson (USB / UDP)", "depth for FSM: source TBD (MH-EVR-06)", "BMS SOC: I²C pins TBD (MH-EVR-08)",
            "conductivity probe: GPIO/ADC TBD", "OnOff (RockBLOCK pin 7): TBD", "thruster-neutral command: TBD (MH-EVR-02)"]
    for i, r_ in enumerate(rows):
        c.text(484, 252 + i * 29, "▪ " + r_, 11.5, fill=C['warnline'] if "TBD" in r_ else C['ink'])
    c.arrow([(260, 400), (470, 400)], net="V5", label="VIN 5 V", lpos=(370, 392))
    c.arrow([(260, 200), (380, 200), (380, 480), (470, 480)], net="TBD", label="battery %", lpos=(330, 192))
    # RockBLOCK
    c.status_box(940, 80, 300, 80, "U23 RockBLOCK 9603", "in GRP radome on fixed mast\n5 V ≤ 450 mA · 19 200 Bd", tsize=13, bsize=10.5)
    c.arrow([(770, 230), (870, 230), (870, 110), (940, 110)], net="TX", label="TX2 → TXD(6)", lpos=(870, 175))
    c.arrow([(940, 140), (900, 140), (900, 250), (770, 250)], net="RX", label="RXD(1) → RX2", lpos=(960, 200), lanchor="start")
    c.arrow([(260, 380), (420, 380), (420, 60), (1090, 60), (1090, 80)], net="V5", arrow="end")
    c.text(700, 54, "+5 V to RockBLOCK pin 8 via aft-cap penetrator (C5 470 µF + FB1 at module, Fig. 5.4)", 10.5, "middle", fill=C['v5'])
    # drivers
    c.status_box(470, 590, 140, 60, "Q1 pump driver", "low-side MOSFET\n(Fig. 11.2)", tsize=12, bsize=10.5)
    c.status_box(630, 590, 140, 60, "Q2 valve driver", "low-side MOSFET\n(Fig. 11.3)", tsize=12, bsize=10.5)
    c.arrow([(540, 530), (540, 590)], net="SIG", label="pin 4", lpos=(560, 560))
    c.arrow([(700, 530), (700, 590)], net="SIG", label="pin 5", lpos=(720, 560))
    c.status_box(470, 700, 140, 50, "MP1 micro-gear pump", "oil → bladder", status="tbd", tsize=11.5, bsize=10.5)
    c.status_box(630, 700, 140, 50, "L1 solenoid valve", "bladder → reservoir", status="tbd", tsize=11.5, bsize=10.5)
    c.arrow([(540, 650), (540, 700)], net="VACT"); c.arrow([(700, 650), (700, 700)], net="VACT")
    c.arrow([(290, 500), (330, 500), (330, 620), (470, 620)], net="VACT", arrow="none")
    c.text(340, 640, "V_ACT", 10.5, fill=C['vbat'])
    # Jetson & Pixhawk
    c.status_box(940, 250, 300, 80, "U10 Jetson Orin Nano (ROS 2)", "YOLOv8 threat flag · mission state\nmicro-ROS agent", tsize=12.5, bsize=10.5)
    c.arrow([(940, 300), (770, 300)], net="DATA", arrow="both", label="micro-ROS (XRCE-DDS)", lpos=(855, 292))
    c.status_box(940, 380, 300, 80, "U1 Pixhawk 6C / ArduSub", "6 × ESC / T200 · Bar30 (I²C bus 2)", tsize=12.5, bsize=10.5)
    c.arrow([(940, 420), (770, 420)], net="TBD", arrow="both", label="link not specified (MH-EVR-02)", lpos=(855, 412))
    c.status_box(940, 500, 300, 60, "Conductivity probe (radome base)", "2 s continuous dry before keying", status="tbd", tsize=12, bsize=10.5)
    c.arrow([(940, 530), (770, 510)], net="TBD", label="interface TBD", lpos=(855, 512))
    c.status_box(940, 590, 300, 60, "GNSS receiver + patch (radome)", "surface fix for payload lat/lon", status="tbd", tsize=12, bsize=10.5)
    c.arrow([(940, 620), (900, 620), (900, 545), (770, 545)], net="TBD", label="UART host TBD (MH-EVR-19)", lpos=(1000, 672))
    c.legend(40, 690, [("net", "VBAT", "VBAT"), ("net", "VACT", "V_ACT (actuator)"), ("net", "V5", "+5 V"), ("net", "TX", "UART TX"), ("net", "RX", "UART RX"),
                       ("net", "DATA", "data link"), ("net", "SIG", "logic control"), ("net", "TBD", "not specified")], cols=2, colw=180)
    return c

# ---------------------------------------------------------------- 10.6
@fig("10.3", "mast_surfaced_attitude", "Topology B surfacing mast in the surfaced attitude: radome clearance ≥ 300 mm above the nominal waterline, mast attachment to the fairing frame and feedline route to the aft end-cap penetrator")
def f():
    c = Canvas(900, 560)
    c.rect(20, 330, 860, 210, fill=C['water'], stroke="none")
    c.path("M20,330 Q120,300 220,330 T420,330 T620,330 T820,330 L880,330", stroke="#1565c0", sw=1.6)
    c.line(20, 330, 880, 330, stroke="#1565c0", sw=1, dash="6,4"); c.text(872, 346, "waterline", 10.5, "end", fill="#1565c0")
    c.text(870, 530, "rated sea state 3: Hs ≤ ~1.25 m", 10.5, "end", fill="#1565c0")
    # fairing + hull
    c.path("M150,360 Q150,300 260,296 L640,296 Q760,300 800,350 Q760,400 640,404 L260,404 Q150,400 150,360 z", fill="#ffffff", stroke=C['navy'], sw=1.6)
    c.rect(300, 318, 320, 64, fill=C['fill'], stroke=C['navy'], sw=1.4); c.text(460, 356, "pressure hull (Al 6061-T6)", 11, "middle")
    c.rect(612, 316, 18, 68, fill=C['lgrey'], stroke=C['navy']); c.text(640, 396, "aft end-cap", 10, fill=C['grey'])
    # mast
    c.rect(540, 120, 16, 176, fill=C['lgrey'], stroke=C['navy'], sw=1.4)
    c.rect(522, 286, 52, 12, fill=C['vlgrey'], stroke=C['navy'])
    c.text(515, 282, "mast base plate → fairing frame (cantilever)", 10.5, "end", fill=C['ink'])
    c.rect(532, 110, 32, 12, fill="#ffffff", stroke=C['grey']); c.text(574, 120, "nylon collar", 10.5)
    c.path("M512,110 L512,80 Q512,46 548,46 Q584,46 584,80 L584,110 z", fill="#fff4e5", stroke=C['expline'], sw=2)
    c.text(596, 66, "GRP radome (dry, sealed)", 11, weight="bold", fill=C['expline']); c.text(596, 82, "RockBLOCK 9603 + GNSS patch", 10.5)
    c.circle(520, 114, 3, fill=C['sda']); c.circle(576, 114, 3, fill=C['sda']); c.text(470, 140, "probe", 10.5, "end", fill=C['sda'])
    # clearance dims
    c.line(470, 110, 470, 330, stroke=C['okline'], sw=1.4, arrow="both"); c.text(462, 230, "≥ 300 mm", 12, "end", "bold", C['okline'])
    c.text(462, 246, "radome base above WL", 10.5, "end", fill=C['okline'])
    # feedline
    c.poly([(548, 122), (548, 290), (600, 290), (600, 330), (612, 340)], stroke=C['tx'], sw=1.4, dash="6,3")
    for i, t_ in enumerate(["Feedline: radome → down mast → potted penetrator at aft end-cap → UART header (§5.6, Fig. 3.6).",
                            "Mast slam check: 50 kPa over the radome projected area; hard-anodised 6061, no RF through the mast.",
                            "Keying gate: conductivity probe dry ≥ 2 s continuous (master §7.4.2); depth cannot tell wave from air.",
                            "Mast height is set by wave clearance; heavy weather is handled by retries, not a taller mast."]):
        c.text(30, 440 + i * 18, t_, 10.8)
    c.note(20, 20, ["Geometry not to scale.", "Radome ID 45 mm (master) vs RockBLOCK 45×45 mm:", "resize ≥ ~70 mm — MH-EVR-17"], size=10.5, w=330)
    return c

# ---------------------------------------------------------------- 10.7
@fig("10.6", "sbd_handshake_sequence", "RockBLOCK 9603 message-handling sequence: non-blocking AT / +SBDWB / +SBDIX handshake, satellite session, webhook delivery and dashboard broadcast")
def f():
    c = Canvas(900, 720)
    act = [("T", "Teensy 4.1\nsat_update()", 72), ("R", "RockBLOCK\n9603", 222), ("I", "Iridium\nconstellation", 382), ("G", "Ground Control\ngateway", 542), ("B", "FastAPI\nbackend", 698), ("D", "Dashboard\n(/ws)", 834)]
    for k, lab, x in act:
        c.box(x - 62, 20, 124, 44, lab, None, tsize=11)
        c.line(x, 64, x, 640, stroke=C['grey'], sw=1, dash="5,4")
    X = {k: x for k, _, x in act}
    y = 92
    def m(a, b, lab, kind="solid"):
        nonlocal y
        col = dict(solid=C['tx'], ret=C['rx'], rf=C['rf'], ok=C['okline'], warn=C['warnline'], http=C['navy'])[kind]
        d = {"ret": "6,4", "rf": "2,3"}.get(kind)
        c.line(X[a], y, X[b], y, stroke=col, sw=1.5, dash=d, arrow="end")
        c.text((X[a] + X[b]) / 2, y - 5, lab, 10.5, "middle", fill=col)
        y += 28
    def band(t):
        nonlocal y
        c.rect(20, y - 15, 860, 20, fill="#f3f4f6", stroke="none"); c.text(26, y, t, 10.5, weight="bold", fill=C['navy']); y += 26
    band("SAT_SEND_AT / SAT_SEND_K0 — 2 s command timeout each")
    m("T", "R", "AT\\r"); m("R", "T", "OK", "ret"); m("T", "R", "AT&K0\\r"); m("R", "T", "OK", "ret")
    band("SAT_SEND_WB → SAT_SEND_DATA")
    m("T", "R", "AT+SBDWB=8\\r"); m("R", "T", "READY", "ret"); m("T", "R", "8 bytes + checksum (sum, high byte first)"); m("R", "T", "0 ok · 1 timeout · 2 cksum · 3 size", "ret")
    band("SAT_SEND_IX — 90 s session timeout; retry every 20 s, max 5 attempts (Listing G.9 constants, TBD by mission)")
    m("T", "R", "AT+SBDIX\\r"); m("R", "I", "MO burst (L-band)", "rf"); m("I", "G", "store-and-forward", "rf")
    m("R", "T", "+SBDIX: MO,MOMSN,MT,MTMSN,len,queued", "ret")
    band("Delivery to the backend (Ground Control webhook)")
    m("G", "B", "HTTP POST (form or JSON): imei, momsn, data=hex", "http"); m("B", "G", "HTTP 200 within 3 s (else retry 1 min, doubling)", "ok")
    m("B", "D", "WebSocket JSON broadcast", "http")
    c.note(30, y + 4, ["MO status 0–2 = transferred; the firmware accepts 0–4 as done (Listing G.9) — VERIFY against the Iridium AT",
                       "reference. MO status confirms only that the message left the vehicle; it is NOT the application acknowledgement",
                       "(§10.8, §12.5). Do not close and reopen a session to look for the ACK: read 'MT queued' in the same +SBDIX."], size=10.5, w=840)
    return c

# ---------------------------------------------------------------- 10.8
@fig("10.7", "satcom_ack_sequence", "SATCOM message sequence from failsafe trigger to dive release (master §7.4.4): constellation delivery status versus application-level acknowledgement — v2 contract, SPECIFIED, not implemented in v1")
def f():
    c = Canvas(900, 640)
    act = [("V", "AUSS Teensy\nfailsafe FSM", 90), ("M", "RockBLOCK\n9603", 250), ("I", "Iridium +\nGround Control", 430), ("B", "Backend\ningest + ACK svc", 620), ("O", "Duty operator\n(paged)", 810)]
    for k, lab, x in act:
        c.box(x - 72, 20, 144, 44, lab, None, tsize=11)
        c.line(x, 64, x, 520, stroke=C['grey'], sw=1, dash="5,4")
    X = {k: x for k, _, x in act}
    y = 92
    def m(a, b, lab, col=C['navy'], d=None):
        nonlocal y
        if a == b:
            c.poly([(X[a], y - 6), (X[a] + 34, y - 6), (X[a] + 34, y + 8), (X[a] + 4, y + 8)], stroke=col, sw=1.4, arrow="end")
            c.text(X[a] + 40, y + 5, lab, 10.5, fill=col)
        else:
            c.line(X[a], y, X[b], y, stroke=col, sw=1.5, dash=d, arrow="end")
            c.text((X[a] + X[b]) / 2, y - 5, lab, 10.5, "middle", fill=col)
        y += 30
    m("V", "V", "SOC ≤ 20 % latched → LOW_BATT_ASCENT (VBE)")
    m("V", "V", "surface; probe dry 2 s; GNSS fix (fix gated)")
    m("V", "M", "MO alert: seq, pos, SOC, dock_id, attempt, CRC")
    m("M", "I", "MO burst", C['rf'], "2,3")
    m("M", "V", "+SBDIX MO 0–2 = DELIVERY STATUS only", C['grey'], "6,4")
    m("I", "B", "HTTP POST (mTLS); persist raw first", C['navy'])
    m("B", "B", "validate; idempotent")
    m("B", "O", "page operator in parallel (not in loop)", C['expline'], "6,4")
    m("B", "I", "MT ACK 0x81: vehicle_id, seq echo, disposition, CRC, HMAC", C['okline'])
    m("I", "M", "MT queued", C['rf'], "2,3")
    m("V", "M", "next +SBDIX (≤ 120 s retry, ≤ 6 attempts)")
    m("M", "V", "MT retrieved in the same session", C['okline'], "6,4")
    m("V", "V", "accept only if CRC ✓, vehicle_id ✓, seq = outstanding")
    m("V", "V", "0x00 / 0x01 → DOCK_TRANSIT · 0x02 → hold on surface", C['okline'])
    c.rect(30, y + 2, 840, 88, fill=C['warn'], stroke=C['warnline'], rx=4)
    c.text(42, y + 22, "ENGINEERING VALIDATION REQUIRED — MH-EVR-13 / MH-EVR-14 / MH-EVR-15", 11, weight="bold", fill=C['warnline'])
    c.text(42, y + 40, "This is the master §7.4.4 / §9.3 contract (payload v2). The SATCOM HB firmware (v1) transmits the 8-byte payload,", 10.5)
    c.text(42, y + 56, "does not read MT messages and dives after MO success. Neither the v2 alert, the MT parser nor the ACK service is", 10.5)
    c.text(42, y + 72, "implemented. Timeout path (master): 6 attempts × 120 s = 12 min → ACK_TIMEOUT → dock transit.", 10.5)
    return c

# ---------------------------------------------------------------- 10.9
@fig("10.9", "lcc_lcc_wpt", "LCC-LCC resonant compensation network for docking wireless power transfer (85 kHz, master §7.3): topology only — component values not specified in the source", land=True)
def f():
    c = Canvas(1300, 620)
    c.frame("DOCK WIRELESS POWER TRANSFER — LCC-LCC COMPENSATION (topology schematic)", sheet="Sheet 1 of 1", fig="Figure 10.9")
    yT, yB = 200, 440
    c.status_box(50, 250, 150, 140, "Dock HF inverter", "full-bridge MOSFETs\n85 kHz\nDC supply TBD", tsize=12.5, bsize=10.5)
    c.poly([(200, yT + 80), (240, yT + 80), (240, yT)], net="SIG"); c.poly([(200, yB - 80), (240, yB - 80), (240, yB)], net="SIG")
    S.inductor(c, 240, yT, "h", 90, "Lf1", "TBD")
    c.poly([(330, yT), (420, yT)], net="SIG"); c.dot(370, yT)
    S.capacitor(c, 370, yT, "v", yB - yT, "Cf1", "TBD")
    S.capacitor(c, 420, yT, "h", 70, "C1", "TBD")
    c.poly([(490, yT), (540, yT)], net="SIG"); c.poly([(240, yB), (540, yB)], net="SIG"); c.dot(370, yB)
    S.inductor(c, 540, yT, "v", yB - yT, None, None, n=6, core=False); c.text(528, 316, "L1", 12, "end", "bold")
    c.text(520, 470, "dock coil", 10.5, "end", fill=C['grey'])
    S.inductor(c, 720, yT, "v", yB - yT, None, None, n=6); c.text(736, 316, "L2", 12, weight="bold")
    c.text(740, 470, "L2 (vehicle coil, OUTSIDE Al hull)", 10.5, fill=C['grey'])
    c.text(630, 320, "M", 16, "middle", "bold"); c.line(600, 280, 660, 280, stroke=C['grey'], sw=1, arrow="both"); c.line(600, 360, 660, 360, stroke=C['grey'], sw=1, arrow="both")
    c.text(630, 400, "seawater gap", 10.5, "middle", fill="#1565c0")
    c.poly([(720, yT), (770, yT)], net="SIG"); S.capacitor(c, 770, yT, "h", 70, "C2", "TBD")
    c.poly([(840, yT), (930, yT)], net="SIG"); c.dot(890, yT)
    S.capacitor(c, 890, yT, "v", yB - yT, "Cf2", "TBD")
    S.inductor(c, 930, yT, "h", 90, "Lf2", "TBD")
    c.poly([(720, yB), (1060, yB)], net="SIG"); c.dot(890, yB)
    c.poly([(1020, yT), (1060, yT), (1060, yT + 50)], net="SIG"); c.poly([(1060, yB), (1060, yB - 50)], net="SIG")
    c.status_box(1060, 250, 180, 140, "Rectifier + CC/CV", "SiC Schottky bridge,\nfilter, charge stage\n→ BMS / 4S pack (BOM L)", tsize=12, bsize=10.5)
    c.rect(560, 170, 140, 300, fill="none", stroke="#1565c0", sw=1, dash="3,3")
    c.note(50, 500, ["Master §7.3: Faraday induction at ~85 kHz; LCC-LCC network keeps efficiency high (often > 85 % in seawater per master) under misalignment — not measured for AUSS.",
                     "Docking/WPT hardware is DEFERRED in the BOM (category L). Coil L2 must sit outside the aluminium hull (Al shields 85 kHz fields; BOM item 132).",
                     "All L, C values, inverter rating and coil geometry: TBD — no value is drawn that the sources do not give."], size=10.5, w=1180)
    return c

if __name__ == "__main__":
    render()
