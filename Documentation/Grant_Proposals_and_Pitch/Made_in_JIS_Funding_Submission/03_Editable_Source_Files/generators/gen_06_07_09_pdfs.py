# -*- coding: utf-8 -*-
"""Deliverables 06 (Technical Overview), 07 (Progress & Achievements), and 09 (Implementation Roadmap)."""
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    DIR_UPLOAD, PROJECT, TEAM, FINANCE,
    IMG_CAD_COMPLETE, IMG_CAD_EXPLODED, IMG_CAD_PACKAGING,
    IMG_WIRING, IMG_PCB_SUB, IMG_ARCH, IMG_MECH, IMG_G01_HULL, IMG_G03_PWR, IMG_G06_NAV,
    CH_GANTT, CH_PROGRESS, CH_ENDURANCE,
    register_fonts, build_styles,
    C_NAVY, C_OCEAN, C_TEAL, C_CYAN, C_SKY, C_GOLD, C_GOLD_BG,
    C_GREEN, C_GREEN_BG, C_YELLOW, C_YELLOW_BG, C_RED, C_RED_BG,
    C_TEXT, C_MUTED, C_BORDER, C_PANEL, C_WHITE,
    HEX_NAVY, HEX_OCEAN, HEX_TEAL, HEX_GOLD, HEX_GREEN, HEX_YELLOW, HEX_RED,
    SectionBar, callout_box, kpi_strip, styled_table, make_header_footer, image_fit
)

def _banner(tag, title, sub, cw, accent=C_TEAL):
    t = Table([[Paragraph(
        f'<font name="DVB" size="7.2" color="#29B6D1">{tag}</font><br/>'
        f'<font name="DVB" size="16.5" color="#FFFFFF">{title}</font><br/>'
        f'<font name="DV" size="8.0" color="#CBD5E1">{sub}</font>',
        ParagraphStyle("bn", leading=15.5)
    )]], colWidths=[cw])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_NAVY),
        ("LINEBELOW", (0, 0), (-1, 0), 3, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 13),
        ("RIGHTPADDING", (0, 0), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 13),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
    ]))
    return t

