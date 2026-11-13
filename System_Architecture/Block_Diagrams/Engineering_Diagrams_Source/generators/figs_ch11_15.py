from figreg import *
from svgkit import vwire, hwire, sgnd
import flowkit as FK

def driver(c, fignum, title, pin, q, rg, rpd, dfly, load_ref, load_kind, load_txt):
    c.frame(title, sheet="Sheet 1 of 1", fig=fignum)
    # rail
    c.offsheet(30, 120, "V_ACT (Fig. 5.5)", "right", C['vbat'], 10.5); c.poly([(149, 120), (230, 120)], net="VACT")
    S.fuse(c, 230, 120, "h", 60, "F3", "TBD A")
    c.poly([(290, 120), (520, 120)], net="VACT"); c.dot(470, 120)
    # load + flyback
    if load_kind == "motor":
        c.poly([(470, 120), (470, 170)], net="VACT"); S.motor(c, 470, 192, 22, None, None, "M")
        c.poly([(470, 214), (470, 280)], net="SIG"); c.text(440, 186, load_ref, 12, "end", "bold"); c.text(440, 202, load_txt, 10.5, "end", fill=C['grey'])
    else:
        c.poly([(470, 120), (470, 150)], net="VACT"); S.inductor(c, 470, 150, "v", 80, None, None, n=5, core=True)
        c.poly([(470, 230), (470, 280)], net="SIG"); c.text(440, 186, load_ref, 12, "end", "bold"); c.text(440, 202, load_txt, 10.5, "end", fill=C['grey'])
    c.poly([(520, 120), (580, 120), (580, 150)], net="VACT")
    S.diode(c, 580, 150, "v_up", 90, dfly, "flyback (TBD)")
    c.poly([(580, 240), (580, 280), (470, 280)], net="SIG"); c.dot(470, 280)
    c.text(600, 112, "D: cathode → +V_ACT", 10, fill=C['grey'])
    # MOSFET
    c.poly([(470, 280), (470, 316)], net="SIG")
    m = S.nmos(c, 458, 350, q, "logic-level N-MOSFET\nV_GS(th) ≪ 3.3 V (TBD)")
    # gate network
    c.poly([m['G'], (380, m['G'][1])], net="SIG"); c.dot(380, m['G'][1])
    S.resistor(c, 290, m['G'][1], "h", 90, rg, "TBD Ω")
    c.poly([(380, m['G'][1]), (380, 400)], net="SIG"); S.resistor(c, 380, 400, "v", 60, rpd, "pull-down TBD")
    c.poly([(380, 460), (380, 500)], net="GND"); c.poly([(470, 384), (470, 500)], net="GND")
    c.poly([(150, 500), (600, 500)], net="GND"); c.dot(380, 500); c.dot(470, 500)
    c.gnd(600, 500); c.text(615, 516, "PGND → star point (Fig. 4.3)", 10.5, fill=C['grey'])
    # Teensy
    t = S.ic(c, 60, 300, 150, 150, ref="U20", name="Teensy 4.1", sub="3.3 V GPIO · ≤ 4 mA rec.", right=[(pin, f"pin {pin}"), ("G", "GND")], pitch=60, stub=0)
    c.poly([t[str(pin)], (290, t[str(pin)][1])], net="SIG")
    c.poly([t["G"], (230, t["G"][1]), (230, 500)], net="GND"); c.dot(230, 500)
    c.text(215, t[str(pin)][1] - 6, "", 10)
    c.legend(40, 545, [("net", "VACT", "V_ACT actuator rail (voltage TBD)"), ("net", "SIG", "switched / logic node"), ("net", "GND", "PGND / logic return")], cols=1, colw=290)

@fig("11.2", "vbe_pump_driver", "Teensy 4.1 VBE pump-driver circuit (SATCOM HB Diagram 3, stage 1): low-side logic-level MOSFET Q1 switching micro-gear pump MP1 from pin 4", land=False)
def f():
    c = Canvas(900, 700)
    driver(c, "Figure 11.2", "VBE PUMP DRIVER — TEENSY 4.1 PIN 4 → Q1 → MP1", 4, "Q1", "R1", "R2", "D1", "MP1 micro-gear pump", "motor", "voltage / current TBD")
    c.note(370, 535, ["Designators: SATCOM HB 'F1' and 'M1' are renamed F3 and MP1",
                      "here to avoid clashing with the ArduSub main fuse F1 and thruster M1.",
                      "One low-side switch runs the pump in ONE direction only. A reversible",
                      "(pumped-return) pump needs an H-bridge and a direction signal",
                      "(SAT-EVR-07; BOM item 48 lists an H-bridge as an option).",
                      "Never drive the pump directly from a GPIO pin (SAT-EVR-09).",
                      "All values (F3, R1, R2, D1, Q1) from pump datasheet — TBD."], size=10.8, w=520)
    return c

@fig("11.3", "vbe_solenoid_driver", "Teensy 4.1 VBE solenoid-driver circuit (SATCOM HB Diagram 3, stage 2): low-side logic-level MOSFET Q2 switching return valve L1 from pin 5", land=False)
def f():
    c = Canvas(900, 700)
    driver(c, "Figure 11.3", "VBE SOLENOID DRIVER — TEENSY 4.1 PIN 5 → Q2 → L1", 5, "Q2", "R3", "R4", "D2", "L1 solenoid valve", "coil", "NC preferred · coil TBD")
    c.note(370, 535, ["Normally-closed (NC) valve holds the bladder state on power loss;",
                      "a normally-open valve would collapse the bladder (vehicle sinks).",
                      "NC vs NO is a safety decision — TBD (SATCOM HB §6.3).",
                      "Valve rating ≥ 15 bar (BOM item 42, model to verify).",
                      "Passive oil return may not work at the surface: P_ext ≈ P_res",
                      "(SAT-EVR-08, Critical) — bench-test return at Z ≈ 0.",
                      "All values (F3, R3, R4, D2, Q2) from valve datasheet — TBD."], size=10.8, w=520)
    return c

