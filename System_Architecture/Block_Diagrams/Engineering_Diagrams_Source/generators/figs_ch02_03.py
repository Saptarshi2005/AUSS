from figreg import *
import math

def dim(c, x1, y1, x2, y2, label, off=0, size=11.5, vertical=False, col=None):
    col = col or C['navy']
    c.line(x1, y1, x2, y2, stroke=col, sw=1, arrow="both", arrowkind="arrow")
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if vertical:
        c.text(mx + 6 + off, my + 4, label, size, "start", fill=col)
    else:
        c.text(mx, my - 5 + off, label, size, "middle", fill=col)

@fig("2.1", "fbd_cb_cg", "Free-body diagram of the submerged AUSS: centre of buoyancy (CB), centre of gravity (CG) and metacentric separation BG")
def f():
    c = Canvas(900, 520)
    c.rect(20, 40, 860, 440, fill=C['water'], stroke="none")
    c.text(30, 60, "SUBMERGED — neutral buoyancy required: F_B = ρ·V_disp·g = W", 12.5, weight="bold", fill=C['navy'])
    # fairing
    c.path("M150,270 C150,200 230,170 330,170 L600,170 C700,170 760,215 790,270 C760,325 700,360 600,360 L330,360 C230,360 150,330 150,270 Z",
           fill="#ffffff", stroke=C['navy'], sw=2)
    c.text(470, 352, "flooded GRP fairing (§2.3)", 11, "middle", fill=C['grey'], italic=True)
    # pressure hull
    c.rect(300, 225, 330, 90, fill=C['fill'], stroke=C['ink'], sw=1.6, rx=8)
    c.text(465, 248, "Al 6061-T6 pressure hull", 11.5, "middle", weight="bold")
    # foam top, battery bottom
    c.rect(330, 182, 270, 36, fill="#fff3c4", stroke=C['scl'], sw=1.3, rx=4); c.text(465, 205, "syntactic foam (mounted HIGH)", 11.5, "middle")
    c.rect(330, 284, 200, 24, fill="#cfd8dc", stroke=C['ink'], sw=1.3); c.text(430, 301, "battery + brass ballast (LOW)", 10.5, "middle")
    # mast + radome
    c.rect(400, 90, 14, 82, fill="#cfd8dc", stroke=C['ink'], sw=1.2)
    c.ellipse(407, 82, 28, 18, fill="#fff3e0", stroke=C['expline'], sw=1.5)
    c.text(445, 80, "SATCOM radome + fixed mast", 11.5, fill=C['expline'])
    c.text(445, 96, "(mass above CB → reduces BG; trim with low ballast)", 10.5, fill=C['grey'])
    # CB / CG
    cbx, cby, cgx, cgy = 610, 255, 610, 292
    c.circle(cbx, cby, 8, fill="#ffffff", stroke=C['expline'], sw=2); c.line(cbx - 8, cby, cbx + 8, cby, stroke=C['expline']); c.line(cbx, cby - 8, cbx, cby + 8, stroke=C['expline'])
    c.dot(cgx, cgy, 7, C['ink'])
    c.line(cbx, cby - 10, cbx, 120, stroke=C['expline'], sw=3, arrow="end")
    c.text(cbx + 12, 150, "F_B (buoyancy)", 12.5, "start", "bold", C['expline'])
    c.line(cgx, cgy + 8, cgx, 440, stroke=C['ink'], sw=3, arrow="end")
    c.text(cgx + 12, 432, "W (weight)", 12.5, "start", "bold")
    c.text(cbx + 14, cby - 4, "CB", 13, weight="bold", fill=C['expline'])
    c.text(cgx + 14, cgy + 16, "CG", 13, weight="bold")
    c.line(620, cby, 705, cby, stroke=C['grey'], sw=0.8, dash="3,3"); c.line(620, cgy, 705, cgy, stroke=C['grey'], sw=0.8, dash="3,3")
    dim(c, 700, cby, 700, cgy, "BG = Z_CB − Z_CG > 0", vertical=True)
    # axes
    c.line(60, 440, 120, 440, stroke=C['ink'], sw=1.3, arrow="end"); c.line(60, 440, 60, 380, stroke=C['ink'], sw=1.3, arrow="end")
    c.text(124, 444, "X (surge)", 11); c.text(64, 376, "Z (up)", 11)
    c.note(150, 392, ["Restoring moment (submerged):", "M_R = W · BG · sin φ  (Eq. 2.3)",
                      "Battery & brass low, syntactic foam high (§2.1).",
                      "Z_CB, Z_CG: from CAD — TBD (MH-EVR-24)."], size=10.5, w=350)
    return c