# ---------------------------------------------------------------------------
# DELIVERABLE 06 — TECHNICAL OVERVIEW (6–7 pages)
# ---------------------------------------------------------------------------
def build_06():
    register_fonts()
    S = build_styles()
    out_pdf = os.path.join(DIR_UPLOAD, "06_AUSS_Technical_Overview.pdf")
    W, H = A4; lm = rm = 34; cw = W - lm - rm
    doc = SimpleDocTemplate(out_pdf, pagesize=A4, leftMargin=lm, rightMargin=rm, topMargin=38, bottomMargin=38,
                            title="AUSS — Technical Overview", author="Saptarshi Majumder | JISCE")
    story = []

    story.append(_banner("DELIVERABLE 06  ·  NON-CONFIDENTIAL ENGINEERING BRIEF",
                         "AUSS Technical Overview",
                         "System Architecture, Mechanical CAD R3.1, Electrical, Embedded Control, Sensors, Power & Validation Plan", cw))
    story.append(Spacer(1, 7))
    story.append(callout_box(
        "<b>Disclosure Scope:</b> This document presents AUSS system-level engineering appropriate for external funding evaluation. "
        "Proprietary firmware source code, unpublished manuscript text, detailed Gerber fabrication files, and confidential design parameters "
        "are withheld. All physical performance numbers are <i>analytical design targets</i> pending tank/proof validation.",
        cw, bg=C_SKY, border=C_TEAL, pad=6
    ))
    story.append(Spacer(1, 6))

    story.append(SectionBar("1", "OVERALL SYSTEM CONCEPT & VERIFIED SPECIFICATIONS", cw))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "AUSS is a compact, modular, 6-DOF hovering underwater vehicle featuring a dual-envelope mechanical structure: a dry, "
        "proof-testable <b>6061-T6 aluminium inner pressure hull</b> enclosed inside a hydrodynamically streamlined, flooded "
        "<b>ASA/PETG-CF outer fairing</b>. This overview reflects the funded <b>Scenario B (₹3,00,000)</b> prototype configuration "
        "while noting clean growth paths for Stage-2 onboard AI (Jetson Orin Nano 8 GB) and acoustic/recovery payloads.",
        S["body_j"]
    ))
    spec_rows = [
        [Paragraph("Subsystem", S["th"]), Paragraph("Verified Baseline Specification", S["th"]), Paragraph("Key Rating / Target", S["th"])],
        [Paragraph("<b>Outer Fairing</b>", S["td_b"]), Paragraph("Segmented flooded ASA + PETG-CF couplers (R3.1)", S["td"]), Paragraph("900 mm L × Ø160 mm OD", S["td"])],
        [Paragraph("<b>Pressure Hull</b>", S["td_b"]), Paragraph("CNC Al 6061-T6, Type III hard anodised, dual O-ring caps", S["td"]), Paragraph("Ø130/Ø120 × 5 mm × 400 mm L", S["td"])],
        [Paragraph("<b>Depth Rating</b>", S["td_b"]), Paragraph("Conditional design / hydrostatic proof test gate", S["td"]), Paragraph("100 m (SF 17.56) / 150 m proof", S["td"])],
        [Paragraph("<b>Propulsion</b>", S["td_b"]), Paragraph("6× IP68 BLDC thrusters (3 CW + 3 CCW), 6× 40A bidir. ESCs", S["td"]), Paragraph("ArduSub SUB_FRAME_VECTORED", S["td"])],
        [Paragraph("<b>DC Bus &amp; Pack</b>", S["td_b"]), Paragraph("4S6P Samsung INR18650-35E (ScB) + 60A BMS (4S10P ref)", S["td"]), Paragraph("14.4 V nom.* (11.2–16.8 V)", S["td"])],
        [Paragraph("<b>Est. Endurance*</b>", S["td_b"]), Paragraph("Analytical 80% DoD (NOT yet experimentally tested)", S["td"]), Paragraph("5–8 h hotel (4S10P) / ~2–3 h pool", S["td"])],
        [Paragraph("<b>Autopilot</b>", S["td_b"]), Paragraph("Pixhawk 6C (FMUv6C) + PM02 V3 power module", S["td"]), Paragraph("ArduSub 4.7.x · EKF3 · Depth Hold", S["td"])],
        [Paragraph("<b>Companion PC</b>", S["td_b"]), Paragraph("Raspberry Pi 4 Model B (BlueOS) + 30 m Cat6 STP tether", S["td"]), Paragraph("MAVLink + HD video to QGC", S["td"])],
        [Paragraph("<b>Safety MCU</b>", S["td_b"]), Paragraph("Teensy 4.1 + PJRC Ethernet Kit on custom PCB-02 CIB", S["td"]), Paragraph("3.3 V isolated · INA228/BME280", S["td"])],
        [Paragraph("<b>Sensors &amp; Optics</b>", S["td_b"]), Paragraph("Bar30 (MS5837-30BA), BNO085 9-DOF AHRS, BR D-01 HD cam", S["td"]), Paragraph("Separated I²C buses · USB UVC", S["td"])],
    ]
    story.append(styled_table(spec_rows, [cw*0.20, cw*0.50, cw*0.30], font_size=6.8, pad_v=3.0))
    story.append(Paragraph("<i>*Nominal DC bus: Samsung INR18650-35E is 3.6 V/cell → 14.4 V (4S). Generic 4S label of 14.8 V appears in older handbook tables; same 4S pack.</i>", S["caption"]))
    story.append(Spacer(1, 3))
    story.append(image_fit(IMG_CAD_COMPLETE, cw, 165))
    story.append(Paragraph("Figure 1: AUSS Rev R3.1 complete external &amp; X-ray CAD assembly (pre-fabrication digital model, 84 parts, 0 collisions).", S["caption"]))

    # Page 2: System Architecture + Mechanical Design
    story.append(PageBreak())
    story.append(SectionBar("2", "SYSTEM-LEVEL ARCHITECTURE", cw, C_OCEAN))
    story.append(Spacer(1, 3))
    story.append(image_fit(IMG_ARCH, cw, 175))
    story.append(Paragraph("Figure 2: Rev 8.0 functional architecture showing vehicle processors, failure-domain boundaries, Stage-2 growth paths (dashed), and topside C2.", S["caption"]))
    story.append(Spacer(1, 6))

    story.append(SectionBar("3", "MECHANICAL DESIGN & CAD REV R3.1 OVERVIEW", cw, C_OCEAN))
    story.append(Spacer(1, 3))
    story.append(Paragraph(
        "CAD Revision R3.1 directly resolves all 10 issues logged in the 30 Nov 2026 pre-fabrication audit (<code>ISS-PRE-01..10</code>): "
        "tie-rod PCD expanded from 131 → <b>140 mm</b>, end-cap flange Ø136 → <b>Ø150 mm</b>, thruster standoffs expanded to "
        "<b>R = 172 mm (horizontal) / R = 145 mm (vertical)</b> to clear the Ø160 mm fairing, and provisional buoyancy saddle pods "
        "(<code>EXT08</code>) added to address the −2.84 kgf trim deficit. Thirty-five printable part families (68 pcs) are verified "
        "manifold in STL, STEP, and 3MF formats; pressure-retaining parts remain strictly CNC-machined 6061-T6 aluminium.",
        S["body_sm"]
    ))
    story.append(Spacer(1, 3))
    story.append(image_fit(IMG_MECH, cw, 168))
    story.append(Paragraph("Figure 3: Conceptual longitudinal cross-section &amp; radial O-ring gland specification (AS568-246, NBR 70 Shore A, 18.4% squeeze, 71.5% fill).", S["caption"]))
    story.append(Spacer(1, 4))
    story.append(image_fit(IMG_CAD_PACKAGING, cw, 155))
    story.append(Paragraph("Figure 4: Internal Ø120 mm × 400 mm pressure-hull packaging schematic (zero radial clash; all rack corners ≤ R58.5 mm).", S["caption"]))

    # Page 3: Electrical & Custom PCBs
    story.append(PageBreak())
    story.append(SectionBar("4", "ELECTRICAL, POWER MANAGEMENT & CUSTOM PCB OVERVIEW", cw, C_TEAL))
    story.append(Spacer(1, 3))
    story.append(Paragraph(
        "An independent electrical &amp; wiring audit (17 Dec 2026) verified and corrected the full power, grounding, and harness topology: "
        "<b>single-point star ground (PGND/DGND)</b> at the PDB negative busbar; <b>no duplicate sensors</b>; balanced <b>3 CW + 3 CCW</b> "
        "propulsion; mandatory removal of red +5 V BEC pins on all six ESC servo plugs; <b>XT90 + 10 AWG</b> upgrade on the main high-current "
        "path; and strict separation of 3.3 V Teensy logic from the 14.4 V battery bus using Schottky/ESD clamping.",
        S["body_sm"]
    ))
    story.append(Spacer(1, 3))
    story.append(image_fit(IMG_WIRING, cw, 240))
    story.append(Paragraph("Figure 5: Audited Master Electrical Wiring &amp; Harness Diagram (17 Dec 2026). Illustrates Scenario B 4S6P path alongside Stage-2 Jetson Orin Nano / 4S10P option.", S["caption"]))
    story.append(Spacer(1, 4))
    story.append(image_fit(IMG_PCB_SUB, cw, 225))
    story.append(Paragraph("Figure 6: Custom 4-layer PCB-01 EPDB (95×110 mm, 2/1/1/2 oz Cu) &amp; PCB-02 CIB (95×110 mm, 1 oz Cu) subsystem interface, separated I²C buses, IP topology &amp; thermal/rail budget. <i>(KiCad 7 CAD: ERC=0, DRC=0; NOT yet fabricated.)</i>", S["caption"]))

    # Page 4: Embedded, Sensors, Software & Power Budget
    story.append(PageBreak())
    story.append(SectionBar("5", "EMBEDDED COMPUTING, CONTROL & SENSOR INTEGRATION", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    emb_rows = [
        [Paragraph("Layer / Node", S["th"]), Paragraph("Hardware / Interface", S["th"]), Paragraph("Primary Role &amp; Software Stack", S["th"])],
        [Paragraph("<b>Flight Control</b>", S["td_b"]), Paragraph("Pixhawk 6C (STM32H743)<br/>I²C2 → Bar30 (0x76)", S["td"]), Paragraph("ArduSub 4.7.x: EKF3 state estimation, PID depth-hold, 6-DOF vectored mixer (<code>MOT_BAT_CURR_MAX ≤ 55 A</code>).", S["td"])],
        [Paragraph("<b>Companion Router</b>", S["td_b"]), Paragraph("Raspberry Pi 4 Model B<br/>USB-C ↔ Pixhawk · Cat6 Eth", S["td"]), Paragraph("BlueOS: MAVLink router to topside QGroundControl (UDP 14550) &amp; low-latency H.264/UVC video streaming.", S["td"])],
        [Paragraph("<b>Safety Supervisor</b>", S["td_b"]), Paragraph("Teensy 4.1 + PJRC Eth.<br/>I²C → INA228 / BME280", S["td"]), Paragraph("Isolated 3.3 V health &amp; safety FSM: battery V/I monitoring, leak probe interrupt, reed switch latch, logging.", S["td"])],
        [Paragraph("<b>Topside Ground (GCS)</b>", S["td_b"]), Paragraph("Laptop (192.168.2.1)<br/>30 m Cat6 STP + Gamepad", S["td"]), Paragraph("QGroundControl 5.x + custom 36-module React/FastAPI Mission Control Dashboard + topside YOLOv8 inference.", S["td"])],
    ]
    story.append(styled_table(emb_rows, [cw*0.18, cw*0.30, cw*0.52], font_size=6.8, pad_v=3.5))
    story.append(Spacer(1, 6))

    story.append(SectionBar("6", "POWER MANAGEMENT & ENDURANCE ANALYSIS", cw, C_GOLD))
    story.append(Spacer(1, 3))
    story.append(image_fit(IMG_G03_PWR, cw, 165))
    story.append(Paragraph("Figure 7: Analytical subsystem hotel-load breakdown (49.6 W core / 75.9 W full payload) and endurance vs. propulsion demand (403 Wh usable 4S10P ref). <i>[Analytical Estimate]</i>", S["caption"]))
    story.append(Spacer(1, 3))
    story.append(image_fit(CH_ENDURANCE, cw, 152))
    story.append(Paragraph("Figure 8: Comparison of 4S10P reference vs. Scenario B 4S6P pack (302 Wh nom. / 242 Wh usable) and legacy 18 h target (~1,708 Wh required — infeasible inside Ø120 mm hull).", S["caption"]))

    # Page 5: Structural / Nav Plots + Validation Methodology
    story.append(PageBreak())
    story.append(SectionBar("7", "STRUCTURAL, NAVIGATION & RECOVERY ANALYTICAL RESULTS", cw, C_OCEAN))
    story.append(Spacer(1, 3))
    story.append(image_fit(IMG_G01_HULL, cw, 152))
    story.append(Paragraph("Figure 9: Hydrostatic pressure load vs. depth and Windenburg–Trilling buckling vs. wall thickness for Ø120 mm ID Al 6061-T6 hull. <i>[Analytical]</i>", S["caption"]))
    story.append(Spacer(1, 3))
    story.append(image_fit(IMG_G06_NAV, cw, 152))
    story.append(Paragraph("Figure 10: (a) Monte-Carlo dead-reckoning drift without DVL (12–60 m RMS over 600 m); (b) Stage-2 SBD delivery probability across retry budgets (p ≥ 0.39 for 95% within 6 retries).", S["caption"]))
    story.append(Spacer(1, 7))

    story.append(SectionBar("8", "PROPOSED TESTING & VALIDATION METHODOLOGY", cw, C_GREEN))
    story.append(Spacer(1, 4))
    val_rows = [
        [Paragraph("Test Stage", S["th"]), Paragraph("Protocol &amp; Equipment", S["th"]), Paragraph("Quantitative Pass Criterion", S["th"])],
        [Paragraph("<b>T1: Dry Bench (M1)</b>", S["td_b"]), Paragraph("Current-limited PSU (0–30 V / 10 A), DMM, oscilloscope", S["td"]), Paragraph("All rails within ±3%; zero ground-loop shorts; MAVLink &amp; Teensy heartbeat stable", S["td"])],
        [Paragraph("<b>T2: PCB Bring-Up (M2)</b>", S["td_b"]), Paragraph("EPDB/CIB populated, thermal camera/IR probe, INA228 cal.", S["td"]), Paragraph("eFuse/OVP/UVLO trip verified; INA228 error &lt;2%; ESD clamps functional", S["td"])],
        [Paragraph("<b>T3: Single-Thruster (M3)</b>", S["td_b"]), Paragraph("1× IP68 thruster + 40A ESC in test tub; clamp meter", S["td"]), Paragraph("1500 µs neutral confirmed; ESC ΔT logged; <code>MOT_BAT_CURR_MAX ≤ 55 A</code> locked", S["td"])],
        [Paragraph("<b>T4: Hydro &amp; Vacuum (M4)</b>", S["td_b"]), Paragraph("Empty hull, water-filled proof vessel, calibrated gauge", S["td"]), Paragraph("150 m (1.51 MPa) 15-min hold — zero weeping; −50 kPa 30-min vacuum &lt;0.5 kPa drop", S["td"])],
        [Paragraph("<b>T5: Controlled Tank (M6)</b>", S["td_b"]), Paragraph("Tethered pool/tank, ballast weights, QGC + Dashboard", S["td"]), Paragraph("Stable 6-DOF hover, ±5 cm depth-hold target, live HD video, leak probe DRY, power logged", S["td"])],
    ]
    story.append(styled_table(val_rows, [cw*0.23, cw*0.33, cw*0.44], font_size=6.8, pad_v=3.3))

    # Page 6: Exploded CAD & Safety Gate Summary
    story.append(PageBreak())
    story.append(SectionBar("9", "MODULAR R3.1 EXPLODED ASSEMBLY & OPEN PRE-BUILD GATES", cw, C_NAVY))
    story.append(Spacer(1, 3))
    story.append(image_fit(IMG_CAD_EXPLODED, cw, 280))
    story.append(Paragraph("Figure 11: Full 84-part AUSS Rev R3.1 exploded CAD view showing external fairing segments, internal electronics rack, PCB carriers, 6061-T6 pressure vessel, end-caps, and thruster pylons.", S["caption"]))
    story.append(Spacer(1, 6))
    story.append(callout_box(
        "<b>Pre-Energization Safety Blockers Tracked (17 Dec 2026 Audit):</b> "
        "<b>(1)</b> BV-01/MH-EVR-09: Replace PM02 XT60 with XT90+10AWG &amp; cap 55 A. "
        "<b>(2)</b> BV-03: Size pack &amp; BMS consistently (4S6P ≥48 A cont. in ScB). "
        "<b>(3)</b> MH-EVR-35: Confirm 3 CW + 3 CCW propellers in QGC. "
        "<b>(4)</b> MH-EVR-27 / ARD-V-09: Verify I²C pull-ups &amp; Pixhawk 6C SN before powering Bar30/BNO085. "
        "<b>(5)</b> D-01/05/08/20: Close shunt MPN, 4L DFM stackup &amp; GNIT review before PCB fab. "
        "<b>(6)</b> HYDRO-01: Mandatory 150 m proof test before electronics enter hull.",
        cw, bg=C_GOLD_BG, border=C_GOLD, pad=7
    ))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "<b>Technical Sign-Off &amp; Ownership:</b> Prepared from authoritative project archives (<i>AUSS-MERH-001 Rev 8.0</i>, "
        "<i>AUSS_PCB_PKG-001 Rev A</i>, <i>CAD Rev R3.1</i>, <i>Independent Electrical Audit 17 Dec 2026</i>) by "
        "<b>Saptarshi Majumder</b> (Lead, 123231202072) under <b>Dr. Moumita Pal</b> (Supervisor, HOD ECE, JISCE).",
        S["body_sm"]
    ))

    hf = make_header_footer("Technical Overview", "AUSS-MIJ-2026-D06", skip_first=True)
    doc.build(story, onFirstPage=hf, onLaterPages=hf)
    return out_pdf