@fig("11.1", "vbe_working_cycle", "VBE hydraulic working cycle (SATCOM HB Fig. 6): stages 1–7 from neutral, pumping and ascent to valve opening, oil return and restored buoyancy")
def f():
    c = Canvas(900, 520)
    st = [("1 Neutral (patrol)", "pump OFF · valve CLOSED\nbladder empty", "ok"), ("2 Pumping", "pin 4 HIGH → Q1 → MP1\noil: reservoir → bladder", "ok"),
          ("3 Bladder expanded", "displaced volume +ΔV\nmass unchanged", "ok"), ("4 Ascent", "ΔB = ρ_sw g ΔV > 0\n(Eq. 11.1)", "ok"),
          ("5 Valve opens", "pin 5 HIGH → Q2 → L1\n(at surface, after TX)", "ok"), ("6 Oil returns", "needs P_ext > P_res\n(SAT-EVR-08: may stall at Z≈0)", "warn"),
          ("7 Restored", "valve CLOSED at patrol depth\n(5 m in source)", "ok")]
    pos = [(40, 40), (330, 40), (620, 40), (620, 200), (620, 360), (330, 360), (40, 360)]
    for (t, b, s_), (x, y) in zip(st, pos):
        c.status_box(x, y, 240, 90, t, b, status=s_, tsize=12.5, bsize=10.5)
    arr = [((280, 85), (330, 85)), ((570, 85), (620, 85)), ((740, 130), (740, 200)), ((740, 290), (740, 360)), ((620, 405), (570, 405)), ((330, 405), (280, 405))]
    for a, b in arr:
        c.arrow([a, b], net="HYD")
    c.arrow([(160, 360), (160, 130)], net="HYD", label="cycle repeats", lpos=(160, 250))
    c.note(320, 165, ["Eq. 11.2: P_ext(Z) = P_atm + ρ_sw g Z;", "Δp_pump ≥ P_ext − P_res + losses", "Eq. 11.3: P_hyd = Δp·Q; t_fill = ΔV/Q",
                      "Example (illustrative): Z = 5 m → ≈ 50 kPa;", "ΔV = 0.5 L → ΔB ≈ 5.0 N", "BOM: reservoir / bladder ≥ 0.8–1.0 L (VERIFY)"], size=10.8, w=270)
    c.text(450, 500, "Hydraulic lines thick teal; numbered stages follow the SATCOM HB description (§6.1).", 10.5, "middle", fill=C['grey'])
    return c

@fig("11.5", "surfacing_fsm", "Autonomous surfacing finite-state machine (Listing G.10, validation candidate): source transitions solid, recommended timeouts and fault paths dashed")
def f():
    c = Canvas(900, 640)
    P = FK.state(c, 340, 30, 220, 80, "STATE_PATROL", "pump OFF · valve OFF\nthrusters_enabled = true")
    A = FK.state(c, 620, 170, 240, 80, "STATE_ASCENT", "pin 4 HIGH (pump)\nthrusters neutral")
    L = FK.state(c, 620, 330, 240, 80, "STATE_SURFACE_LOCK", "pump OFF · wait 5 s\n(stabilise upright)")
    T = FK.state(c, 340, 470, 220, 80, "STATE_TRANSMIT", "sat_update() — non-blocking\nAT/SBDWB/SBDIX job")
    D = FK.state(c, 40, 330, 240, 80, "STATE_DIVE", "pin 5 HIGH (valve open)")
    Fs = FK.state(c, 40, 170, 240, 80, "STATE_FAULT", "actuators OFF, thrusters\nneutral; recovery TBD", kind="warn")
    c.arrow([(560, 70), (740, 70), (740, 170)], net="DATA", label="threat OR (battery ≤ 20 % AND not latched)\n→ pack payload, latch", lpos=(680, 52), lsize=10.5)
    c.arrow([(740, 250), (740, 330)], net="DATA", label="depth ≤ 0.2 m for 1 s", lpos=(800, 294), lsize=10.5)
    c.arrow([(740, 410), (740, 510), (560, 510)], net="DATA", label="5 s elapsed → sat_start()", lpos=(700, 530), lsize=10.5)
    c.arrow([(340, 510), (160, 510), (160, 410)], net="DATA", label="SAT_DONE (MO 0–4)", lpos=(250, 530), lsize=10.5)
    c.arrow([(340, 490), (250, 450), (250, 410)], net="TBD", label="SAT_FAILED → DIVE\n(policy TBD)", lpos=(330, 440), lsize=10)
    c.arrow([(40, 370), (22, 370), (22, 70), (340, 70)], net="DATA", label="depth ≥ 5 m → valve CLOSED, reset_threat_flag()", lpos=(180, 62), lsize=10.5)
    c.arrow([(620, 200), (280, 200)], net="TBD", stroke=C['warnline'], label="ASCENT_TIMEOUT 120 s (TBD)", lpos=(450, 192), lsize=10.5, lfill=C['warnline'])
    c.arrow([(160, 330), (160, 250)], net="TBD", stroke=C['warnline'], label="DIVE_TIMEOUT 120 s", lpos=(95, 295), lsize=10.5, lfill=C['warnline'])
    c.note(380, 250, ["Source (Listing G.6) has 5 states and no", "error paths; delay(2000) in TRANSMIT", "(SAT-EVR-15) and no battery latch", "(SAT-EVR-12). Recommended FSM:", "Listing G.10 — NOT hardware-tested."], size=10.5, w=220)
    c.note(40, 575, ["Low-battery behaviour differs from §11.5 (master §4.7, ACK-gated docking) — MH-EVR-14. Thruster neutral on surface needs a Teensy→Pixhawk path — MH-EVR-02."], size=10.5, w=820)
    return c