@fig("2.2", "surfaced_stability", "Surfaced stability geometry: keel K, centre of gravity G, centres of buoyancy B and B′, metacentre M and righting arm GZ")
def f():
    c = Canvas(900, 470)
    # (a) upright
    def hull(cx, cy, ang, lab):
        a = math.radians(ang)
        def R(x, y): return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
        pts = [R(x, y) for x, y in [(-110, -40), (110, -40), (110, 40), (-110, 40)]]
        c.poly(pts, closed=True, fill=C['fill'], stroke=C['navy'], sw=1.8)
        m1 = R(-8, -40); m2 = R(-8, -150); m3 = R(8, -150); m4 = R(8, -40)
        c.poly([m1, m2, m3, m4], closed=True, fill="#cfd8dc", stroke=C['ink'], sw=1.2)
        rc = R(0, -165); c.circle(rc[0], rc[1], 18, fill="#fff3e0", stroke=C['expline'], sw=1.4)
        c.text(cx, 445, lab, 12, "middle", "bold", C['navy'])
        return R
    # waterlines
    for x0 in (60, 480):
        c.rect(x0, 250, 380, 160, fill=C['water'], stroke="none")
        c.line(x0, 250, x0 + 380, 250, stroke=C['tx'], sw=1.4)
        c.text(x0 + 372, 244, "waterline", 10.5, "end", fill=C['tx'])
    R = hull(250, 260, 0, "(a) upright, surfaced")
    G = R(0, 18); B = R(0, 30); K = R(0, 40); M = R(0, -60)
    for p, n, col in ((G, "G", C['ink']), (B, "B", C['expline']), (K, "K", C['grey']), (M, "M", C['tx'])):
        c.dot(*p, 4, col); c.text(p[0] + 8, p[1] + 4, n, 12, weight="bold", fill=col)
    dim(c, 175, M[1], 175, G[1], "GM", vertical=True)
    R2 = hull(670, 262, 18, "(b) heeled by φ")
    G2 = R2(0, 18); M2 = (670 - 0, 262 - 60 / math.cos(math.radians(18)) + 2)
    B2 = (G2[0] + 30, G2[1] + 14)
    c.dot(*G2, 4); c.text(G2[0] - 18, G2[1] + 4, "G", 12, weight="bold")
    c.dot(*B2, 4, C['expline']); c.text(B2[0] + 8, B2[1] + 14, "B′", 12, weight="bold", fill=C['expline'])
    c.dot(*M2, 4, C['tx']); c.text(M2[0] + 8, M2[1] - 4, "M", 12, weight="bold", fill=C['tx'])
    c.line(B2[0], B2[1], B2[0], M2[1] - 30, stroke=C['expline'], sw=2, arrow="end")
    c.text(B2[0] + 6, M2[1] - 34, "F_B", 11.5, fill=C['expline'], weight="bold")
    c.line(G2[0], G2[1], G2[0], G2[1] + 70, stroke=C['ink'], sw=2, arrow="end"); c.text(G2[0] - 6, G2[1] + 80, "W", 11.5, "end", "bold")
    Z = (B2[0], G2[1])
    c.line(G2[0], G2[1], Z[0], Z[1], stroke=C['okline'], sw=2.4); c.text((G2[0] + Z[0]) / 2, G2[1] - 6, "GZ", 12, "middle", "bold", C['okline'])
    c.note(40, 20, ["Surfaced (pierces waterline):  GM = KB + BM − KG,  BM = I_wp / V,  GZ ≈ GM · sin φ   (Eq. 2.4)",
                    "Roll period:  T_roll ≈ 2π k / √(g · GM)   (Eq. 2.5)        Submerged (no waterplane): M ≡ B, require B above G"], size=11, w=820)
    return c