# ---------------------------------------------------------------------------
# DELIVERABLE 07 — DEVELOPMENT PROGRESS & ACHIEVEMENTS (5 pages)
# ---------------------------------------------------------------------------
def build_07():
    register_fonts()
    S = build_styles()
    out_pdf = os.path.join(DIR_UPLOAD, "07_AUSS_Development_Progress_and_Achievements.pdf")
    W, H = A4; lm = rm = 34; cw = W - lm - rm
    doc = SimpleDocTemplate(out_pdf, pagesize=A4, leftMargin=lm, rightMargin=rm, topMargin=38, bottomMargin=38,
                            title="AUSS — Development Progress & Achievements", author="Saptarshi Majumder | JISCE")
    story = []

    story.append(_banner("DELIVERABLE 07  ·  DOCUMENTED EVIDENCE & MILESTONE TRACKER",
                         "Development Progress & Achievements",
                         "Transparent Record of Completed R&D, Digital Verification, Publications & Predecessor Separation (19 Dec 2026)", cw, C_GREEN))
    story.append(Spacer(1, 7))
    story.append(kpi_strip([
        ("225 pp.", "MASTER HANDBOOK", "MERH Rev 8.0 Completed", HEX_GREEN),
        ("84 Parts", "R3.1 CAD ASSEMBLY", "35 Printable Families (PASS)", HEX_TEAL),
        ("3 × 4L", "KICAD 7 PCB CAD", "0 ERC / 0 DRC (In Review)", HEX_YELLOW),
        ("10⁵/10⁵", "CODEC TEST PASS", "Python Round-Trip Exact", HEX_OCEAN),
        ("₹0 Spent", "PHYSICAL HARDWARE", "Pending Made in JIS Grant", HEX_RED),
    ], cw))
    story.append(Spacer(1, 7))

    story.append(SectionBar("1", "VERIFIED MATURITY OVERVIEW (DIGITAL VS. PHYSICAL)", cw))
    story.append(Spacer(1, 3))
    story.append(image_fit(CH_PROGRESS, cw, 185))
    story.append(Paragraph("Figure 1: Honest maturity tracker distinguishing completed desktop/CAD engineering from pending physical fabrication and wet trials.", S["caption"]))
    story.append(Spacer(1, 5))

    story.append(SectionBar("2", "MASTER ACTIVITY CLASSIFICATION REGISTER", cw, C_OCEAN))
    story.append(Spacer(1, 3))
    reg_rows = [
        [Paragraph("Activity / Work Package", S["th"]), Paragraph("Documented Evidence", S["th"]), Paragraph("Status", S["th_c"])],
        [Paragraph("Requirements &amp; Literature", S["td_b"]), Paragraph("54 IEEE refs (35 Crossref DOIs verified 02 Nov 2026); Phase I &amp; II reports", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("s1", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("Engineering Calculations", S["td_b"]), Paragraph("56-equation Python sizing suite (hull buckling, drag, power, VBE, EKF drift)", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("s2", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("System Architecture (Rev 8.0)", S["td_b"]), Paragraph("AUSS-MERH-001 Rev 8.0 (225 pp.); 77-item EVR register; ArduSub guide", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("s3", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("Component Selection &amp; BOM", S["td_b"]), Paragraph("166-line audited BOM; ScA/ScB/RevC separated; workspace cleaned of 169 RED files", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("s4", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("Electrical Wiring Audit", S["td_b"]), Paragraph("Corrected Master Wiring Diagram &amp; PCB Power/Grounding Schematic (17 Dec 2026)", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("s5", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("Mechanical CAD (Rev R3.1)", S["td_b"]), Paragraph("35 printable families (68 pcs) clean STL+STEP+3MF; 84-part assembly, 0 clashes", S["td"]), Paragraph("<b>IN PROGRESS</b><br/>(Sign-off)", ParagraphStyle("s6", parent=S["td_c"], textColor=C_YELLOW))],
        [Paragraph("Custom PCB CAD (Rev A)", S["td_b"]), Paragraph("3× 4L KiCad 7 boards (65-p pkg); ERC=0, DRC=0, parity=0; GNIT review pending", S["td"]), Paragraph("<b>IN PROGRESS</b><br/>(Review)", ParagraphStyle("s7", parent=S["td_c"], textColor=C_YELLOW))],
        [Paragraph("Mission Control Dashboard", S["td_b"]), Paragraph("36-module React/FastAPI web console; 5 simulated scenarios (scrub legacy labels)", S["td"]), Paragraph("<b>IN PROGRESS</b><br/>(Sim Only)", ParagraphStyle("s8", parent=S["td_c"], textColor=C_YELLOW))],
        [Paragraph("Institutional Guidance &amp; MoM", S["td_b"]), Paragraph("HOD approval (20 Jul 2026); MoM 16 Nov 2026; Action Plan 18 Nov; Phase II review", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("s9", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("Procurement (Wave 1–2)", S["td_b"]), Paragraph("Zero purchases executed (Budget_Dashboard = ₹0)", S["td"]), Paragraph("<b>PENDING<br/>FUNDING</b>", ParagraphStyle("s10", parent=S["td_c"], textColor=C_RED))],
        [Paragraph("CNC, 3DP &amp; PCB Fabrication", S["td_b"]), Paragraph("Awaiting grant release &amp; M0/M3 design-gate sign-offs", S["td"]), Paragraph("<b>PENDING<br/>FUNDING</b>", ParagraphStyle("s11", parent=S["td_c"], textColor=C_RED))],
        [Paragraph("150 m Proof &amp; Tank Trials", S["td_b"]), Paragraph("Test protocols &amp; validation logs drafted; 0/10 hardware tables populated", S["td"]), Paragraph("<b>PLANNED</b>", ParagraphStyle("s12", parent=S["td_c"], textColor=C_OCEAN))],
    ]
    story.append(styled_table(reg_rows, [cw*0.26, cw*0.56, cw*0.18], font_size=6.7, pad_v=2.7,
                              extra_styles=[
                                  ("BACKGROUND", (2, 1), (2, 5), C_GREEN_BG),
                                  ("BACKGROUND", (2, 6), (2, 8), C_YELLOW_BG),
                                  ("BACKGROUND", (2, 9), (2, 9), C_GREEN_BG),
                                  ("BACKGROUND", (2, 10), (2, 11), C_RED_BG),
                                  ("BACKGROUND", (2, 12), (2, 12), C_SKY),
                              ]))

    # Page 2: Visual Evidence Gallery
    story.append(PageBreak())
    story.append(SectionBar("3", "AUTHENTIC DIGITAL & DESIGN EVIDENCE GALLERY", cw))
    story.append(Spacer(1, 5))
    ev_tbl = Table([
        [image_fit(IMG_CAD_COMPLETE, cw*0.48, 155), image_fit(IMG_CAD_EXPLODED, cw*0.48, 155)],
        [Paragraph("<b>(a) CAD Rev R3.1 Complete Assembly</b><br/>900 × Ø160 mm fairing, 6061-T6 hull, 6× thrusters.", S["caption"]),
         Paragraph("<b>(b) CAD Rev R3.1 Exploded Assembly</b><br/>84-part digital build; 35 printable part families.", S["caption"])],
        [image_fit(IMG_CAD_PACKAGING, cw*0.48, 150), image_fit(IMG_WIRING, cw*0.48, 150)],
        [Paragraph("<b>(c) Internal Hull Packaging Check</b><br/>Zero radial collisions inside Ø120 × 400 mm bore.", S["caption"]),
         Paragraph("<b>(d) Audited Master Electrical Schematic</b><br/>17 Dec 2026 audit fixing star-ground &amp; protection.", S["caption"])],
    ], colWidths=[cw*0.5, cw*0.5])
    ev_tbl.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (0, 0), 0.5, C_BORDER),
        ("BOX", (1, 0), (1, 0), 0.5, C_BORDER),
        ("BOX", (0, 2), (0, 2), 0.5, C_BORDER),
        ("BOX", (1, 2), (1, 2), 0.5, C_BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(ev_tbl)
    story.append(Spacer(1, 6))
    story.append(callout_box(
        "<b>Note on Mission Control Dashboard:</b> A 36-module React/TypeScript + FastAPI + SQLite dashboard exists in the workspace "
        "running 5 synthetic scenarios (<code>AUSS-SIM-001..005</code>) with explicit <i>SIMULATED DATA — NO VEHICLE CONNECTED</i> "
        "freshness badges. Updating legacy Rev 7 demo strings (<code>VN-100</code>/<code>DVL</code>) is tracked as an open software task.",
        cw, bg=C_PANEL, border=C_OCEAN, pad=6
    ))

    # Page 3: Publications, Awards & Predecessor Separation + Development Timeline
    story.append(PageBreak())
    story.append(SectionBar("4", "PUBLICATIONS, AWARDS & IP — STRICT SEPARATION RECORD", cw, C_GOLD))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "To preserve complete academic integrity for JISCE and Made in JIS evaluators, <b>AUSS manuscripts</b> are strictly "
        "distinguished from <b>predecessor AUSD records</b> (different team co-authors, earlier concept):",
        S["body_sm"]
    ))
    story.append(Spacer(1, 3))
    pub_rows = [
        [Paragraph("ID", S["th_c"]), Paragraph("Title / Record", S["th"]), Paragraph("Project", S["th_c"]), Paragraph("Verified Status (19 Dec 2026)", S["th"])],
        [Paragraph("PUB-01", S["td_b"]), Paragraph("<i>AUSS: Architecture, Quantitative Engineering Analysis &amp; Validation Framework...</i> (20 pp., IEEEtran)", S["td"]), Paragraph("<b>AUSS</b>", S["td_c"]), Paragraph("<b>Prepared, NOT submitted</b> (02 Nov 2026). Target: <i>Engineering Research Express</i> (IOP, ₹0). NOT an IEEE publication.", S["td"])],
        [Paragraph("PUB-02", S["td_b"]), Paragraph("<i>AUSS: Development &amp; Pre-Fabrication Design Analysis...</i> (Conference draft)", S["td"]), Paragraph("<b>AUSS</b>", S["td_c"]), Paragraph("<b>Under revision, NOT submitted.</b> Venue TBC.", S["td"])],
        [Paragraph("PUB-03", S["td_b"]), Paragraph("<i>AUSD with Integrated Sonar &amp; AI-Based Threat Detection...</i> (S. Majumder, A. Das, S. Mandal, S. Biswas)", S["td"]), Paragraph("<i>AUSD<br/>(Prior)</i>", S["td_c"]), Paragraph("Presented at <b>ICICET-2026</b> (22–23 Aug 2026, Seacom Skills Univ.); proceedings unverified. Predecessor concept.", S["td"])],
        [Paragraph("AWD-01", S["td_b"]), Paragraph("<b>Best Student Project Award</b> — ICICET-2026 (Certificate of Excellence)", S["td"]), Paragraph("<i>AUSD<br/>(Prior)</i>", S["td_c"]), Paragraph("Conferred Aug 2026 (selected 05 May 2026) for <b>predecessor AUSD</b>; demonstrates prior recognition of team lead, NOT AUSS wet-test evidence.", S["td"])],
        [Paragraph("PAT-01", S["td_b"]), Paragraph("Indian Patent App. <b>202631069434 A</b> — <i>AUSD</i> (Applicants: JISCE &amp; AICTE-IDEA Lab)", S["td"]), Paragraph("<i>AUSD<br/>(Prior)</i>", S["td_c"]), Paragraph("Filed 03 Jun 2026; Published 19 Jun 2026 (Journal 25/2026). <b>NOT granted</b>; predecessor AUSD IP record.", S["td"])],
    ]
    story.append(styled_table(pub_rows, [cw*0.09, cw*0.41, cw*0.10, cw*0.40], font_size=6.6, pad_v=3.3,
                              extra_styles=[
                                  ("BACKGROUND", (2, 1), (2, 2), C_GREEN_BG),
                                  ("BACKGROUND", (2, 3), (2, 5), C_YELLOW_BG),
                              ]))
    story.append(Spacer(1, 8))

    story.append(SectionBar("5", "DOCUMENTED PROJECT TIMELINE (FEB – DEC 2026)", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    tl_rows = [
        [Paragraph("Date / Period", S["th_c"]), Paragraph("Documented Milestone", S["th"]), Paragraph("Significance", S["th"])],
        [Paragraph("Feb–Jun 2026", S["td_c"]), Paragraph("Predecessor AUSD Concept &amp; Patent Filing (202631069434 A)", S["td"]), Paragraph("Prior conceptual foundation; distinct from AUSS hardware/team", S["td"])],
        [Paragraph("20 Jul 2026", S["td_c"]), Paragraph("Official HOD Approval Application (Dr. Moumita Pal, ECE)", S["td"]), Paragraph("Formal formation of 5-member AUSS B.Tech Final Year Project team", S["td"])],
        [Paragraph("22–23 Aug 2026", S["td_c"]), Paragraph("ICICET-2026 Presentation &amp; Best Student Project Award (AUSD)", S["td"]), Paragraph("External academic recognition of predecessor concept", S["td"])],
        [Paragraph("01–02 Nov 2026", S["td_c"]), Paragraph("MERH Rev 8.0 Handbook + 20-p IEEEtran Draft + Crossref Verification", S["td"]), Paragraph("Quantitative 56-equation baseline &amp; 54 verified references locked", S["td"])],
        [Paragraph("16–18 Nov 2026", S["td_c"]), Paragraph("Official MoM, Pro-Chancellor Advisory &amp; Action Plan + PCB Rev A", S["td"]), Paragraph("Institutional funding pathway identified; KiCad 7 PCBs complete CAD", S["td"])],
        [Paragraph("30 Nov 2026", S["td_c"]), Paragraph("Pre-Fabrication CAD R3 Audit (ISS-PRE-01..10 Logged)", S["td"]), Paragraph("Prevented machining errors (PCD, fairing clash, −2.84 kgf trim)", S["td"])],
        [Paragraph("15 Dec 2026", S["td_c"]), Paragraph("CAD Revision R3.1 Modular 3D Printing Package", S["td"]), Paragraph("35 clean printable part families / 68 pcs, 84-part assembly PASS", S["td"])],
        [Paragraph("17 Dec 2026", S["td_c"]), Paragraph("Phase II Submission, 169-File Cleanup, BOM &amp; Electrical Audits", S["td"]), Paragraph("Clean authoritative baseline; ScA/ScB/RevC separated transparently", S["td"])],
        [Paragraph("19 Dec 2026", S["td_c"]), Paragraph("Made in JIS Funding Application Package (₹3,00,000)", S["td"]), Paragraph("Full submission kit prepared to unlock physical prototype phase", S["td"])],
    ]
    story.append(styled_table(tl_rows, [cw*0.16, cw*0.44, cw*0.40], font_size=6.7, pad_v=3.0))
    story.append(Spacer(1, 7))
    story.append(SectionBar("6", "REMAINING DEVELOPMENT ACTIVITIES (POST-FUNDING)", cw, C_RED))
    story.append(Spacer(1, 3))
    rem = [
        "<b>Immediate (Pre-Purchase):</b> Close GNIT external PCB review (Prof. Barnali Kundu), finalize D-01/D-05/D-08/D-20, collect 3 domestic vendor quotes per major line, confirm R3.1 drawing tolerances, scrub stale VN-100/DVL strings from dashboard demo.",
        "<b>Hardware Phase (24 Weeks from W0):</b> Wave 1 bench &amp; 4L PCB fab → M3 single-thruster thermal/current test → Wave 2 thrusters, 4S6P pack &amp; CNC 6061-T6 hull → M4 150 m proof &amp; −50 kPa vacuum test → Full integration, tank trials, B.Tech thesis &amp; IOP <i>ERX</i> journal submission.",
    ]
    for r in rem:
        story.append(Paragraph(f"• {r}", S["bullet"]))

    hf = make_header_footer("Development Progress & Achievements", "AUSS-MIJ-2026-D07", skip_first=True)
    doc.build(story, onFirstPage=hf, onLaterPages=hf)
    return out_pdf

# ---------------------------------------------------------------------------
# DELIVERABLE 09 — IMPLEMENTATION & MILESTONE ROADMAP (3–4 pages)
# ---------------------------------------------------------------------------
def build_09():
    register_fonts()
    S = build_styles()
    out_pdf = os.path.join(DIR_UPLOAD, "09_AUSS_Implementation_and_Milestone_Roadmap.pdf")
    W, H = A4; lm = rm = 34; cw = W - lm - rm
    doc = SimpleDocTemplate(out_pdf, pagesize=A4, leftMargin=lm, rightMargin=rm, topMargin=38, bottomMargin=38,
                            title="AUSS — Implementation & Milestone Roadmap", author="Saptarshi Majumder | JISCE")
    story = []

    story.append(_banner("DELIVERABLE 09  ·  24-WEEK EXECUTION & SAFETY-GATE PLAN",
                         "Implementation & Milestone Roadmap",
                         "Conditional on Grant Release (W0) · 12 Work Packages · 2 Hard Safety Gates · 3 Funding Tranches (₹3,00,000)", cw, C_OCEAN))
    story.append(Spacer(1, 7))
    story.append(kpi_strip([
        ("24 Weeks", "TOTAL DURATION", "From Funding Release (W0)", HEX_NAVY),
        ("12 WPs", "WORK PACKAGES", "WP1 through WP12", HEX_OCEAN),
        ("2 Gates", "HARD HOLD GATES", "M3 (≤55 A) & M4 (150 m)", HEX_RED),
        ("3 Tranches", "FUNDING RELEASE", "40% / 40% / 20% Plan", HEX_GOLD),
        ("₹3,00,000", "TOTAL BUDGET", "Scenario B Prototype", HEX_TEAL),
    ], cw))
    story.append(Spacer(1, 6))
    story.append(image_fit(CH_GANTT, cw, 245))
    story.append(Paragraph("Figure 1: AUSS 24-week Gantt schedule showing parallel execution, critical safety hold gates, and milestone-linked funding tranches.", S["caption"]))
    story.append(Spacer(1, 4))
    story.append(callout_box(
        "<b>Why Relative Weeks (W0–W24)?</b> Because physical procurement has NOT yet started (₹0 spent), anchoring the schedule to "
        "<b>Grant Release Week W0</b> avoids fabricated completion dates while providing an auditable, realistic execution timeline.",
        cw, bg=C_SKY, border=C_TEAL, pad=6
    ))

    # Page 2: Detailed Work Package Matrix & Dependencies
    story.append(PageBreak())
    story.append(SectionBar("1", "DETAILED WORK PACKAGE SCHEDULE, DEPENDENCIES & DELIVERABLES", cw))
    story.append(Spacer(1, 4))
    wp_rows = [
        [Paragraph("WP", S["th_c"]), Paragraph("Work Package Name", S["th"]), Paragraph("Dur.", S["th_c"]), Paragraph("Depends On", S["th_c"]), Paragraph("Key Deliverable &amp; Acceptance Output", S["th"])],
        [Paragraph("WP1", S["td_b"]), Paragraph("Vendor Quotes, R3.1 &amp; PCB Review (M0)", S["td"]), Paragraph("W0–2<br/>(2 wk)", S["td_c"]), Paragraph("Grant W0", S["td_c"]), Paragraph("3 quotes/item, R3.1 drawing freeze, GNIT review closed", S["td"])],
        [Paragraph("WP2", S["td_b"]), Paragraph("Wave 1 Procurement (Core Bench)", S["td"]), Paragraph("W1–4<br/>(3 wk)", S["td_c"]), Paragraph("WP1", S["td_c"]), Paragraph("Pixhawk 6C, RPi 4, Teensy+PJRC, Bar30, BNO085, 1× M3 unit", S["td"])],
        [Paragraph("WP3", S["td_b"]), Paragraph("Dry Bench Bring-Up &amp; ArduSub (M1)", S["td"]), Paragraph("W2–7<br/>(5 wk)", S["td_c"]), Paragraph("WP2", S["td_c"]), Paragraph("Current-limited power-up, BlueOS/ArduSub/QGC link verified", S["td"])],
        [Paragraph("WP4", S["td_b"]), Paragraph("Custom 4L PCB Fab, Assembly &amp; Test", S["td"]), Paragraph("W3–8<br/>(5 wk)", S["td_c"]), Paragraph("WP1", S["td_c"]), Paragraph("EPDB+CIB assembled; eFuse/INA228/UVLO bench pass", S["td"])],
        [Paragraph("WP5", S["td_b"]), Paragraph("Sensors, D-01 Cam &amp; Tether (M2)", S["td"]), Paragraph("W5–10<br/>(5 wk)", S["td_c"]), Paragraph("WP3, WP4", S["td_c"]), Paragraph("Bar30, BNO085, HD video &amp; 30 m Cat6 tether verified dry", S["td"])],
        [Paragraph("WP6", S["td_b"]), Paragraph("<b>Single-Thruster Tank Gate (M3 ★)</b>", S["td_b"]), Paragraph("W8–12<br/>(4 wk)", S["td_c"]), Paragraph("WP2, WP3", S["td_c"]), Paragraph("1× thruster/ESC curve, ΔT rise, 55 A firmware cap locked", S["td"])],
        [Paragraph("WP7", S["td_b"]), Paragraph("Wave 2 Procurement (Batch)", S["td"]), Paragraph("W11–14<br/>(3 wk)", S["td_c"]), Paragraph("<b>WP6 Gate</b>", S["td_c"]), Paragraph("5× thrusters/ESCs, 4S6P pack + 60A BMS, 4× WetLink M10", S["td"])],
        [Paragraph("WP8", S["td_b"]), Paragraph("6061-T6 CNC Hull, Anodising &amp; 3DP", S["td"]), Paragraph("W10–15<br/>(5 wk)", S["td_c"]), Paragraph("WP1", S["td_c"]), Paragraph("Machined/anodised hull &amp; caps; ASA fairing printed (IDEA Lab)", S["td"])],
        [Paragraph("WP9", S["td_b"]), Paragraph("<b>150 m Hydro Proof &amp; Vacuum (M4 ★)</b>", S["td_b"]), Paragraph("W14.5–18<br/>(3.5 wk)", S["td_c"]), Paragraph("WP8", S["td_c"]), Paragraph("1.51 MPa proof PASS (0 weeping) &amp; −50 kPa vacuum hold PASS", S["td"])],
        [Paragraph("WP10", S["td_b"]), Paragraph("Full Assembly, Ballast &amp; Dry Check (M5)", S["td"]), Paragraph("W16–20<br/>(4 wk)", S["td_c"]), Paragraph("WP7, WP9", S["td_c"]), Paragraph("Electronics loaded; +2–5 N positive trim; full checklist signed", S["td"])],
        [Paragraph("WP11", S["td_b"]), Paragraph("Controlled Tank Trials &amp; Evaluation", S["td"]), Paragraph("W19.5–22.5<br/>(3 wk)", S["td_c"]), Paragraph("WP10", S["td_c"]), Paragraph("Depth-hold PID log, HD video, topside YOLOv8 demo, power log", S["td"])],
        [Paragraph("WP12", S["td_b"]), Paragraph("Final Thesis, Paper &amp; Audit (M6)", S["td"]), Paragraph("W20–24<br/>(4 wk)", S["td_c"]), Paragraph("WP11", S["td_c"]), Paragraph("B.Tech thesis, IOP <i>ERX</i> submission, GST invoice closeout", S["td"])],
    ]
    story.append(styled_table(wp_rows, [cw*0.07, cw*0.30, cw*0.10, cw*0.11, cw*0.42], font_size=6.6, pad_v=3.0,
                              extra_styles=[("BACKGROUND", (0, 6), (-1, 6), C_GOLD_BG),
                                            ("BACKGROUND", (0, 9), (-1, 9), C_RED_BG)]))
    story.append(Spacer(1, 8))

    story.append(SectionBar("2", "FUNDING-LINKED MILESTONES & GOVERNANCE CHECKPOINTS", cw, C_GOLD))
    story.append(Spacer(1, 4))
    fg_rows = [
        [Paragraph("Tranche &amp; Amount", S["th"]), Paragraph("Triggering Milestone", S["th"]), Paragraph("Verification Evidence Submitted to JISCE", S["th"])],
        [Paragraph("<b>Tranche 1 — ₹1,20,000</b><br/>(40% of Grant)", S["td_b"]), Paragraph("Grant Sanction (W0) &amp; WP1 Completion", S["td"]), Paragraph("Approved vendor quotations, frozen R3.1 mechanical drawings, signed MoM / PCB review initiation.", S["td"])],
        [Paragraph("<b>Tranche 2 — ₹1,20,000</b><br/>(40% of Grant)", S["td_b"]), Paragraph("<b>M3 Hold Gate (W12)</b><br/>Single-Thruster &amp; Dry Bench Pass", S["td"]), Paragraph("Tranche 1 GST invoices, oscilloscope/bench power log, M3 current/thermal report (≤55 A cap confirmed).", S["td"])],
        [Paragraph("<b>Tranche 3 — ₹60,000</b><br/>(20% of Grant)", S["td_b"]), Paragraph("<b>M4 Safety Gate (W18)</b><br/>150 m Hydro Proof &amp; Vacuum Pass", S["td"]), Paragraph("Tranche 2 GST invoices, pressure-gauge proof log / photos, −50 kPa 30-min vacuum decay record.", S["td"])],
        [Paragraph("<b>Final Closeout</b><br/>(End of W24)", S["td_b"]), Paragraph("<b>M6 Final Demo &amp; Handover</b>", S["td"]), Paragraph("Tank demo video, validation report, full audited GST ledger, unspent reserve refund (if any), thesis &amp; asset register.", S["td"])],
    ]
    story.append(styled_table(fg_rows, [cw*0.23, cw*0.27, cw*0.50], font_size=6.8, pad_v=4.0))
    story.append(Spacer(1, 8))

    story.append(SectionBar("3", "CRITICAL-PATH CONTINGENCY BUFFERS", cw, C_OCEAN))
    story.append(Spacer(1, 3))
    pts = [
        "<b>Import Customs Lead Time (Bar30 / D-01 / WetLink):</b> Order in Week 1–2 immediately after W0; retain domestic IMX322 backup camera if D-01 customs slip past Week 8.",
        "<b>Custom PCB Schedule Slip:</b> Commercial 100A PDB (A-14) stays on bench so Pixhawk/thruster/tank tests proceed uninterrupted while any PCB respin finishes.",
        "<b>Academic Calendar Buffers:</b> 24-week roadmap fits comfortably across final-semester capstone work, with parallel fabrication (WP8) overlapping software/bench testing (WP3–WP6).",
    ]
    for p in pts:
        story.append(Paragraph(f"• {p}", S["bullet"]))

    hf = make_header_footer("Implementation & Milestone Roadmap", "AUSS-MIJ-2026-D09", skip_first=True)
    doc.build(story, onFirstPage=hf, onLaterPages=hf)
    return out_pdf

if __name__ == "__main__":
    print("Wrote:", build_06())
    print("Wrote:", build_07())
    print("Wrote:", build_09())