@fig("11.4", "lowbatt_failsafe_fsm", "Low-battery failsafe state machine (master §4.7, normative): acknowledgement gate between AWAIT_ACK and DOCK_TRANSIT and the bounded ACK_TIMEOUT bypass")
def f():
    c = Canvas(900, 640)
    N = FK.state(c, 330, 25, 240, 70, "NOMINAL", "mission under Jetson commands")
    A = FK.state(c, 330, 140, 240, 70, "LOW_BATT_ASCENT", "VBE positive buoyancy; attitude only")
    T = FK.state(c, 330, 255, 240, 70, "SATCOM_TX", "MO low-battery alert (§12.4)")
    W = FK.state(c, 330, 370, 240, 70, "AWAIT_ACK", "station-keep; retry every 120 s")
    D = FK.state(c, 330, 500, 240, 70, "DOCK_TRANSIT", "submerge → dock; WPT approach", kind="green")
    Ch = FK.state(c, 640, 500, 220, 70, "CHARGING", "WPT; report acoustically", kind="green")
    H = FK.state(c, 40, 370, 220, 70, "HOLD ON SURFACE", "disposition 0x02 (recovery)", kind="exp")
    c.arrow([(450, 95), (450, 140)], net="DATA", label="SOC ≤ 20 % — LATCHED (non-recoverable)", lpos=(600, 122), lanchor="start", lsize=10.5)
    c.arrow([(450, 210), (450, 255)], net="DATA", label="surfaced + probe dry 2 s + GNSS fix", lpos=(600, 237), lanchor="start", lsize=10.5)
    c.arrow([(450, 325), (450, 370)], net="DATA", label="modem: burst handed to constellation", lpos=(600, 352), lanchor="start", lsize=10.5)
    c.arrow([(450, 440), (450, 500)], net="DATA", stroke=C['okline'], label="valid ACK 0x00 / 0x01", lpos=(440, 475), lanchor="end", lsize=10.5, lfill=C['okline'])
    c.arrow([(570, 395), (640, 395), (640, 420), (570, 420)], net="DATA", label="no ACK: retransmit (attempt ≤ 6)", lpos=(650, 412), lanchor="start", lsize=10.5)
    c.arrow([(540, 440), (540, 500)], net="TBD", stroke=C['warnline'], label="6 × 120 s = 12 min\n→ ACK_TIMEOUT (logged)", lpos=(550, 466), lanchor="start", lsize=10.5, lfill=C['warnline'])
    c.arrow([(330, 405), (260, 405)], net="DATA", label="0x02", lpos=(295, 397), lsize=10.5)
    c.arrow([(570, 535), (640, 535)], net="DATA", label="aligned + charge current", lpos=(605, 590), lsize=10.5)
    c.note(40, 140, ["Rules (master §4.7):", "• stale / malformed ACK discarded", "• modem status is NOT the ACK", "• ACK generated by backend,", "  never by a human (§12.5)",
                     "• state published to Jetson", "  and in the acoustic frame", "Implementation status:", "NOT IMPLEMENTED in SATCOM HB", "firmware — MH-EVR-13/14"], size=10.5, w=250)
    c.text(450, 625, "BATT_FAILSAFE_PCT 20 · ACK_RETRY_INTERVAL 120000 ms · ACK_MAX_ATTEMPTS 6 (Listing G.3)", 10.5, "middle", fill=C['grey'])
    return c

@fig("11.6", "surfacing_sequence_timeline", "Surfacing sequence timeline (illustrative, not to scale): depth, actuator states and SBD activity through PATROL → ASCENT → SURFACE_LOCK → TRANSMIT → DIVE")
def f():
    c = Canvas(900, 470)
    x0, x1, y0, y1 = 110, 860, 60, 230
    c.line(x0, y0, x0, y1 + 10, stroke=C['ink'], sw=1.2); c.line(x0, y0, x1, y0, stroke=C['grey'], sw=1, dash="4,3")
    c.text(x0 - 8, y0 + 4, "0 m", 10.5, "end"); c.text(x0 - 8, 204, "5 m", 10.5, "end"); c.text(30, 140, "depth", 11, rot=-90, anchor="middle")
    xs = [x0, 210, 380, 450, 680, 860]
    pts = [(x0, 200), (210, 200), (380, 62), (450, 62), (680, 62), (860, 200)]
    c.poly(pts, stroke=C['navy'], sw=2.4)
    names = ["PATROL", "ASCENT", "SURFACE_LOCK", "TRANSMIT", "DIVE"]
    for i, n in enumerate(names):
        c.line(xs[i + 1], y0 - 10, xs[i + 1], 420, stroke=C['lgrey'], sw=1, dash="3,3")
        c.text((xs[i] + xs[i + 1]) / 2, y0 - 18, n, 11, "middle", "bold", C['navy'])
    lanes = [("Pump (pin 4)", [(210, 380)], C['hyd']), ("Valve (pin 5)", [(680, 860)], C['hyd']), ("Thrusters", [(x0, 210)], C['pwm']),
             ("RockBLOCK SBD", [(450, 680)], C['rf']), ("Probe dry ≥ 2 s", [(400, 680)], C['sda'])]
    for i, (lab, segs, col) in enumerate(lanes):
        y = 270 + i * 30
        c.text(x0 - 8, y + 4, lab, 10.5, "end"); c.line(x0, y, x1, y, stroke=C['lgrey'], sw=1)
        for a, b in segs:
            c.rect(a, y - 8, b - a, 16, fill=col, stroke=col, opacity=0.35)
    c.text(295, 430, "pump until depth ≤ 0.2 m (1 s debounce)", 10, "middle"); c.text(415, 445, "5 s", 10, "middle")
    c.text(565, 430, "+SBDIX session(s): 20 s … minutes", 10, "middle"); c.text(770, 430, "valve open until 5 m", 10, "middle")
    c.text(450, 462, "Thrusters forced neutral (1500 µs) outside PATROL — mechanism TBD (MH-EVR-02). Durations except 5 s are not specified.", 10.5, "middle", fill=C['warnline'])
    return c