@fig("2.3", "hydrodynamic_fairing", "Hydrodynamic hull and fairing representation: flooded streamlined fairing over cylindrical pressure vessels, with the fixed SATCOM mast contributing frontal area")
def f():
    c = Canvas(900, 430)
    c.text(450, 26, "SIDE ELEVATION (schematic — dimensions and C_D from CAD/CFD, not yet available)", 12, "middle", "bold", C['navy'])
    for y in range(80, 400, 34):
        c.path(f"M30,{y} C200,{y} 220,{y + (1 if y < 230 else -1) * 0} 870,{y}", stroke="#90caf9", sw=0.9)
    c.path("M120,240 C120,170 210,140 330,140 L640,140 C740,140 800,190 840,240 C800,290 740,330 640,330 L330,330 C210,330 120,300 120,240 Z", fill="#ffffff", stroke=C['navy'], sw=2.2)
    c.rect(260, 195, 380, 90, fill=C['fill'], stroke=C['ink'], sw=1.5, rx=8)
    c.text(450, 245, "pressure hull ID 120 / OD 130 × L 400 mm", 12, "middle", weight="bold")
    c.rect(450, 60, 14, 82, fill="#cfd8dc", stroke=C['ink']); c.ellipse(457, 52, 28, 17, fill="#fff3e0", stroke=C['expline'], sw=1.4)
    c.text(492, 50, "fixed mast + radome: drag on every transit (§2.3)", 11, fill=C['expline'])
    c.line(40, 240, 110, 240, stroke=C['tx'], sw=2, arrow="end"); c.text(40, 230, "flow, v", 12, fill=C['tx'], weight="bold")
    c.rect(150, 336, 600, 0.1, stroke=C['grey'])
    c.note(150, 355, ["F_D = ½ ρ v² C_D A   (Eq. 2.6) — drag ∝ v²; A must include the mast/radome frontal area.",
                      "Fairing: flooded fibreglass or carbon fibre (non-pressure). Radome: GRP only — never carbon fibre (§3.8).",
                      "Thruster positions: 6 × T200 Vectored layout (Fig. 6.2) — integration into the fairing: CAD, VERIFY (MH-EVR-01)."], size=10.5, w=620)
    return c