# ================================================================= CH 12
@fig("12.1", "backend_architecture", "Cloud backend and Mission Control Dashboard architecture: ingestion endpoints, decoding, persistence, WebSocket broadcast, acknowledgement service, alerting, replay and security boundaries", land=True)
def f():
    c = Canvas(1300, 800)
    c.frame("C2 BACKEND / MISSION CONTROL — SOFTWARE ARCHITECTURE", sheet="Sheet 1 of 1", fig="Figure 12.1")
    c.status_box(40, 90, 200, 80, "Ground Control gateway", "RockBLOCK HTTP_POST (form)\nor HTTP_JSON", status="ext", tsize=12.5, bsize=10.5)
    c.status_box(40, 230, 200, 80, "Topside PC (QGC)", "MAVLink UDP 14550\n(tether path)", status="ext", tsize=12.5, bsize=10.5)
    c.status_box(40, 370, 200, 80, "Topside acoustic modem", "8-byte frames\n(model TBD)", status="tbd", tsize=12.5, bsize=10.5)
    c.status_box(40, 510, 200, 80, "Dock offload host", "mission logs (GB)\n(interface TBD)", status="tbd", tsize=12.5, bsize=10.5)
    c.rect(290, 70, 610, 600, fill="#f7f9fc", stroke=C['navy'], sw=1.4, dash="6,4", rx=6)
    c.text(300, 90, "FastAPI service (uvicorn[standard], python-multipart) — HTTPS, behind TLS termination", 11.5, weight="bold", fill=C['navy'])
    c.status_box(310, 105, 260, 90, "POST /iridium-webhook", "form or JSON · 'data' = 16 hex chars\nreturn HTTP 200 ≤ 3 s · JWT verify (SAT-EVR-20)", tsize=12.5, bsize=10.3)
    c.status_box(310, 230, 260, 80, "Live telemetry adapter", "MAVLink → backend\nINTEGRATION REQUIREMENT", status="exp", tsize=12.5, bsize=10.5)
    c.status_box(310, 370, 260, 80, "Acoustic ingestion", "decode 8-byte frame\nINTEGRATION REQUIREMENT", status="exp", tsize=12.5, bsize=10.5)
    c.status_box(310, 510, 260, 80, "Bulk offload ingestion", "object storage keyed by mission ID\n+ time-series index", status="tbd", tsize=12.5, bsize=10.3)
    c.status_box(620, 105, 260, 80, "Decoder v1 (Listing G.13)", "unpack_auss_telemetry()\nlength check · threat map", tsize=12.5, bsize=10.5)
    c.status_box(620, 215, 260, 80, "Event store (transactional)", "persist raw FIRST · key = MOMSN / seq\nnever sample, never expire", status="tbd", tsize=12.3, bsize=10.3)
    c.status_box(620, 325, 260, 70, "ACK service (v2)", "MT 0x81 · seq echo · HMAC\nSPECIFIED §12.5 — not implemented", status="exp", tsize=12.3, bsize=10.3)
    c.status_box(620, 425, 260, 70, "Alerting / paging", "independent channel (§12.8)", status="tbd", tsize=12.3, bsize=10.5)
    c.status_box(620, 525, 260, 80, "Replay service", "track · OctoMap · detections ·\nGNSS drift jump · reconciliation", status="tbd", tsize=12.3, bsize=10.3)
    c.status_box(310, 615, 570, 45, "ConnectionManager — WebSocket /ws broadcast (iterate over a copy; drop dead sockets)", None, tsize=11.5)
    c.status_box(960, 90, 300, 420, "Mission Control Dashboard", None, tsize=14, title_top=True)
    mods = ["Live vehicle status", "Tactical map (Leaflet / Mapbox)", "Battery % / voltage", "Depth / attitude / odometry", "Mission & FSM state",
            "Thruster / sensor health", "Threat alerts (visual + audible)", "SATCOM MO / MT / ACK status", "VBE & surfacing state", "Telemetry history", "Mission replay", "Detection records"]
    for i, mname in enumerate(mods):
        c.text(978, 140 + i * 28, "▢ " + mname, 11.5)
    c.status_box(960, 540, 300, 60, "Operator / duty officer", "monitors; NOT in the ACK loop", status="green", tsize=12.5, bsize=10.5)
    # arrows
    c.arrow([(240, 130), (310, 130)], net="DATA", label="HTTPS (mTLS rec.)", lpos=(275, 120), lsize=10)
    c.arrow([(240, 270), (310, 270)], net="TBD"); c.arrow([(240, 410), (310, 410)], net="TBD"); c.arrow([(240, 550), (310, 550)], net="TBD")
    c.arrow([(570, 140), (620, 140)], net="DATA"); c.arrow([(750, 185), (750, 215)], net="DATA")
    c.arrow([(750, 295), (750, 325)], net="TBD", label="on valid alert", lpos=(820, 312), lsize=10)
    c.arrow([(620, 360), (590, 360), (590, 200), (260, 200), (260, 160), (240, 160)], net="TBD", label="MT reply (v2)", lpos=(420, 212), lsize=10)
    c.arrow([(880, 460), (920, 460), (920, 570), (960, 570)], net="TBD")
    c.arrow([(570, 550), (620, 560)], net="TBD")
    c.arrow([(880, 640), (920, 640), (920, 480), (960, 480)], net="DATA", label="JSON", lpos=(935, 630), lsize=10)
    c.arrow([(880, 250), (900, 250), (900, 615)], net="DATA", arrow="end")
    c.arrow([(570, 270), (595, 270), (595, 615)], net="TBD"); c.arrow([(570, 410), (595, 410)], net="TBD", arrow="none")
    c.note(40, 690, ["Security (master §9.6 → §12.9): truncated HMAC on the ACK, per-vehicle keys in a managed key service, application-layer payload encryption,",
                     "mutual TLS gateway ↔ endpoint, encryption at rest. Availability: ingestion endpoint + ACK service justify redundant deployment; console may tolerate outage."], size=10.5, w=1160)
    c.legend(960, 615, [("box", (C['fill'], C['navy'], None), "documented"), ("box", (C['exp'], C['expline'], "7,4"), "specified / requirement"),
                        ("box", (C['tbd'], C['tbdline'], "5,4"), "TBD"), ("net", "TBD", "not implemented")], cols=2, colw=145, title="STATUS")
    return c

@fig("12.3", "ingestion_persistence", "Telemetry ingestion and persistence: the rare, flight-critical satellite event stream versus periodic bulk offload, joined by reconciliation")
def f():
    c = Canvas(900, 470)
    c.rect(20, 20, 860, 170, fill="#fff8f1", stroke=C['expline'], dash="5,3", rx=5); c.text(30, 40, "EVENT STREAM — satellite (rare, critical): tens of bytes, minutes of latency", 12, weight="bold", fill=C['expline'])
    c.rect(20, 220, 860, 170, fill="#f4fbf6", stroke=C['okline'], dash="5,3", rx=5); c.text(30, 240, "BULK OFFLOAD — dock Ethernet (periodic, large): GB per mission", 12, weight="bold", fill=C['okline'])
    ev = ["Gateway POST", "Persist raw payload\n(before parsing)", "Idempotent on\nMOMSN / seq", "Decode + validate", "Broadcast /ws\n+ ACK (v2) + page"]
    for i, t in enumerate(ev):
        c.status_box(35 + i * 170, 60, 150, 70, t, None, tsize=11.5)
        if i < 4: c.arrow([(185 + i * 170, 95), (205 + i * 170, 95)], net="DATA")
    c.text(450, 160, "Store: durable transactional DB, primary key = sequence number · never sample, never expire", 11, "middle")
    bk = ["Offload at dock", "Object storage\n(mission ID key)", "Time-series index\n(odometry, detections)", "Retention policy", "Replay (§12.7)"]
    for i, t in enumerate(bk):
        c.status_box(35 + i * 170, 260, 150, 70, t, None, status="tbd", tsize=11.5)
        if i < 4: c.arrow([(185 + i * 170, 295), (205 + i * 170, 295)], net="DATA")
    c.text(450, 360, "Bulk content: sonar logs, YOLOv8 detections, filtered odometry, OctoMap, video (NVMe), Teensy failsafe log (microSD)", 11, "middle")
    c.arrow([(450, 190), (450, 220)], net="DATA", arrow="both")
    c.note(20, 400, ["Reconciliation: vehicle log of each failsafe event vs alert received over SBD. Divergence = link-integrity defect raised against the",
                     "§14 validation record, never silently overwritten. Conflating the two cadences is the most common architecture error (master §9.4)."], size=10.5, w=860)
    return c