@fig("3.1", "pressure_hull_section", "Main pressure-hull cross-section and longitudinal section (Al 6061-T6, hard-anodised)")
def f():
    c = Canvas(900, 400)
    cx, cy, ro, ri = 170, 210, 130, 120
    s = 1.15
    c.circle(cx, cy, ro * s, fill="#cfd8dc", stroke=C['ink'], sw=1.6)
    c.circle(cx, cy, ri * s, fill="#ffffff", stroke=C['ink'], sw=1.6)
    c.text(cx, 26, "END VIEW (section A–A)", 12, "middle", "bold", C['navy'])
    dim(c, cx - ri * s, cy, cx + ri * s, cy, "ID 120.00 mm")
    dim(c, cx - ro * s, cy + ro * s + 18, cx + ro * s, cy + ro * s + 18, "OD 130 mm")
    c.line(cx, cy - ri * s, cx, cy - ro * s, stroke=C['warnline'], sw=1.4); c.text(cx + 8, cy - ro * s - 6, "t = 5 mm", 11.5, fill=C['warnline'], weight="bold")
    # long section
    x0, y0, L, D = 360, 120, 470, 180
    c.text(x0 + L / 2, 26, "LONGITUDINAL SECTION (internal length 400 mm)", 12, "middle", "bold", C['navy'])
    c.rect(x0, y0, L, 8, fill="#cfd8dc", stroke=C['ink']); c.rect(x0, y0 + D - 8, L, 8, fill="#cfd8dc", stroke=C['ink'])
    c.rect(x0 - 26, y0 - 14, 30, D + 28, fill="#b0bec5", stroke=C['ink']); c.rect(x0 + L - 4, y0 - 14, 30, D + 28, fill="#b0bec5", stroke=C['ink'])
    c.text(x0 - 11, y0 + D + 30, "fwd cap", 10.5, "middle"); c.text(x0 + L + 11, y0 + D + 30, "aft cap", 10.5, "middle")
    dim(c, x0 + 4, y0 + D + 40, x0 + L - 4, y0 + D + 40, "L = 400 mm (starting length, §3.1)")
    c.text(x0 + L / 2, y0 + D / 2 - 10, "Jetson Orin Nano · Teensy 4.1 · Pixhawk 6C · Pi 4", 11, "middle", fill=C['grey'])
    c.text(x0 + L / 2, y0 + D / 2 + 8, "ESCs · PDB · battery (low) · VBE reservoir", 11, "middle", fill=C['grey'])
    c.text(x0 + L / 2, y0 + D / 2 + 26, "(sliding internal rack — layout from CAD, VERIFY fit)", 10.5, "middle", fill=C['warnline'])
    c.note(360, 352, ["Hoop yield: t_min = P·r/σ_allow = 0.65 mm  →  buckling governs: t = 5 mm (§3.1)",
                      "Design depth 100 m (P ≈ 1 MPa); proof test 1.5× = 150 m (MH-EVR-20)"], size=10.5, w=520)
    return c

@fig("3.2", "mass_properties_workflow", "SolidWorks mass-properties and dummy-water-body workflow for CG, CB and trim")
def f():
    c = Canvas(900, 470)
    steps = [("1  Assign materials to every part", "Al 6061 hull · FR4 PCBs · Cu wire · PU propellers"),
             ("2  Evaluate › Mass Properties (assembly)", "→ total mass M_AUSS and CG (X, Y, Z)"),
             ("3  Create 'displaced water' dummy body", "Intersect / Surface Knit of the outer skin"),
             ("4  Material 'Seawater' ρ = 1025 kg/m³", "→ displaced-water mass and CB (X, Y, Z)")]
    for i, (t, b) in enumerate(steps):
        c.status_box(40, 40 + i * 88, 380, 66, t, b, tsize=12.5, bsize=11)
        if i < 3: c.arrow([(230, 106 + i * 88), (230, 128 + i * 88)], net="DATA")
    c.arrow([(420, 337), (480, 337)], net="DATA")
    c.poly([(600, 290), (720, 337), (600, 384), (480, 337)], closed=True, fill="#ffffff", stroke=C['navy'], sw=1.5)
    c.text(600, 333, "Δm = m_water − M_AUSS", 11.5, "middle", "bold"); c.text(600, 349, "sign?", 11, "middle")
    c.status_box(560, 40, 320, 66, "Δm > 0: too light", "add brass/lead ballast LOW (exact Δm)", status="green", tsize=12.5, bsize=11)
    c.status_box(560, 128, 320, 66, "Δm < 0: will sink", "add syntactic foam HIGH (displacement)", status="warn", tsize=12.5, bsize=11)
    c.arrow([(600, 290), (600, 194)], net="DATA", label="< 0", lpos=(620, 240), lanchor="start")
    c.arrow([(700, 314), (760, 314), (760, 106)], net="DATA", label="> 0", lpos=(772, 250), lanchor="start")
    c.status_box(500, 410, 380, 50, "Check Z_CB > Z_CG (pitch/roll stability)", "if not: battery lower, foam higher — iterate in CAD", tsize=12, bsize=10.5)
    c.arrow([(600, 384), (600, 410)], net="DATA")
    c.note(40, 400, ["Mass properties: TBD from CAD (MH-EVR-24).", "Rev 7 figure values (18.42 kg) removed —", "not derived in any source."], size=10.5, w=330, stroke=C['warnline'])
    return c