@fig("12.4", "ack_contract_flow", "Acknowledgement contract (master §9.3, payload v2): vehicle-side acceptance checks, discard paths for stale and malformed acknowledgements, and disposition codes")
def f():
    c = Canvas(900, 645)
    c.status_box(330, 20, 240, 50, "MT message retrieved", "(same +SBDIX session)", tsize=12, bsize=10.5)
    ds = [("CRC valid?", 120), ("type = 0x81 and\nvehicle_id matches?", 220), ("echoed seq =\noutstanding seq?", 320), ("HMAC valid?\n(§12.9)", 420)]
    prev = (450, 70)
    for t, y in ds:
        c.arrow([prev, (450, y - 35)], net="DATA")
        FK.diamond(c, 450, y, 220, 70, t)
        c.arrow([(560, y), (650, y)], net="DATA", stroke=C['warnline'], label="no", lpos=(600, y - 6), lsize=10.5)
        prev = (450, y + 35)
    c.status_box(650, 95, 220, 350, "DISCARD", "not an acknowledgement\n\n• corrupted → discard\n• other vehicle → discard\n• stale seq (previous\n  event) → discard\n• forged → discard\n\nkeep waiting; retry\nschedule unchanged;\nlog the discard", status="warn", tsize=13, bsize=10.5)
    c.arrow([prev, (450, 490)], net="DATA", label="yes", lpos=(470, 475), lsize=10.5)
    for i, (code, txt, st) in enumerate([("0x00", "acknowledged →\ndock named in alert", "green"), ("0x01", "acknowledged, redirected →\nsubstitute dock_id", "green"), ("0x02", "acknowledged →\nhold on surface", "exp")]):
        x = 60 + i * 270
        c.status_box(x, 510, 240, 70, f"disposition {code}", txt, status=st, tsize=12, bsize=10.5)
    c.poly([(450, 490), (180, 490), (180, 510)], net="DATA", arrow="end"); c.poly([(450, 490), (720, 490), (720, 510)], net="DATA", arrow="end"); c.poly([(450, 490), (450, 510)], net="DATA", arrow="end")
    c.text(450, 600, "All three satisfy step 3 of §11.5; only 0x00 and 0x01 lead to DOCK_TRANSIT.", 10.5, "middle")
    c.text(450, 614, "CRC detects corruption, HMAC detects forgery — do not confuse them.", 10.5, "middle")
    c.text(450, 630, "Status: SPECIFIED (master). Not implemented in v1 firmware / backend — MH-EVR-13.", 10.5, "middle", fill=C['warnline'])
    c.note(20, 95, ["Generated automatically by", "the backend on successful", "ingestion — never by a", "human clicking a button."], size=10.5, w=200)
    return c

@fig("12.2", "payload_v2_byte_map", "SATCOM payload v2 (master §9.3, specified): byte map of the 26-byte mobile-originated low-battery alert and of the mobile-terminated acknowledgement")
def f():
    c = Canvas(900, 400)
    mo = [("type", 1), ("vehicle_id", 2), ("seq", 4), ("timestamp", 4), ("latitude", 4), ("longitude", 4), ("fix_q", 1), ("soc", 1), ("dock_id", 2), ("att", 1), ("crc16", 2)]
    tot = sum(n for _, n in mo); px = 840 / tot; x = 30
    c.text(30, 40, f"MO ALERT (msg_type 0x01) — {tot} bytes  ≤ 340 B MO limit", 12, weight="bold", fill=C['navy'])
    off = 0
    for nm, n in mo:
        c.rect(x, 55, n * px, 54, fill="#e8eef7" if nm != "crc16" else "#fdecea", stroke=C['navy'])
        c.text(x + n * px / 2, 78, nm, 10.5 if n > 1 else 9.5, "middle", "bold"); c.text(x + n * px / 2, 96, f"{n} B", 10, "middle", fill=C['grey'])
        c.text(x, 124, str(off), 9.5, "middle", fill=C['grey']); off += n; x += n * px
    c.text(x, 124, str(off), 9.5, "middle", fill=C['grey'])
    c.text(30, 170, "MT ACKNOWLEDGEMENT (type 0x81) — ≤ 270 B MT limit", 12, weight="bold", fill=C['okline'])
    mt = [("type 0x81", 1, "#e8f5e9"), ("vehicle_id", 2, "#e8f5e9"), ("seq (echo)", 4, "#e8f5e9"), ("disp.", 1, "#e8f5e9"), ("subst. dock_id\n(0x01 only)", 2, "#fff4e5"), ("CRC", 2, "#fdecea"), ("HMAC (truncated, length TBD)", 8, "#f5f5f5")]
    x = 30; px2 = 840 / 20
    for nm, n, col in mt:
        c.rect(x, 185, n * px2, 60, fill=col, stroke=C['okline'], dash="5,4" if "TBD" in nm else None)
        for i, ln in enumerate(nm.split("\n")):
            c.text(x + n * px2 / 2, 210 + i * 13, ln, 10, "middle", "bold")
        c.text(x + n * px2 / 2, 238, f"{n} B" if "TBD" not in nm else "? B", 10, "middle", fill=C['grey']); x += n * px2
    c.note(30, 270, ["Field widths from master Table 9.1 (→ Table 12.2). Encoding of latitude/longitude ('signed fixed-point degrees'), fix_quality packing, CRC-16",
                     "polynomial, byte order and HMAC length are NOT specified → TBD (MH-EVR-15). v2 is incompatible with the implemented 8-byte v1 payload",
                     "(Fig. 10.8); the backend must not silently merge the two formats: route by length / version and reject unknown formats."], size=10.5, w=840)
    return c