@fig("3.3", "oring_gland", "Radial O-ring gland geometry for the 120 mm end-cap: dual 3.53 mm CS glands, extrusion gap and lead-in chamfer")
def f():
    c = Canvas(900, 470)
    c.text(450, 24, "RADIAL (PISTON) SEAL — SECTION THROUGH TUBE WALL AND END-CAP PLUG (not to scale)", 12, "middle", "bold", C['navy'])
    # tube wall
    c.rect(60, 80, 780, 50, fill="#cfd8dc", stroke=C['ink'], sw=1.5)
    c.text(450, 110, "pressure-hull tube wall · bore ID 120.00 mm", 12, "middle", weight="bold")
    c.path("M60,130 L60,130 L90,130", stroke=C['ink'])
    c.path("M60,130 L80,150", stroke=C['warnline'], sw=1.6); c.text(70, 175, "15–20° × ~3 mm", 10.5, "middle", fill=C['warnline'])
    c.text(70, 189, "lead-in chamfer", 10.5, "middle", fill=C['warnline'])
    # plug
    c.rect(130, 136, 710, 160, fill="#eceff1", stroke=C['ink'], sw=1.5)
    c.text(480, 280, "end-cap plug · OD 119.90 mm  →  diametral clearance 0.10 mm (extrusion gap)", 11.5, "middle", weight="bold")
    for gx in (300, 560):
        c.rect(gx, 136, 95, 57, fill="#ffffff", stroke=C['ink'], sw=1.4)
        c.ellipse(gx + 47, 160, 40, 26, fill="#ef6c00", stroke=C['ink'], sw=1.2)
        c.text(gx + 47, 165, "NBR 70", 10.5, "middle", fill="#ffffff", weight="bold")
    dim(c, 300, 214, 395, 214, "width 4.75 mm")
    dim(c, 410, 136, 410, 193, "depth 2.83 mm", vertical=True)
    c.text(660, 225, "groove root Ø 114.24 mm", 11, "middle", fill=C['grey'])
    c.line(130, 133, 300, 133, stroke=C['warnline'], sw=1); c.text(215, 76, "0.05 mm radial gap", 10.5, "middle", fill=C['warnline'])
    c.note(60, 320, ["Cross-section CS = 3.53 mm, Buna-N/Nitrile 70 Shore A (or Viton)",
                     "Squeeze target 20 %: 3.53 × 0.20 = 0.70 mm; gland depth = 3.53 − 0.70 = 2.83 mm  (Eq. 3.5–3.6)",
                     "As-machined check (BOM audit): radial gap 2.88 mm → squeeze 18.4 % (15–25 % OK); gland fill ≈ 72 %",
                     "Fillets: 0.5 mm at groove bottom corners, 0.2 mm break-edge at top corners",
                     "Pressure drives the O-ring to the low-pressure side wall; excessive clearance → extrusion failure",
                     "O-ring ID: select standard size giving 2–5 % stretch on the 114.24 mm root (≈108.8–112.0 mm) — VERIFY"], size=10.5, w=780)
    return c

@fig("3.4", "endcap_tierod", "Flanged end-cap and 316L tie-rod structural assembly (side elevation)")
def f():
    c = Canvas(900, 380)
    c.rect(210, 120, 480, 120, fill=C['fill'], stroke=C['ink'], sw=1.6)
    c.text(450, 185, "Al pressure-hull tube (no radial screws through wall)", 12, "middle", weight="bold")
    for x in (150, 690):
        c.rect(x, 90, 60, 180, fill="#b0bec5", stroke=C['ink'], sw=1.6)
    c.text(180, 290, "front end-cap", 11, "middle"); c.text(720, 290, "rear end-cap", 11, "middle")
    c.text(180, 304, "(flanged)", 10.5, "middle", fill=C['grey']); c.text(720, 304, "(flanged, penetrators)", 10.5, "middle", fill=C['grey'])
    for y in (100, 260):
        c.line(120, y, 780, y, stroke="#607d8b", sw=5)
        for x in (128, 772):
            c.rect(x - 8, y - 9, 16, 18, fill="#78909c", stroke=C['ink'])
    c.text(450, 92, "316L stainless threaded tie-rods × 3–4 (M6 — size to VERIFY by load calculation)", 11.5, "middle", fill=C['ink'])
    c.line(240, 180, 140, 180, stroke=C['warnline'], sw=2, arrow="end"); c.line(660, 180, 760, 180, stroke=C['warnline'], sw=2, arrow="end")
    c.text(150, 172, "internal pressure", 10.5, "start", fill=C['warnline'])
    c.note(120, 320, ["Surface hazard: heating / battery off-gassing raises internal pressure → caps can blow off without fasteners (§3.5).",
                      "Tie-rods clamp the tube between the caps; use PTFE/nylon isolating washers + Tef-Gel (galvanic isolation, BOM G72–73)."], size=10.5, w=660)
    return c

@fig("3.5", "vbe_hydraulic", "Variable Buoyancy Engine hydraulic architecture: reservoir, pump, check valve, solenoid valve, bulkhead fitting and external bladder")
def f():
    c = Canvas(900, 470)
    c.rect(30, 60, 560, 380, fill="#f7f9fc", stroke=C['ink'], sw=2, rx=10)
    c.text(40, 80, "INSIDE DRY PRESSURE HULL (≈1 atm)", 12, weight="bold", fill=C['navy'])
    c.rect(590, 60, 290, 380, fill=C['water'], stroke="none"); c.text(600, 80, "FLOODED, UNDER FAIRING", 11, weight="bold", fill=C['tx'])
    c.rect(70, 150, 140, 170, fill="#efebe9", stroke=C['ink'], sw=1.6); c.rect(72, 210, 136, 108, fill=C['oil'], stroke="none", opacity=0.6)
    c.text(140, 140, "rigid oil reservoir", 11.5, "middle", weight="bold"); c.text(140, 340, "0.8–1.0 L (BOM, TBD)", 10.5, "middle", fill=C['grey'])
    c.text(140, 360, "vented to hull air", 10.5, "middle", fill=C['grey'])
    S.motor(c, 300, 170, 22, label="P"); c.text(300, 130, "micro-gear pump M1", 11.5, "middle", weight="bold")
    c.text(300, 210, "uni/bi-directional: TBD (SAT-EVR-07)", 10.5, "middle", fill=C['warnline'])
    # check valve symbol
    c.circle(420, 170, 12, fill="#ffffff", stroke=C['ink']); c.poly([(412, 162), (428, 170), (412, 178)], closed=True, fill=C['ink'])
    c.text(420, 150, "check valve", 10.5, "middle"); c.text(420, 196, "(if required)", 10.5, "middle", fill=C['grey'])
    # solenoid valve
    c.rect(280, 330, 60, 30, fill="#ffffff", stroke=C['ink'], sw=1.4); c.poly([(280, 330), (340, 360)], stroke=C['ink']); c.poly([(280, 360), (340, 330)], stroke=C['ink'])
    c.rect(296, 362, 28, 18, fill="#e0e0e0", stroke=C['ink']); c.text(310, 400, "2/2 solenoid valve L1", 11.5, "middle", weight="bold")
    c.text(310, 416, "NC preferred (decision TBD)", 10.5, "middle", fill=C['warnline'])
    # bulkhead
    c.rect(582, 160, 16, 210, fill="#90a4ae", stroke=C['ink']); 
    c.text(530, 380, "hydraulic bulkhead", 10.5, "middle"); c.text(530, 394, "fitting ≥ 20 bar", 10.5, "middle")
    # bladder
    c.ellipse(760, 255, 90, 120, fill="#ffe0b2", stroke=C['expline'], sw=2, dash="6,4"); c.ellipse(760, 255, 60, 85, fill=C['oil'], stroke=C['ink'], sw=1.6)
    c.text(760, 250, "flexible bladder", 11.5, "middle", weight="bold"); c.text(760, 266, "NBR/PU ≥ 1.0 L", 10.5, "middle")
    c.text(760, 400, "ΔV → ΔB = ρ g ΔV", 11.5, "middle", weight="bold", fill=C['navy'])
    # pipes
    c.poly([(210, 230), (250, 230), (250, 170), (278, 170)], net="HYD", arrow="end")
    c.poly([(322, 170), (408, 170)], net="HYD", arrow="end")
    c.poly([(432, 170), (700, 170), (700, 200)], net="HYD", arrow="end")
    c.poly([(700, 310), (700, 345), (340, 345)], net="HYD", arrow="end", stroke="#8d6e63")
    c.poly([(280, 345), (180, 345), (180, 320)], net="HYD", arrow="end", stroke="#8d6e63")
    c.text(560, 116, "TO RISE: pump oil → bladder (ΔV ↑)", 11.5, "middle", weight="bold", fill=C['okline'])
    c.text(520, 338, "TO SINK: open valve; P_ext returns oil", 11.5, "middle", weight="bold", fill="#8d6e63")
    c.note(40, 448 - 18, ["Return flow requires P_ext > P_res — at Z ≈ 0 the driving pressure is small (SAT-EVR-08, Critical)."], size=10.5, w=540, stroke=C['warnline'])
    return c