@fig("12.5", "mission_replay", "Mission replay architecture: reconstruction of a dive from the bulk offload, with the surface GNSS drift jump marked and SBD events reconciled")
def f():
    c = Canvas(900, 400)
    srcs = [("Filtered odometry", "/odometry/filtered log"), ("OctoMap voxel grid", "§9.3"), ("Detection events", "YOLOv8 + boxes"), ("FSM / failsafe log", "Teensy microSD"), ("SBD event store", "§12.4 (live)")]
    for i, (t, b) in enumerate(srcs):
        c.status_box(30, 30 + i * 70, 220, 56, t, b, status="tbd" if i < 4 else "ok", tsize=12, bsize=10.5)
        c.arrow([(250, 58 + i * 70), (330, 200)], net="DATA")
    c.status_box(330, 140, 240, 120, "Replay service", "time-align on timestamps\nmark GNSS drift jump (§7.7)\nreconcile vs SBD events", status="tbd", tsize=13, bsize=10.5)
    c.arrow([(570, 200), (640, 200)], net="DATA")
    c.status_box(640, 60, 230, 280, "Replay view", "• 2-D / 3-D track with\n  covariance\n• voxel map overlay\n• detection markers\n• state timeline\n• drift-jump magnitude\n  per surfacing\n• link-integrity flags", status="tbd", tsize=13, bsize=10.8, title_top=True)
    c.text(450, 380, "Purpose (master §9.5): turn each failsafe event into tuning data for the optical-flow / IMU / EKF configuration.", 10.5, "middle", fill=C['grey'])
    return c

@fig("12.6", "dashboard_layout", "Mission Control Dashboard functional layout (requirements wireframe, not a visual design): module placement and the data-freshness state carried by every value", land=True)
def f():
    c = Canvas(1300, 780)
    c.frame("MISSION CONTROL DASHBOARD — FUNCTIONAL LAYOUT (REQUIREMENTS WIREFRAME)", sheet="Sheet 1 of 1", fig="Figure 12.6")
    c.rect(40, 60, 1220, 46, fill=C['navy'], stroke=C['navy'], rx=3)
    c.text(56, 89, "AUSS-01 · STATE: PATROL · LINK: TETHER LIVE · SBD: last MO 12:04:31 UTC (MOMSN 123) · ACK: n/a (v1)", 13, weight="bold", fill="#ffffff")
    c.text(1244, 89, "[ALERT BAR]", 12, "end", "bold", "#ffcc80")
    c.status_box(40, 120, 560, 330, "Tactical location map", "last SBD position with fix-quality ellipse\nfiltered-odometry track (tether / replay)\nIridium-estimated position (CEP) as fallback\nthreat markers · dock locations", tsize=14, bsize=11.5)
    c.status_box(620, 120, 300, 155, "Vehicle vitals", "battery % / V (PM02, BMS)\ndepth / pressure (Bar30)\nattitude (EKF3 / BNO085)", tsize=13, bsize=11)
    c.status_box(940, 120, 320, 155, "Navigation & mission state", "mission / FSM state\nvelocity & filtered odometry\nflow quality (EXPERIMENTAL)", tsize=13, bsize=11)
    c.status_box(620, 295, 300, 155, "Propulsion & sensors", "6 × thruster outputs (SERVO1–6)\nsensor health (Bar30, PMW3901,\nPing2, BNO085, sonar)", tsize=13, bsize=11)
    c.status_box(940, 295, 320, 155, "SATCOM / VBE / failsafe", "MO / MT status · ACK countdown (v2)\nVBE + surfacing state\nlow-battery failsafe", tsize=13, bsize=11)
    c.status_box(40, 470, 400, 150, "Threat classification & alerts", "class (Clear / Diver / Mine / USO)\nvisual + audible alarm · acknowledge\nconfidence & image chip (tether / replay)", status="exp", tsize=13, bsize=11)
    c.status_box(460, 470, 400, 150, "Sonar / camera panel", "live only over the tether path\nnever over SBD", status="exp", tsize=13, bsize=11)
    c.status_box(880, 470, 380, 150, "Telemetry history & mission replay", "event log (SBD) · bulk replay\ndetection records · export", status="tbd", tsize=13, bsize=11)
    states = [("LIVE", C['okline'], "tether stream within its expected period"), ("DELAYED", "#8a6d00", "SBD / acoustic value, age shown"),
              ("STALE", C['expline'], "older than its staleness limit (TBD)"), ("UNAVAILABLE", C['grey'], "no source connected / not specified"), ("SIMULATED", "#6a1b9a", "SITL, curl test or replay data")]
    for i, (s_, col, d) in enumerate(states):
        x = 40 + i * 245
        c.rect(x, 640, 230, 56, fill="#ffffff", stroke=col, sw=1.6, rx=4)
        c.text(x + 10, 660, s_, 12.5, weight="bold", fill=col); c.text(x + 10, 680, d, 10.5)
    c.text(40, 715, "Every displayed value carries one freshness state (Table 12.6). Panels drawn dashed/amber depend on integration requirements that are not yet specified.", 11, fill=C['grey'])
    return c

# ================================================================= CH 13
@fig("13.1", "software_deployment", "Software and firmware deployment map: what runs on each processor, the documented version baseline, and the inter-processor links")
def f():
    c = Canvas(900, 600)
    nodes = [(30, 30, "Pixhawk 6C", "ArduSub 4.7.x (4.7.2 stable)\nEKF3 · AP_Motors6DOF\nparams: App. E", "ok"),
             (320, 30, "Raspberry Pi 4", "BlueOS (current image)\nMAVLink router\nhttp://192.168.2.2", "ok"),
             (610, 30, "Topside PC", "QGroundControl 5.x (5.1)\nstatic 192.168.2.1/24\nUDP 14550", "ok"),
             (30, 220, "Jetson Orin Nano", "Ubuntu 22.04 + ROS 2 Humble\n(master; JetPack TBD)\nrobot_localization · Nav2 · MAVROS\nbno08x_driver · micro_ros_agent\nTensorRT YOLOv8 · OctoMap", "ok"),
             (320, 220, "Teensy 4.1", "PlatformIO / Arduino\nmicro_ros_platformio\nsurfacing FSM + SBD job\n(Listings G.9–G.10)", "ok"),
             (610, 220, "Cloud host", "FastAPI + uvicorn[standard]\n+ python-multipart\nserver.py (Listing G.13)", "ok"),
             (610, 410, "Operator browser", "dashboard.html (test, G.14)\nReact / Vue + Leaflet /\nMapbox (production, TBD)", "tbd"),
             (320, 410, "Simulation PC", "Gazebo + UUV Simulator /\nProject DAVE · same ROS 2\nnodes as Jetson (SITL)", "tbd")]
    for x, y, t, b, s_ in nodes:
        c.status_box(x, y, 260, 160 if y == 220 else 130, t, b, status=s_, tsize=13, bsize=10.8)
    c.arrow([(290, 95), (320, 95)], net="USB", arrow="both", label="USB", lpos=(305, 85), lsize=10)
    c.arrow([(580, 95), (610, 95)], net="TETH", arrow="both", label="tether", lpos=(595, 85), lsize=10)
    c.arrow([(290, 300), (320, 300)], net="DATA", arrow="both", label="micro-ROS", lpos=(305, 290), lsize=10)
    c.arrow([(160, 220), (160, 160)], net="TBD", arrow="both", label="MAVROS link TBD (MH-EVR-03)", lpos=(160, 200), lsize=10)
    c.arrow([(740, 380), (740, 410)], net="DATA", label="wss /ws", lpos=(790, 400), lsize=10)
    c.note(30, 560 - 20, ["Fix ONE ROS 2 distribution and record every package version (NAV-EVR-01). Nav2 /cmd_vel type changes by distribution (NAV-EVR-24)."], size=10.5, w=840)
    return c