@fig("3.6", "potted_penetrator", "Cross-section of a potted cable penetrator (hollow anodised-aluminium bolt, face-seal O-ring, epoxy plug)")
def f():
    c = Canvas(900, 400)
    c.rect(330, 40, 120, 300, fill="#b0bec5", stroke=C['ink'], sw=1.6)
    c.text(390, 34, "aluminium end-cap (tapped M10 × 1.5 port)", 11.5, "middle", weight="bold")
    c.rect(200, 150, 400, 80, fill="#cfd8dc", stroke=C['ink'], sw=1.6)
    c.rect(170, 135, 40, 110, fill="#90a4ae", stroke=C['ink'], sw=1.6); c.text(190, 128, "hex head", 11, "middle")
    c.rect(210, 170, 390, 40, fill="#ffe082", stroke=C['ink'], sw=1.2)
    c.text(400, 132, "potting epoxy plug: bonds to bore + conductor insulation", 10.5, "middle")
    for dy in (180, 190, 200):
        c.line(120, dy, 800, dy, stroke=["#c62828", "#212121", "#1565c0"][(dy - 180) // 10], sw=2)
    c.rect(600, 172, 200, 36, fill="#424242", stroke=C['ink']); c.text(700, 228, "cable outer jacket", 11, "middle")
    c.rect(60, 172, 110, 36, fill="#424242", stroke=C['ink']); c.text(115, 228, "inside hull", 11, "middle")
    c.text(400, 262, "jacket stripped inside the bolt bore → individual insulated wires", 10.5, "middle", fill=C['grey'])
    c.ellipse(213, 145, 6, 10, fill="#ef6c00", stroke=C['ink']); c.ellipse(213, 235, 6, 10, fill="#ef6c00", stroke=C['ink'])
    c.text(150, 300, "face-seal O-ring on spot-face (mechanical seal)", 11, "start", fill=C['expline'])
    c.line(210, 290, 213, 250, stroke=C['expline'], sw=1)
    c.note(470, 290, ["Potting: Loctite E-30CL or 3M DP420 (master) — VERIFY",
                      "immersion suitability; Blue Robotics guide uses",
                      "WetLink Thixotropic 80A (SAT-EVR-05).",
                      "Proof-test every penetrator to 150 m (1.5×)."], size=10.5, w=400)
    return c

@fig("3.7", "radome_mast_assembly", "SATCOM radome and fixed surfacing-mast assembly (Topology B): GRP radome, RockBLOCK 9603, GNSS patch, conductivity probe, nylon collar and feedline penetrator")
def f():
    c = Canvas(900, 560)
    c.path("M300,70 C300,35 500,35 500,70 L500,210 L300,210 Z", fill="#fff8e1", stroke=C['expline'], sw=4)
    c.text(520, 60, "GRP radome — dry, sealed, RF-transparent", 11.5, weight="bold", fill=C['expline'])
    c.text(520, 76, "wall ≥ 6 mm; ID ≥ ~70 mm proposed (MH-EVR-17)", 10.5, fill=C['warnline'])
    c.text(520, 92, "never carbon fibre / aluminium", 10.5, fill=C['grey'])
    c.rect(330, 120, 140, 50, fill=C['fill'], stroke=C['navy'], sw=1.4); c.text(400, 142, "RockBLOCK 9603", 11.5, "middle", "bold", C['navy']); c.text(400, 158, "45×45×15.5 mm, patch up", 10, "middle")
    c.rect(345, 82, 110, 26, fill="#e0e0e0", stroke=C['ink']); c.text(400, 100, "GNSS patch (BOM)", 10.5, "middle")
    c.text(520, 140, "patch antenna faces the sky (vehicle upright)", 10.5)
    c.rect(290, 210, 220, 22, fill="#b0bec5", stroke=C['ink']); c.text(520, 224, "base closure + radial O-ring (TBD)", 10.5)
    c.rect(360, 232, 80, 14, fill="#fafafa", stroke=C['ink']); c.text(520, 248, "nylon isolating collar (galvanic break)", 10.5)
    for px in (300, 500):
        c.line(px, 205, px - 10, 212, stroke=C['ink'], sw=2)
    c.text(285, 190, "conductivity probe (2 × 316 SS)", 10.5, "end", fill=C['tx'])
    c.rect(385, 246, 30, 200, fill="#cfd8dc", stroke=C['ink'], sw=1.4)
    c.text(520, 300, "hard-anodised 6061 mast, fixed (no sliding seal)", 10.5)
    c.text(520, 316, "~25 mm OD × 3 mm (BOM); check 50 kPa slam", 10.5)
    c.line(400, 260, 400, 440, stroke=C['tx'], sw=1.4, dash="6,3")
    c.text(410, 380, "feedline", 10.5, fill=C['tx'])
    c.rect(60, 446, 780, 80, fill=C['fill'], stroke=C['ink'], sw=1.6); c.text(450, 500, "main pressure hull — aft end-cap", 12, "middle", "bold", C['navy'])
    c.rect(385, 432, 30, 18, fill="#90a4ae", stroke=C['ink']); c.text(520, 438, "potted feedline penetrator (aft cap)", 10.5)
    c.line(80, 330, 860, 330, stroke=C['tx'], sw=1.6); c.text(90, 324, "nominal surfaced waterline", 10.5, fill=C['tx'])
    dim(c, 260, 210, 260, 330, "", vertical=True, col=C['okline']); c.text(250, 268, "≥ 300 mm", 11.5, "end", "bold", C['okline']); c.text(250, 284, "base above WL", 10.5, "end", fill=C['okline'])
    c.note(40, 40, ["Feedline cores (MH-EVR-18):", "TX, RX, 5 V, GND (master: 4)", "+ OnOff, GNSS TX/RX, probe → ≥ 8", "shielded (BOM C7) — VERIFY"], size=10.5, w=220)
    return c

if __name__ == "__main__":
    render()