@fig("13.2", "network_addressing", "Network, link and addressing map: documented addresses and ports, and those still to be assigned")
def f():
    c = Canvas(900, 430)
    rows = [("Topside PC Ethernet", "192.168.2.1 / 24 (static)", "ArduSub HB §13.3", "ok"), ("BlueOS (Pi 4 eth0)", "192.168.2.2 (default)", "ArduSub HB §13.3", "ok"),
            ("QGroundControl", "UDP 14550 (listen)", "ArduSub HB §9.4", "ok"), ("Pixhawk ↔ Pi", "USB, MAVLink SERIAL0", "ArduSub HB Table 8.6", "ok"),
            ("Jetson Orin Nano", "IP / subnet — TBD", "not specified", "tbd"), ("Teensy 4.1 (micro-ROS UDP)", "IP / port — TBD", "master §4.2.2 (transport only)", "tbd"),
            ("MAVROS fcu_url", "TBD (MH-EVR-03)", "BNO HB App. C", "tbd"), ("Iridium webhook", "https://<host>/iridium-webhook", "SATCOM HB Listing 12.3", "ok"),
            ("Dashboard socket", "ws(s)://<host>/ws", "SATCOM HB §13.1", "ok"), ("Ethernet switch (BOM item 5)", "port plan TBD", "BOM Rev A (Additional)", "tbd")]
    for i, h in enumerate(["Endpoint", "Address / port", "Source"]):
        c.text([40, 330, 620][i], 36, h, 12, weight="bold", fill=C['navy'])
    for i, (a, b, s_, st) in enumerate(rows):
        y = 64 + i * 34
        c.rect(30, y - 20, 840, 30, fill=C['fill'] if st == "ok" else C['tbd'], stroke=C['lgrey'], sw=0.8, dash=None if st == "ok" else "5,4")
        c.text(40, y, a, 11.5, weight="bold"); c.text(330, y, b, 11.5, mono=True, fill=C['warnline'] if "TBD" in b else C['ink']); c.text(620, y, s_, 11, fill=C['grey'])
    c.text(450, 418, "Do not assign the TBD addresses by assumption; record them in Appendix C once the network design is frozen.", 10.5, "middle", fill=C['warnline'])
    return c

# ================================================================= CH 14
@fig("14.2", "gazebo_sitl", "Gazebo software-in-the-loop (SITL) architecture: hydrodynamic plugins, simulated sensors, the unchanged ROS 2 node graph, and the SATCOM / surface-detection stubs needed to exercise the failsafe")
def f():
    c = Canvas(900, 520)
    c.rect(20, 20, 400, 480, fill="#f5f8fc", stroke=C['navy'], dash="5,3", rx=5); c.text(30, 40, "GAZEBO + UUV Simulator / Project DAVE", 12, weight="bold", fill=C['navy'])
    for i, (t, b) in enumerate([("AUSS URDF / SDF model", "mass + displaced volume from SolidWorks"), ("Buoyancy plugin", "Archimedes; V_disp from CAD"),
                                ("Hydrodynamics plugin", "Fossen: linear + quadratic damping, added mass"), ("Sensor plugins", "IMU, depth, FLS (DVL in master → superseded;\nflow / range simulation TBD)"),
                                ("Surface-detection plugin", "publishes probe state when mast > water plane"), ("Harbour world + simulated diver", "FLS rays → synthetic 2-D image")]):
        c.status_box(35, 55 + i * 73, 370, 62, t, b, status="tbd" if "TBD" in b else "ok", tsize=12, bsize=10.3)
    c.rect(480, 20, 400, 330, fill="#f4fbf6", stroke=C['okline'], dash="5,3", rx=5); c.text(490, 40, "ROS 2 NODES — identical to the Jetson build", 12, weight="bold", fill=C['okline'])
    for i, t in enumerate(["robot_localization EKF", "Nav2 + bridge node", "YOLOv8 TensorRT node", "CFAR → PointCloud2 → OctoMap", "mission planner"]):
        c.status_box(500, 55 + i * 56, 360, 46, t, None, tsize=12)
    c.status_box(480, 370, 400, 130, "SBD link stub (ROS 2 service)", "configurable delay and failure rate\ne.g. 400 s ACK latency, or no ACK\n→ the only safe way to test ACK_TIMEOUT\nbefore sea (master §8.1.1)", status="exp", tsize=12.5, bsize=10.5)
    c.arrow([(420, 200), (480, 200)], net="DATA", arrow="both", label="topics / tf", lpos=(450, 190), lsize=10)
    c.arrow([(420, 400), (480, 430)], net="DATA", arrow="both")
    return c

@fig("14.3", "bench_validation", "Bench and hardware-in-the-loop validation arrangements documented in the source handbooks (propellers removed for every powered bench test)")
def f():
    c = Canvas(900, 560)
    panels = [("A · Autopilot bench (ArduSub HB T1–T5)", ["Topside PC (QGC 5.x) ─USB─ Pixhawk 6C (USB power only)", "Sensors connected one at a time: Bar30 → PMW3901 → Ping2", "+5 V checked at pin 1 of I2C / TELEM2 / TELEM3", "Motors tab: one ESC at a time, props removed / in water", "Tether path: Pi 4 BlueOS ─ Fathom-X pair ─ topside PC"]),
              ("B · SATCOM bench (SATCOM HB tests 1–6)", ["Teensy 4.1 + RockBLOCK on bench supply; antenna outdoors", "AT → OK; AT&K0 → OK at 19 200 Bd", "Full SBD session: +SBDIX MO 0–2; webhook received", "Backend: form + JSON posts, curl simulator, dashboard", "Driver stages with actuators on bench supply (pins 4/5)"]),
              ("C · ROS 2 / MAVROS bench (BNO HB Ch. 10)", ["Jetson: bno08x_driver → /imu/data; EKF loads", "Bridge node with ros2 topic pub -r 10 /cmd_vel", "MAVLink-side sign check (SET_POSITION_TARGET_LOCAL_NED)", "GUIDED entry check (NAV-EVR-20)", "Kill the bridge; record time to motor stop"]),
              ("D · Desk checks already reported (not hardware)", ["8-byte layout static_asserts (arm-none-eabi-g++ 13.2)", "Recommended FSM vs scripted modem model on a PC", "FastAPI TestClient: source servers fail (EVR-17/18)", "Bridge nodes vs mocked MAVROS / ArduSub dispatch", "These are logic checks — no test evidence on AUSS"])]
    for i, (t, lines) in enumerate(panels):
        x = 20 + (i % 2) * 440; y = 20 + (i // 2) * 260
        st = "tbd" if i == 3 else "ok"
        c.status_box(x, y, 420, 240, t, None, status=st, tsize=12.5, title_top=True)
        for j, l in enumerate(lines):
            c.text(x + 14, y + 52 + j * 36, "▪ " + l, 10.8)
    return c

@fig("14.1", "staged_integration_flow", "Staged integration and test flow: each gate depends only on hardware already proven; a failure returns to the troubleshooting tables of the same stage")
def f():
    c = Canvas(900, 990)
    stages = [("S0 Pressure integrity", "hull, radome, penetrators, VBE circuit — proof 1.5× (150 m) — dry, no electronics"),
              ("S1 Autopilot bench (T1–T4)", "firmware, calibration, Bar30 detection, dry motor test"),
              ("S2 Tether & tank (T5–T7)", "BlueOS / Fathom-X / QGC; 0.50 m & 1.00 m depth; Depth Hold"),
              ("S3 ROS 2 sensors & EKF", "BNO085 → /imu/data; depth & flow topics (via MAVROS, TBD); TF tree; EKF"),
              ("S4 Optical flow (T8) — EXPERIMENTAL", "textured lit mat; hand-push error; POSHOLD only if criteria met"),
              ("S5 SATCOM & VBE bench (tests 1–7)", "payload round trip; SBD session; backend; drivers; VBE return at Z ≈ 0"),
              ("S6 Stability & FSM in tank (tests 8–10)", "heel / roll decay incl. inflated bladder; full FSM; fault injection"),
              ("S7 Failsafe stages 1–5 (Table 14.4)", "bench → SITL → dockside → surface trial → full sequence (19 / 20 runs)"),
              ("S8 Untethered trials", "only after all Critical / High register items are closed or accepted")]
    y = 20
    for i, (t, b) in enumerate(stages):
        st = "exp" if "EXPERIMENTAL" in t else ("tbd" if i == 8 else "ok")
        c.status_box(150, y, 600, 66, t, b, status=st, tsize=12.5, bsize=10.5)
        if i < len(stages) - 1:
            FK.diamond(c, 450, y + 85, 120, 30, "pass?", 10.5)
            c.arrow([(450, y + 66), (450, y + 71)], net="DATA", arrow="none")
            c.arrow([(450, y + 100), (450, y + 104)], net="DATA")
            c.arrow([(510, y + 86), (800, y + 86), (800, y + 33), (750, y + 33)], net="DATA", stroke=C['warnline'], label="fail → fix, repeat", lpos=(820, y + 70), lsize=9.5, lanchor="start" if False else "middle")
            c.arrow([(450, y + 101), (450, y + 94)], net="DATA", arrow="none")
        y += 104
    c.text(450, 975, "Gate rule (all handbooks): do not move on until the current stage passes; record results in the test logs (Appendix K).", 10.5, "middle", fill=C['grey'])
    return c

# ================================================================= CH 15
@fig("15.1", "build_sequence", "AUSS build sequence: the master development roadmap phases mapped to the physical build procedures of Chapter 15 and their hold points")
def f():
    c = Canvas(900, 645)
    ph = [("Phase 1 · Physics & requirements", "months 1–2 · displacement, battery capacity, power budget, thruster layout", "§2, §5"),
          ("Phase 2 · CAD & CFD", "months 3–4 · SolidWorks hull & fairing, FEA end-caps, OpenFOAM C_D, mass properties", "§3"),
          ("Phase 3 · Software simulation", "months 5–6 · URDF in Gazebo; tune PID / EKF in SITL", "§14.2"),
          ("Phase 4 · Electronics integration (dry)", "months 7–8 · PCB, harnesses, Pixhawk / Pi / Jetson / Teensy bench; YOLOv8 on recorded data", "§15.4–15.7"),
          ("Phase 5 · Mechanical assembly & wet test", "months 9–10 · machine hull; dry pressure test; radome + penetrator proof tests; tethered pool tuning", "§15.2–15.3, §15.8"),
          ("Phase 6 · Autonomous trials", "months 11–12 · untethered; waypoint nav; diver detection; complete 20 % failsafe (§14.6)", "§15.9")]
    for i, (t, b, ref) in enumerate(ph):
        y = 20 + i * 92
        c.status_box(40, y, 640, 72, t, b, tsize=13, bsize=10.5)
        c.status_box(700, y, 160, 72, "Procedure", ref, status="ext", tsize=11.5, bsize=11)
        if i < 5: c.arrow([(360, y + 72), (360, y + 92)], net="DATA")
    c.rect(40, 570, 820, 64, fill=C['warn'], stroke=C['warnline'], rx=4)
    for i, t_ in enumerate(["HOLD POINTS: no electronics in a hull that has not passed its proof test · no wet test without a closed",
                            "pre-power checklist · no untethered trial while any Critical register item is open · no SATCOM purchase",
                            "before DoT / institutional clearance (BOM Rev A purchase blocker)."]):
        c.text(52, 590 + i * 16, t_, 10.8, fill=C['warnline'], weight="bold")
    return c

if __name__ == "__main__":
    render()
