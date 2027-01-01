# -*- coding: utf-8 -*-
"""Deliverable 03: Detailed Funding Proposal (PDF ~14 pages + editable DOCX) covering all 23 sections."""
import os, sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    DIR_UPLOAD, DIR_EDITABLE, PROJECT, TEAM, FINANCE, UPGRADE_ITEMS,
    BUDGET_CATEGORIES_3L,
    IMG_CAD_COMPLETE, IMG_CAD_EXPLODED, IMG_CAD_PACKAGING,
    IMG_WIRING, IMG_ARCH, IMG_MECH, IMG_G01_HULL, IMG_G03_PWR, IMG_G06_NAV,
    CH_BUDGET_COMP, CH_BUDGET_DONUT, CH_BRIDGE, CH_GANTT, CH_PROGRESS, CH_ENDURANCE,
    fmt_inr, register_fonts, build_styles,
    C_NAVY, C_OCEAN, C_TEAL, C_CYAN, C_SKY, C_GOLD, C_GOLD_BG,
    C_GREEN, C_GREEN_BG, C_YELLOW, C_YELLOW_BG, C_RED, C_RED_BG,
    C_TEXT, C_MUTED, C_BORDER, C_PANEL, C_WHITE,
    HEX_NAVY, HEX_OCEAN, HEX_TEAL, HEX_GOLD, HEX_GREEN, HEX_YELLOW, HEX_RED, HEX_CYAN, HEX_MUTED,
    SectionBar, callout_box, kpi_strip, styled_table, make_header_footer, image_fit
)

def draw_cover_bg(canvas, doc):
    """Full-bleed dark ocean executive cover page."""
    w, h = A4
    canvas.saveState()
    # Deep navy full background
    canvas.setFillColor(C_NAVY)
    canvas.rect(0, 0, w, h, stroke=0, fill=1)
    # Subtle ocean gradient bands at top/bottom
    canvas.setFillColor(colors.HexColor("#0F2D52"))
    canvas.rect(0, h - 250, w, 250, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#0A1A30"))
    canvas.rect(0, 0, w, 130, stroke=0, fill=1)
    # Diagonal geometric teal accent ribbon
    canvas.setFillColor(C_TEAL)
    p = canvas.beginPath()
    p.moveTo(0, h - 256); p.lineTo(w, h - 256); p.lineTo(w, h - 250); p.lineTo(0, h - 250); p.close()
    canvas.drawPath(p, stroke=0, fill=1)
    # Left gold vertical bar
    canvas.setFillColor(C_GOLD)
    canvas.rect(0, 0, 10, h, stroke=0, fill=1)
    # Subtle sonar rings (aesthetic engineering motif)
    canvas.setStrokeColor(colors.HexColor("#1C4570"))
    canvas.setLineWidth(0.7)
    for r in (90, 140, 190, 240):
        canvas.circle(w - 60, h - 120, r, stroke=1, fill=0)
    # Bottom accent line
    canvas.setFillColor(C_CYAN)
    canvas.rect(36, 128, w - 72, 1.5, stroke=0, fill=1)
    canvas.restoreState()

def build_pdf():
    register_fonts()
    S = build_styles()
    out_pdf = os.path.join(DIR_UPLOAD, "03_AUSS_Detailed_Funding_Proposal.pdf")
    W, H = A4
    lm, rm = 38, 38
    cw = W - lm - rm

    doc = SimpleDocTemplate(
        out_pdf, pagesize=A4,
        leftMargin=lm, rightMargin=rm, topMargin=40, bottomMargin=40,
        title="AUSS — Detailed Innovation & Institutional Funding Proposal",
        author="Saptarshi Majumder | JIS College of Engineering",
    )

    story = []

    # ================== PAGE 1: COVER PAGE (Section 1) ==================
    story.append(Spacer(1, 38))
    story.append(Paragraph(
        f'<font name="DVB" size="8.5" color="#29B6D1">MADE IN JIS INNOVATION &amp; FUNDING PLATFORM  ·  INSTITUTIONAL GRANT PROPOSAL</font>',
        ParagraphStyle("cov_tag", leading=12)
    ))
    story.append(Spacer(1, 14))
    story.append(Paragraph(
        '<font name="DVB" size="34" color="#FFFFFF">AUSS</font>',
        ParagraphStyle("cov_big", leading=38)
    ))
    story.append(Paragraph(
        '<font name="DVB" size="18.5" color="#E6F4F8">Autonomous Underwater<br/>Surveillance Submarine</font>',
        ParagraphStyle("cov_sub", leading=23)
    ))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        '<font name="DV" size="10.2" color="#CBD5E1">Detailed Technology Innovation &amp; Prototype Development Funding Proposal<br/>'
        'An Indigenous, Modular, 6-DOF Underwater Robotic Platform for Inspection,<br/>'
        'Environmental Monitoring &amp; Applied Research</font>',
        ParagraphStyle("cov_desc", leading=15)
    ))
    story.append(Spacer(1, 22))

    # Cover CAD visual in clean white frame
    cad_card = Table([[image_fit(IMG_CAD_COMPLETE, cw - 36, 205)]], colWidths=[cw])
    cad_card.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_WHITE),
        ("BOX", (0, 0), (-1, -1), 1.5, C_CYAN),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(cad_card)
    story.append(Paragraph(
        '<font name="DVI" size="7.2" color="#94A3B8">Authentic AUSS Mechanical CAD Revision R3.1 — 84-part digital assembly (0 collisions). Pre-fabrication design; not built hardware.</font>',
        ParagraphStyle("cov_cap", alignment=TA_CENTER, spaceBefore=4, spaceAfter=18)
    ))

    # Prominent Funding Ask Card on Cover
    ask_tbl = Table([[
        Paragraph(
            '<font name="DVB" size="7.8" color="#F5B041">REVISED FUNDING REQUEST</font><br/>'
            '<font name="DVB" size="24" color="#FFFFFF">₹3,00,000</font><br/>'
            '<font name="DV" size="7.6" color="#CBD5E1">Three Lakh Rupees · Scenario B Enhanced Prototype</font>',
            ParagraphStyle("ak1", leading=24)
        ),
        Paragraph(
            '<font name="DVB" size="7.8" color="#29B6D1">KEY DESIGN PARAMETERS</font><br/>'
            '<font name="DV" size="7.6" color="#E6F4F8">'
            '• 14.4 V DC 4S Li-ion Bus (11.2–16.8 V)<br/>'
            '• 5–8 h Analytical Hotel Endurance (4S10P)<br/>'
            '• 6061-T6 Hull: 100 m Design / 150 m Proof<br/>'
            '• + ₹65,900 Borrowed JISCE Lab Tools (@ ₹0)</font>',
            ParagraphStyle("ak2", leading=12.5)
        ),
    ]], colWidths=[cw * 0.50, cw * 0.50])
    ask_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#123055")),
        ("BOX", (0, 0), (-1, -1), 1.0, C_GOLD),
        ("LINEBEFORE", (1, 0), (1, 0), 0.7, C_TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(ask_tbl)
    story.append(Spacer(1, 96))

    # Bottom cover metadata
    story.append(Paragraph(
        f'<font name="DVB" size="9.0" color="#FFFFFF">{PROJECT["institution"]}</font><br/>'
        f'<font name="DV" size="7.8" color="#CBD5E1">{PROJECT["department"]}  ·  {PROJECT["programme"]}</font><br/>'
        f'<font name="DV" size="7.5" color="#94A3B8"><b>Team Lead:</b> {PROJECT["team_lead"]} ({PROJECT["team_lead_roll"]})  |  '
        f'<b>Supervisor:</b> {PROJECT["supervisor"]} (HOD, ECE)</font><br/>'
        f'<font name="DV" size="7.3" color="#94A3B8">Doc Code: AUSS-MIJ-2026-D03  |  Prepared: {PROJECT["date_prepared"]}  |  Team Size: {PROJECT["team_size"]} Students</font>',
        ParagraphStyle("cov_ft", leading=12.0)
    ))

    # ================== PAGE 2: CONTENTS & SECTION 2 EXEC SUMMARY ==================
    story.append(PageBreak())
    story.append(SectionBar("—", "PROPOSAL CONTENTS & NAVIGATION GUIDE", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    toc_pairs = [
        ("01", "Cover Page", "1", "13", "Comparison with Existing Technologies", "9"),
        ("02", "Executive Summary", "2", "14", "Prototype Development Methodology", "9"),
        ("03", "Background and Motivation", "3", "15", "Implementation Roadmap (24 Weeks)", "10"),
        ("04", "Problem Statement", "3", "16", "Detailed Financial Requirement (₹3L)", "11"),
        ("05", "Need and Significance", "3", "17", "Funding Utilisation & Tranche Plan", "12"),
        ("06", "Project Objectives", "4", "18", "Expected Outcomes & Deliverables", "12"),
        ("07", "Proposed Technological Solution", "4", "19", "Commercialisation Potential", "13"),
        ("08", "System Architecture Overview", "5", "20", "Risk Assessment and Mitigation", "13"),
        ("09", "Innovation & Differentiating Features", "6", "21", "Institutional Benefits to JIS Group", "14"),
        ("10", "Engineering Feasibility Analysis", "6", "22", "Project Team and Supervisor", "14"),
        ("11", "Current Development Progress", "7", "23", "Conclusion & Formal Funding Request", "15"),
        ("12", "Potential Applications & Beneficiaries", "8", "—", "Integrity & Source Separation Notice", "15"),
    ]
    toc_rows = [[Paragraph("Sec", S["th_c"]), Paragraph("Section Title", S["th"]), Paragraph("Pg", S["th_c"]),
                 Paragraph("Sec", S["th_c"]), Paragraph("Section Title", S["th"]), Paragraph("Pg", S["th_c"])]]
    for a, b, c, d, e, f in toc_pairs:
        toc_rows.append([Paragraph(a, S["td_c"]), Paragraph(b, S["td"]), Paragraph(c, S["td_c"]),
                         Paragraph(d, S["td_c"]), Paragraph(e, S["td"]), Paragraph(f, S["td_c"])])
    story.append(styled_table(toc_rows, [cw*0.06, cw*0.38, cw*0.06]*2, font_size=6.8, pad_v=2.3, pad_h=4))
    story.append(Spacer(1, 10))

    story.append(SectionBar("2", "EXECUTIVE SUMMARY", cw))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "<b>AUSS (Autonomous Underwater Surveillance Submarine)</b> is an indigenous, modular, six-degree-of-freedom (6-DOF) "
        "underwater robotic prototype engineered by a five-member final-year B.Tech Electronics and Communication Engineering (ECE) "
        "team at <b>JIS College of Engineering, Kalyani (JIS Group)</b>, under the supervision of <b>Dr. Moumita Pal</b> "
        "(Associate Professor &amp; Head of Department, ECE). The project directly targets India's affordability gap in underwater "
        "inspection, harbour monitoring, environmental surveying, and applied robotics education—domains currently dominated by "
        "hazardous manual diving or imported Remotely Operated Vehicles (ROVs) and Autonomous Underwater Vehicles (AUVs) costing ₹20–50 lakh or more.",
        S["body_j"]
    ))
    story.append(Paragraph(
        "Unlike hobby-grade prototypes that omit structural mechanics, electrical protection, or failure isolation, AUSS has been "
        "engineered through a <b>verification-gated pre-fabrication methodology</b>: 56 analytical engineering equations, a 6061-T6 "
        "aluminium pressure hull sized against elastic buckling (SF 17.56 at 100 m), an 84-part R3.1 mechanical CAD assembly with "
        "35 custom printable part families (zero digital collisions), KiCad 7 layouts for three custom 4-layer PCBs (0 ERC/DRC errors), "
        "a PC-verified telemetry codec (100,000/100,000 exact round-trips), and a simulated Mission Control web dashboard. "
        "<b>Current spend on physical hardware is ₹0.00</b>—no hardware has been procured, fabricated, or wet-tested yet.",
        S["body_j"]
    ))
    story.append(Spacer(1, 5))
    story.append(kpi_strip([
        ("₹3,00,000", "FUNDING REQUEST", "Scenario B Prototype", HEX_TEAL),
        ("+₹70,000", "ABOVE ~₹2.30L BASE", "Exact ScB Δ: +₹71,164", HEX_GOLD),
        ("14.4 V DC", "NOMINAL 4S BUS", "11.2–16.8 V Operating", HEX_NAVY),
        ("5–8 h*", "HOTEL ENDURANCE", "*4S10P Est., 0 Prop.", HEX_OCEAN),
        ("24 Weeks", "DELIVERY ROADMAP", "3 Milestone Tranches", HEX_GREEN),
    ], cw))
    story.append(Spacer(1, 6))
    story.append(callout_box(
        "<b>Core Funding Proposition:</b> While the earlier rounded project baseline was ~<b>₹2,30,000</b> (Scenario A verified "
        "domestic build: <b>₹2,28,836.50</b>), this proposal requests <b>₹3,00,000</b> from Made in JIS to execute "
        "<b>Scenario B (Enhanced Research Prototype)</b>: upgrading flight control to Pixhawk 6C, subsea optics to Blue Robotics D-01, "
        "custom 4-layer EPDB+CIB PCBs, four factory WetLink M10 penetrators, a 4S6P Samsung 35E battery pack, and deterministic Teensy "
        "Ethernet—supported by <b>₹65,900</b> in borrowed JISCE/AICTE IDEA Lab tools at <b>₹0 cash outlay</b>. "
        "All historical budgets (including the superseded ₹20.08L defense-sonar BOM) are preserved separately and excluded from this ask.",
        cw, bg=C_SKY, border=C_TEAL, pad=7
    ))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "<b>Strict Status Disclosure:</b> All depth, endurance, and thrust values reported in this proposal are <i>design targets "
        "and analytical estimates</i> unless explicitly marked as PC-verified or CAD-verified. No underwater operation is claimed. "
        "Funding will unlock physical procurement, 150 m hydrostatic proof testing, and controlled tank validation over 24 weeks from "
        "grant release (W0).",
        S["body_sm"]
    ))

    # ================== PAGE 3: SECTIONS 3, 4, 5 ==================
    story.append(PageBreak())
    story.append(SectionBar("3", "BACKGROUND AND MOTIVATION", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "India possesses over 7,500 km of coastline, 12 major and 200+ non-major ports, thousands of large dams, extensive river "
        "navigation channels, bridge piers, subsea pipelines, and a rapidly growing aquaculture sector. Safe, periodic inspection of "
        "these submerged assets is essential for preventing structural failure, environmental contamination, and maritime hazards. "
        "Yet routine underwater assessment in India still depends heavily on commercial divers operating under poor visibility, strong "
        "currents, and physiological risk—or on costly imported ROV/AUV systems beyond the reach of academic institutions, municipal "
        "utilities, and domestic SMEs.",
        S["body_j"]
    ))
    story.append(Paragraph(
        "Motivated by the national vision of <i>Atmanirbhar Bharat</i> in deep-tech robotics and leveraging the multidisciplinary "
        "fabrication ecosystem of the <b>AICTE IDEA Lab at JIS College of Engineering</b>, our team initiated AUSS to answer a "
        "practical engineering question: <i>Can a rigorously calculated, modular, fault-isolated underwater surveillance submarine "
        "be built indigenously within a ₹3 lakh institutional prototype budget—without compromising pressure safety or research extensibility?</i>",
        S["body_j"]
    ))
    story.append(Spacer(1, 6))

    story.append(SectionBar("4", "PROBLEM STATEMENT", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    prob_rows = [
        [Paragraph("Technical / Market Challenge", S["th"]), Paragraph("Quantified Physics / Impact", S["th"]), Paragraph("Design Consequence for AUSS", S["th"])],
        [Paragraph("<b>RF Signal Opacity</b>", S["td_b"]), Paragraph("Seawater attenuates 1.621 GHz RF at <b>534.7–864.4 dB/m</b> (σ = 3–5 S/m; 100 dB skin depth ≈ 14.2 cm).", S["td"]), Paragraph("No GPS or Wi-Fi underwater; necessitates tether for live HD video &amp; surfaced GNSS reset in future autonomous mode.", S["td"])],
        [Paragraph("<b>Hydrostatic Collapse</b>", S["td_b"]), Paragraph("Pressure rises <b>~100.4 mbar/m</b> (1.005 MPa @ 100 m; 1.508 MPa @ 150 m proof).", S["td"]), Paragraph("Thin yield-only shells (0.65 mm) buckle at 2–12 m. Requires 5 mm 6061-T6 wall + 150 m hydrostatic proof gate.", S["td"])],
        [Paragraph("<b>Cost vs. Capability Gap</b>", S["td_b"]), Paragraph("Imported research ROVs/AUVs cost <b>₹20–50 lakh+</b> plus ~44% import duties/freight.", S["td"]), Paragraph("Modular COTS + domestic CNC/PCB + 3D-printed hybrid cuts prototype cost to ₹3,00,000.", S["td"])],
        [Paragraph("<b>Single-Point Failures</b>", S["td_b"]), Paragraph("Low-cost ROV conversions share one companion PC for telemetry, vision &amp; safety.", S["td"]), Paragraph("Isolated Teensy 4.1 safety supervisor &amp; custom 4L EPDB/CIB PCBs protect recovery functions.", S["td"])],
        [Paragraph("<b>Energy &amp; Visibility Limits</b>", S["td_b"]), Paragraph("Compact hulls restrict battery Wh; turbid water limits optical range to metres.", S["td"]), Paragraph("Low-light HD camera + dimmable LED + honest endurance envelopes (5–8 h hotel; 1.4–5.1 h w/ prop.).", S["td"])],
    ]
    story.append(styled_table(prob_rows, [cw*0.24, cw*0.36, cw*0.40], font_size=6.9, pad_v=3.5))
    story.append(Spacer(1, 7))

    story.append(SectionBar("5", "NEED AND SIGNIFICANCE", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    need_pts = [
        "<b>Worker Safety:</b> Reduces human diver exposure to contaminated intakes, confined culverts, low-visibility harbour walls, and high-current bridge piers.",
        "<b>Economic Accessibility:</b> Demonstrates that an inspection-capable, proof-tested 6-DOF underwater platform can be fabricated for ~10–15% of imported research-ROV pricing.",
        "<b>Academic &amp; Workforce Capability:</b> Trains B.Tech students across five integrated disciplines—pressure-vessel mechanics, power electronics, embedded real-time control, computer vision, and full-stack telemetry.",
        "<b>Open Modular Foundation:</b> Creates a durable institutional testbed at JISCE capable of hosting future student cohorts, sensor payloads, and externally funded R&amp;D (DST, iDEX, CSR, port authorities).",
        "<b>Pre-Procurement Discipline:</b> Demonstrates institutional financial responsibility by resolving buckling, current-surge, CAD clash, and electrical-isolation issues digitally <i>before</i> funds are spent.",
    ]
    for pt in need_pts:
        story.append(Paragraph(f"• {pt}", S["bullet"]))
    story.append(Spacer(1, 6))
    story.append(image_fit(IMG_G01_HULL, cw, 160))
    story.append(Paragraph("Figure 1: Analytical hydrostatic load &amp; shell-collapse analysis comparing yield-only (0.65 mm, buckles at 2–12 m) vs. selected 5 mm 6061-T6 pressure hull (Windenburg–Trilling SF 17.56 at 100 m). <i>[Analytical Calculation]</i>", S["caption"]))

    # ================== PAGE 4: SECTIONS 6 & 7 ==================
    story.append(PageBreak())
    story.append(SectionBar("6", "PROJECT OBJECTIVES", cw))
    story.append(Spacer(1, 4))
    obj_rows = [
        [Paragraph("ID", S["th_c"]), Paragraph("Specific Objective", S["th"]), Paragraph("Measurable Success Criterion", S["th"]), Paragraph("Current Status", S["th_c"])],
        [Paragraph("OBJ-1", S["td_b"]), Paragraph("<b>Fault-Isolated Architecture</b><br/>Design role-separated multi-processor avionics", S["td"]), Paragraph("Separate Pixhawk 6C (control), RPi 4 (tether) &amp; Teensy 4.1 (failsafe) across independent fault domains", S["td"]), Paragraph("<b>COMPLETE</b><br/>(Design)", ParagraphStyle("os1", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("OBJ-2", S["td_b"]), Paragraph("<b>Quantitative Design Closure</b><br/>Verify physics before procurement", S["td"]), Paragraph("56 analytical equations covering hull buckling, drag, endurance, current surges &amp; drift bounds", S["td"]), Paragraph("<b>COMPLETE</b><br/>(Analytical)", ParagraphStyle("os2", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("OBJ-3", S["td_b"]), Paragraph("<b>Modular Hybrid Mechanical CAD</b><br/>Engineer proof-testable R3.1 structure", S["td"]), Paragraph("Zero-collision assembly combining CNC 6061-T6 hull with 3D-printable ASA/PETG-CF parts", S["td"]), Paragraph("<b>DIGITAL PASS</b><br/>(84 Parts)", ParagraphStyle("os3", parent=S["td_c"], textColor=C_TEAL))],
        [Paragraph("OBJ-4", S["td_b"]), Paragraph("<b>Custom 4-Layer Electronics</b><br/>Design power &amp; interface PCBs", S["td"]), Paragraph("KiCad 7 EPDB + CIB boards passing ERC=0, DRC=0, parity=0, external GNIT review &amp; bench bring-up", S["td"]), Paragraph("<b>IN REVIEW</b><br/>(CAD Only)", ParagraphStyle("os4", parent=S["td_c"], textColor=C_YELLOW))],
        [Paragraph("OBJ-5", S["td_b"]), Paragraph("<b>Prototype Fabrication &amp; Proof</b><br/>Build &amp; pressure-test physical vessel", S["td"]), Paragraph("CNC hull passes 150 m (1.51 MPa) hydrostatic proof &amp; −50 kPa 30-min vacuum leak hold (&lt;0.5 kPa drop)", S["td"]), Paragraph("<b>PENDING</b><br/>(Needs Grant)", ParagraphStyle("os5", parent=S["td_c"], textColor=C_RED))],
        [Paragraph("OBJ-6", S["td_b"]), Paragraph("<b>Tethered Tank Validation</b><br/>Demonstrate safe 6-DOF operation", S["td"]), Paragraph("Depth-hold PID stability, live HD video, telemetry logging &amp; topside YOLOv8 demo in controlled tank", S["td"]), Paragraph("<b>PLANNED</b><br/>(W19–W24)", ParagraphStyle("os6", parent=S["td_c"], textColor=C_RED))],
    ]
    story.append(styled_table(obj_rows, [cw*0.09, cw*0.29, cw*0.44, cw*0.18], font_size=6.8, pad_v=3.5,
                              extra_styles=[
                                  ("BACKGROUND", (3, 1), (3, 2), C_GREEN_BG),
                                  ("BACKGROUND", (3, 3), (3, 3), C_SKY),
                                  ("BACKGROUND", (3, 4), (3, 4), C_YELLOW_BG),
                                  ("BACKGROUND", (3, 5), (3, 6), C_RED_BG),
                              ]))
    story.append(Spacer(1, 9))

    story.append(SectionBar("7", "PROPOSED TECHNOLOGICAL SOLUTION", cw))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "The proposed <b>Made in JIS funded prototype (Scenario B — Enhanced Research Prototype)</b> is a tethered, neutrally-trimmed, "
        "6-DOF hovering underwater vehicle featuring a dual-envelope mechanical architecture: an inner dry <b>6061-T6 aluminium "
        "pressure vessel</b> rated conditionally for 100 m (150 m proof target) housed inside a flooded, hydrodynamically streamlined "
        "<b>900 mm × Ø160 mm modular ASA outer fairing</b>. All hull penetrations pass through engineered M10 ports—including "
        "four factory Blue Robotics WetLink M10 compression seals for critical power/tether interfaces and potted anodised M10 ports "
        "for thruster leads.",
        S["body_j"]
    ))
    story.append(Spacer(1, 4))
    spec_rows = [
        [Paragraph("Parameter", S["th"]), Paragraph("Verified Specification (Scenario B Funded Build)", S["th"]), Paragraph("Evidence Class", S["th_c"])],
        [Paragraph("<b>Vehicle Envelope</b>", S["td_b"]), Paragraph("900 mm L × Ø160 mm flooded segmented ASA fairing (CAD Rev R3.1)", S["td"]), Paragraph("CAD R3.1", S["td_c"])],
        [Paragraph("<b>Pressure Hull</b>", S["td_b"]), Paragraph("Al 6061-T6, Ø130 OD / Ø120 ID × 5 mm wall × 400 mm L, Type III anodised", S["td"]), Paragraph("Analytical", S["td_c"])],
        [Paragraph("<b>Depth Rating Target</b>", S["td_b"]), Paragraph("100 m conditional design (SF 17.56 buckling) / 150 m hydrostatic proof", S["td"]), Paragraph("Target (Pending)", S["td_c"])],
        [Paragraph("<b>Propulsion</b>", S["td_b"]), Paragraph("6× IP68 BLDC thrusters (3 CW + 3 CCW) + 6× 40A bidir. ESCs, ArduSub vectored", S["td"]), Paragraph("Design Spec", S["td_c"])],
        [Paragraph("<b>Flight Control &amp; Tether</b>", S["td_b"]), Paragraph("Pixhawk 6C (FMUv6C) + PM02 V3 · Raspberry Pi 4 (BlueOS) · 30 m Cat6 STP tether", S["td"]), Paragraph("Design Spec", S["td_c"])],
        [Paragraph("<b>Safety Supervisor</b>", S["td_b"]), Paragraph("Teensy 4.1 + PJRC Ethernet Kit · BME280 internal P/T/H · Leak probe · Reed switch", S["td"]), Paragraph("Design Spec", S["td_c"])],
        [Paragraph("<b>Custom 4-Layer PCBs</b>", S["td_b"]), Paragraph("PCB-01 EPDB (95×110 mm, 2/1/1/2 oz) &amp; PCB-02 CIB (95×110 mm, 1 oz)", S["td"]), Paragraph("KiCad 7 CAD", S["td_c"])],
        [Paragraph("<b>Navigation &amp; Optics</b>", S["td_b"]), Paragraph("Bar30 depth (MS5837-30BA) · BNO085 9-DOF AHRS · BR D-01 Low-Light HD USB cam", S["td"]), Paragraph("Design Spec", S["td_c"])],
        [Paragraph("<b>DC Bus &amp; Battery</b>", S["td_b"]), Paragraph("14.4 V nom.* 4S6P Samsung INR18650-35E (21 Ah / 302.4 Wh nom., 60A BMS)", S["td"]), Paragraph("Design Spec", S["td_c"])],
        [Paragraph("<b>Est. Endurance*</b>", S["td_b"]), Paragraph("5–8 h hotel (4S10P ref, 0 prop.) · ~4.9 h hotel / 2–3 h light pool (4S6P ScB est.)", S["td"]), Paragraph("Analytical Est.", S["td_c"])],
        [Paragraph("<b>AI Vision Processing</b>", S["td_b"]), Paragraph("Topside laptop YOLOv8 over Cat6 tether (onboard Jetson 8 GB = Stage-2 Rev C)", S["td"]), Paragraph("PC Simulated", S["td_c"])],
    ]
    story.append(styled_table(spec_rows, [cw*0.24, cw*0.58, cw*0.18], font_size=6.8, pad_v=3.0))
    story.append(Spacer(1, 3))
    story.append(Paragraph("<i>*Note on DC Bus Voltage: Samsung INR18650-35E nominal cell voltage is 3.6 V → 14.4 V for 4S (11.2–16.8 V band). Generic 4S notation of 14.8 V (3.7 V/cell) appears in earlier handbook tables and refers to the same 4S Li-ion bus.</i>", S["caption"]))
    story.append(Spacer(1, 4))
    story.append(image_fit(IMG_CAD_EXPLODED, cw, 165))
    story.append(Paragraph("Figure 2: Exploded AUSS Rev R3.1 CAD assembly showing segmented ASA fairing, internal rack, PCB carriers, CNC 6061-T6 hull, end-caps, thrusters, and dorsal mast mount. <i>[Pre-Fabrication Digital Model]</i>", S["caption"]))

    # ================== PAGE 5: SECTION 8 SYSTEM ARCHITECTURE ==================
    story.append(PageBreak())
    story.append(SectionBar("8", "SYSTEM ARCHITECTURE OVERVIEW", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "AUSS employs a <b>role-separated, multi-processor architecture</b> spanning three independent failure domains—ensuring "
        "that high-level computer vision or networking faults cannot disable low-level stability, leak alerts, or emergency shutdown. "
        "The full Rev 8.0 research architecture (Figure 3) also reserves clean mechanical and electrical growth interfaces for "
        "Stage-2 onboard AI (NVIDIA Jetson Orin Nano 8 GB), acoustic altimetry (Ping2), and future surfacing recovery.",
        S["body_j"]
    ))
    story.append(image_fit(IMG_ARCH, cw, 185))
    story.append(Paragraph("Figure 3: AUSS Rev 8.0 system-level architecture diagram separating vehicle autopilot, companion router, safety MCU, future Stage-2 AI/SATCOM growth paths (dashed), and topside Mission Control segment.", S["caption"]))
    story.append(Spacer(1, 4))
    story.append(image_fit(IMG_WIRING, cw, 245))
    story.append(Paragraph("Figure 4: Independently audited master electrical wiring &amp; harness diagram (17 Dec 2026) correcting bus protection, single-point star grounding, ESC BEC isolation, and balanced 3 CW + 3 CCW propulsion. <i>(Shows Stage-2 Jetson Orin Nano &amp; 4S10P path alongside Scenario B 4S6P note.)</i>", S["caption"]))
    story.append(Spacer(1, 4))
    arch_pts = [
        "<b>Domain 1 — Autopilot (Pixhawk 6C / ArduSub 4.7.x):</b> Runs EKF3, PID depth-hold, and 6-DOF vectored thrust mixer (<code>SUB_FRAME_VECTORED</code>). Dedicated external I²C2 bus hosts Bar30 depth sensor.",
        "<b>Domain 2 — Companion &amp; Tether (RPi 4 / BlueOS + Topside PC):</b> Routes MAVLink &amp; live HD video from the D-01 camera over a 30 m Cat6 STP tether to QGroundControl and our React/FastAPI Mission Control Dashboard.",
        "<b>Domain 3 — Safety Supervisor (Teensy 4.1 on PCB-02 CIB):</b> Isolated 3.3 V MCU with BAT54S/ESD clamps monitoring INA228 pack voltage/current, internal BME280 temp/humidity, water-leak probes, and magnetic reed latch.",
    ]
    for pt in arch_pts:
        story.append(Paragraph(f"• {pt}", S["bullet"]))

    # ================== PAGE 6: SECTIONS 9 & 10 ==================
    story.append(PageBreak())
    story.append(SectionBar("9", "INNOVATION AND DIFFERENTIATING FEATURES", cw))
    story.append(Spacer(1, 4))
    inno_rows = [
        [Paragraph("Differentiator", S["th"]), Paragraph("What Makes AUSS Distinct", S["th"]), Paragraph("Classification", S["th_c"])],
        [Paragraph("<b>Fault-Domain Separation</b>", S["td_b"]), Paragraph("Separates flight control (Pixhawk 6C), networking (RPi 4), and safety supervision (Teensy 4.1) onto dedicated PCBs so companion-PC hangs cannot defeat fail-safe logic.", S["td"]), Paragraph("Architectural<br/>Innovation", S["td_c"])],
        [Paragraph("<b>56-Equation Pre-Build Gate</b>", S["td_b"]), Paragraph("Ties buckling, drag, battery current, VBE timing &amp; dead-reckoning equations directly to a 166-line audited BOM and 77-item EVR register—preventing wasted capital.", S["td"]), Paragraph("Methodological<br/>Innovation", S["td_c"])],
        [Paragraph("<b>Hybrid R3.1 Modular Hull</b>", S["td_b"]), Paragraph("Pairs a single proof-testable CNC 6061-T6 pressure core with 35 printable ASA/PETG-CF part families (68 pcs) for rapid, low-cost institutional repair &amp; payload swaps.", S["td"]), Paragraph("Mechanical<br/>Design", S["td_c"])],
        [Paragraph("<b>Custom 4L EPDB &amp; CIB PCBs</b>", S["td_b"]), Paragraph("Dedicated 4-layer heavy-copper power board (LM74700 ideal diode, TPS54560 buck, INA228 shunt, eFuse) + isolated Teensy carrier; zero ERC/DRC errors.", S["td"]), Paragraph("Hardware<br/>Engineering", S["td_c"])],
        [Paragraph("<b>ACK-Gated Recovery Concept</b>", S["td_b"]), Paragraph("Future Stage-2 firmware concept combining 20% SOC surfacing, GNSS covariance reset, and 12-min HMAC-authenticated SBD alert retry (0.25 Wh / 0.096% pack).", S["td"]), Paragraph("Future Research<br/>(Stage-2)", S["td_c"])],
        [Paragraph("<b>Mission Control Freshness UX</b>", S["td_b"]), Paragraph("36-module React/FastAPI dashboard with explicit LIVE / DELAYED / STALE / UNAVAILABLE / SIMULATED badges to prevent operator reliance on stale telemetry.", S["td"]), Paragraph("Software<br/>Engineering", S["td_c"])],
    ]
    story.append(styled_table(inno_rows, [cw*0.24, cw*0.58, cw*0.18], font_size=6.9, pad_v=3.5))
    story.append(Spacer(1, 3))
    story.append(Paragraph("<i>Academic Integrity Note: AUSS makes no unsupported “world-first” claims. ArduSub, ROS 2, KiCad 7, and React are open ecosystems thoughtfully adapted into an integrated, verification-gated indigenous platform.</i>", S["caption"]))
    story.append(Spacer(1, 6))

    story.append(SectionBar("10", "ENGINEERING FEASIBILITY ANALYSIS", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    feas_rows = [
        [Paragraph("Analysis Domain", S["th"]), Paragraph("Verified Analytical / Computational Result", S["th"]), Paragraph("Open Gate / Mitigation", S["th"])],
        [Paragraph("<b>Structural (Hull)</b>", S["td_b"]), Paragraph("Yield SF = <b>23.45</b>; Windenburg–Trilling buckling SF = <b>17.56</b> @ 100 m (P<sub>cr</sub> = 17.65 MPa).", S["td"]), Paragraph("150 m hydrostatic proof &amp; −50 kPa 30-min vacuum hold before electronics enter (M4).", S["td"])],
        [Paragraph("<b>Propulsion &amp; Current</b>", S["td_b"]), Paragraph("Rank-5 6-DOF mixer; 93.62 N analytical surge @ 55 A cap (145.6 N uncapped on T200 curve).", S["td"]), Paragraph("6-thruster surge exceeds 60 A PM02 rating → cap <code>MOT_BAT_CURR_MAX≤55 A</code>; M3 1× test.", S["td"])],
        [Paragraph("<b>Power &amp; Endurance</b>", S["td_b"]), Paragraph("4S10P (504 Wh): 8.12 h core / 5.31 h full hotel; 1.36–5.07 h w/ prop. 4S6P ScB (302 Wh): ~4.9 h hotel / ~2–3 h tank.", S["td"]), Paragraph("18 h legacy target infeasible (~1,708 Wh). Accept realistic Phase-1 mission duration.", S["td"])],
        [Paragraph("<b>Thermal &amp; Electronics</b>", S["td_b"]), Paragraph("4L 2 oz Cu EPDB + 0.5 mΩ shunt + star-ground topology; ESC red +5V BEC pins omitted.", S["td"]), Paragraph("Close D-01/D-08/D-20 &amp; GNIT PCB review; measure ESC ΔT during M3 sealed-bench test.", S["td"])],
        [Paragraph("<b>Navigation (No DVL)</b>", S["td_b"]), Paragraph("Monte-Carlo drift without DVL: <b>12–60 m RMS</b> over 600 m at 0.5 m/s.", S["td"]), Paragraph("Tethered visual inspection in ScB; surfaced GNSS reset in future autonomous mode.", S["td"])],
        [Paragraph("<b>Telemetry Codec</b>", S["td_b"]), Paragraph("<b>100,000 / 100,000</b> Python round-trip tests exact (detected &amp; fixed 6-bit battery wrap).", S["td"]), Paragraph("On-target Teensy 4.1 execution scheduled for M1–M2 after Wave 1 procurement.", S["td"])],
    ]
    story.append(styled_table(feas_rows, [cw*0.21, cw*0.43, cw*0.36], font_size=6.7, pad_v=3.2))
    story.append(Spacer(1, 5))
    story.append(image_fit(CH_ENDURANCE, cw, 168))
    story.append(Paragraph("Figure 5: Honest analytical endurance comparison (80% DoD) across 4S10P reference pack, Scenario B 4S6P pack, propulsion load, and infeasible legacy 18 h target. <i>[Analytical Estimates — Pending Tank Verification]</i>", S["caption"]))

    # ================== PAGE 7: SECTION 11 CURRENT PROGRESS ==================
    story.append(PageBreak())
    story.append(SectionBar("11", "CURRENT DEVELOPMENT PROGRESS (AS OF 19 DECEMBER 2026)", cw, C_GREEN))
    story.append(Spacer(1, 4))
    story.append(callout_box(
        "<b>Development Stage Statement:</b> AUSS has completed extensive <b>digital engineering, analytical verification, "
        "CAD modelling, PCB layout, and PC-software simulation</b>. <b>Zero physical hardware has been procured, machined, "
        "3D-printed, assembled, or wet-tested (₹0.00 spent).</b> The ₹3,00,000 grant directly bridges this verified digital "
        "design into physical reality.",
        cw, bg=C_GOLD_BG, border=C_GOLD, pad=6
    ))
    story.append(Spacer(1, 5))
    story.append(image_fit(CH_PROGRESS, cw, 185))
    story.append(Paragraph("Figure 6: Verified AUSS workstream maturity separating completed digital engineering from pending physical fabrication &amp; trials.", S["caption"]))
    story.append(Spacer(1, 5))
    story.append(image_fit(IMG_CAD_PACKAGING, cw, 168))
    story.append(Paragraph("Figure 7: AUSS Rev R3.1 internal Ø120 mm × 400 mm pressure-hull packaging schematic verifying zero radial interference (all rack corners ≤ R58.5 mm). <i>[CAD Verification]</i>", S["caption"]))
    story.append(Spacer(1, 5))
    prog_tbl = [
        [Paragraph("Work Package", S["th"]), Paragraph("Verified Artefact / Evidence", S["th"]), Paragraph("Status", S["th_c"])],
        [Paragraph("Literature &amp; Handbook", S["td_b"]), Paragraph("MERH Rev 8.0 (225 pp.) · 54 IEEE refs (35 Crossref DOIs verified) · 77-item EVR register", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("p1", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("Research Manuscripts", S["td_b"]), Paragraph("20-p IEEEtran journal draft (target: IOP <i>ERX</i>, ₹0) + conf. draft (both <b>unpublished</b>)", S["td"]), Paragraph("<b>PREPARED</b>", ParagraphStyle("p2", parent=S["td_c"], textColor=C_TEAL))],
        [Paragraph("Mechanical CAD R3.1", S["td_b"]), Paragraph("35 printable part families / 68 pcs (STL+STEP+3MF); 84-part assembly; fixes ISS-PRE-01..10", S["td"]), Paragraph("<b>DIGITAL PASS</b>", ParagraphStyle("p3", parent=S["td_c"], textColor=C_TEAL))],
        [Paragraph("Custom PCB CAD (Rev A)", S["td_b"]), Paragraph("KiCad 7 EPDB, CIB &amp; VBED (65-p package); ERC=0, DRC=0, parity=0; 13 blockers tracked", S["td"]), Paragraph("<b>IN REVIEW</b>", ParagraphStyle("p4", parent=S["td_c"], textColor=C_YELLOW))],
        [Paragraph("Electrical &amp; BOM Audit", S["td_b"]), Paragraph("166-line audited BOM; corrected wiring diagram (17 Dec 2026); ScA/ScB/RevC separated", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("p5", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("Software &amp; Dashboard", S["td_b"]), Paragraph("10⁵ codec tests exact · React/FastAPI C2 dashboard (36 TSX modules, 5 SIM scenarios)", S["td"]), Paragraph("<b>PC VERIFIED</b>", ParagraphStyle("p6", parent=S["td_c"], textColor=C_YELLOW))],
        [Paragraph("Hardware &amp; Wet Trials", S["td_b"]), Paragraph("Procurement, CNC, 3D printing, PCB fab, 150 m proof &amp; tank trials", S["td"]), Paragraph("<b>PENDING</b>", ParagraphStyle("p7", parent=S["td_c"], textColor=C_RED))],
    ]
    story.append(styled_table(prog_tbl, [cw*0.24, cw*0.58, cw*0.18], font_size=6.7, pad_v=2.8,
                              extra_styles=[
                                  ("BACKGROUND", (2, 1), (2, 1), C_GREEN_BG),
                                  ("BACKGROUND", (2, 2), (2, 3), C_SKY),
                                  ("BACKGROUND", (2, 4), (2, 4), C_YELLOW_BG),
                                  ("BACKGROUND", (2, 5), (2, 5), C_GREEN_BG),
                                  ("BACKGROUND", (2, 6), (2, 6), C_YELLOW_BG),
                                  ("BACKGROUND", (2, 7), (2, 7), C_RED_BG),
                              ]))

    # ================== PAGE 8: SECTION 12 APPLICATIONS ==================
    story.append(PageBreak())
    story.append(SectionBar("12", "POTENTIAL APPLICATIONS AND BENEFICIARIES", cw, C_OCEAN))
    story.append(Spacer(1, 5))
    app_rows = [
        [Paragraph("Application Sector", S["th"]), Paragraph("Use Case &amp; Value Delivered", S["th"]), Paragraph("Primary Beneficiaries", S["th"])],
        [Paragraph("<b>Port &amp; Harbour Inspection</b>", S["td_b"]), Paragraph("Visual inspection of quay walls, jetty piles, ship hulls &amp; fenders without putting divers into busy shipping lanes.", S["td"]), Paragraph("Port trusts, marine contractors, dockyards", S["td"])],
        [Paragraph("<b>Civil &amp; Dam Infrastructure</b>", S["td_b"]), Paragraph("Submerged bridge-pier scour checks, dam intake trash-racks, spillway aprons &amp; municipal water-intake tunnels.", S["td"]), Paragraph("Irrigation depts., PWD, power utilities, municipal bodies", S["td"])],
        [Paragraph("<b>Environmental Monitoring</b>", S["td_b"]), Paragraph("River, lake &amp; reservoir benthic imaging, turbidity/siltation assessment &amp; future modular water-quality sensor carrier.", S["td"]), Paragraph("Pollution control boards, environmental NGOs, ecologists", S["td"])],
        [Paragraph("<b>Aquaculture &amp; Fisheries</b>", S["td_b"]), Paragraph("Cage-net tear detection, mooring inspection &amp; feeding/stock visual monitoring for coastal &amp; inland fish farms.", S["td"]), Paragraph("Aquaculture farms, fisheries research institutes", S["td"])],
        [Paragraph("<b>Search, Safety &amp; Recovery</b>", S["td_b"]), Paragraph("Preliminary visual sweeps in flooded structures, canals, and turbid inland waters prior to diver deployment.", S["td"]), Paragraph("State disaster response (SDRF), local rescue units", S["td"])],
        [Paragraph("<b>STEM &amp; Applied R&amp;D</b>", S["td_b"]), Paragraph("Hands-on platform for control theory (PID/EKF), ROS 2, embedded PCB safety, hydrodynamics &amp; underwater AI.", S["td"]), Paragraph("JISCE, JIS Group campuses, Indian engineering colleges", S["td"])],
    ]
    story.append(styled_table(app_rows, [cw*0.24, cw*0.48, cw*0.28], font_size=7.0, pad_v=4.0))
    story.append(Spacer(1, 10))

    story.append(SectionBar("13", "COMPARISON WITH EXISTING TECHNOLOGIES", cw, C_TEAL))
    story.append(Spacer(1, 5))
    cmp_rows = [
        [Paragraph("Platform / Class", S["th"]), Paragraph("Approx. Cost", S["th_c"]), Paragraph("Hover / 6-DOF", S["th_c"]), Paragraph("Fault-Isolated MCU", S["th_c"]), Paragraph("Modular 3DP+CNC", S["th_c"]), Paragraph("Academic Fit", S["th_c"])],
        [Paragraph("<b>Research Hover AUVs</b><br/><i>(e.g., Girona 500, Sparus II)</i>", S["td"]), Paragraph("₹50L–₹2Cr+", S["td_c"]), Paragraph("Yes", S["td_c"]), Paragraph("Yes (Proprietary)", S["td_c"]), Paragraph("No", S["td_c"]), Paragraph("Too costly", S["td_c"])],
        [Paragraph("<b>Commercial ROV Kits</b><br/><i>(e.g., BlueROV2 Heavy)</i>", S["td"]), Paragraph("₹7L–₹15L<br/>(incl. import)", S["td_c"]), Paragraph("Yes", S["td_c"]), Paragraph("Rarely isolated<br/>from Pi", S["td_c"]), Paragraph("Partial<br/>(COTS)", S["td_c"]), Paragraph("Import heavy", S["td_c"])],
        [Paragraph("<b>Autonomous Gliders</b><br/><i>(e.g., SLOCUM, Seaglider)</i>", S["td"]), Paragraph("₹1Cr+", S["td_c"]), Paragraph("No (Sawtooth)", S["td_c"]), Paragraph("Yes", S["td_c"]), Paragraph("No", S["td_c"]), Paragraph("Wrong mission", S["td_c"])],
        [Paragraph("<b>Hobby PVC Submarines</b><br/><i>(Typical Student Builds)</i>", S["td"]), Paragraph("₹20k–₹50k", S["td_c"]), Paragraph("Limited", S["td_c"]), Paragraph("No", S["td_c"]), Paragraph("Ad-hoc", S["td_c"]), Paragraph("Unsafe at depth", S["td_c"])],
        [Paragraph("<b>AUSS (Scenario B, Proposed)</b>", S["td_b"]), Paragraph("<b>₹3.00 Lakh</b><br/>(Domestic)", S["td_c"]), Paragraph("<b>Yes (6-DOF)</b>", S["td_c"]), Paragraph("<b>Yes (Teensy 4.1<br/>+ 4L PCBs)</b>", S["td_c"]), Paragraph("<b>Yes (R3.1<br/>35 families)</b>", S["td_c"]), Paragraph("<b>Optimal B.Tech<br/>&amp; R&amp;D Platform</b>", S["td_c"])],
    ]
    story.append(styled_table(cmp_rows, [cw*0.26, cw*0.14, cw*0.13, cw*0.17, cw*0.14, cw*0.16], font_size=6.7, pad_v=3.5,
                              extra_styles=[("BACKGROUND", (0, 5), (-1, 5), C_GREEN_BG)]))
    story.append(Spacer(1, 9))

    story.append(SectionBar("14", "PROTOTYPE DEVELOPMENT METHODOLOGY", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    meth_steps = [
        ("Stage S0 — Design Freeze &amp; Reviews (W0–W2)", "Close external GNIT PCB review (Prof. Barnali Kundu), finalize D-01/D-05/D-08/D-20 inputs, freeze R3.1 mechanical tolerances, obtain 3 competitive domestic vendor quotes per major line."),
        ("Stage S1 — Dry Avionics &amp; PCB Bring-Up (W2–W8)", "Procure Wave 1 items, fabricate PCB-01 EPDB &amp; PCB-02 CIB domestically, perform current-limited bench power-up, flash ArduSub 4.7.x / BlueOS / Teensy firmware, verify I²C bus separation."),
        ("Stage S2 — Propulsion &amp; Thermal Hold Gate (W8–W12)", "Test 1× thruster + 40A ESC in tank (M3 Gate), verify bidirectional 1500 µs neutral, measure sealed-hull ESC temp rise, lock MOT_BAT_CURR_MAX ≤ 55 A before releasing Wave 2 batch purchase."),
        ("Stage S3 — Hull Fabrication &amp; Proof Gate (W10–W18)", "CNC-turn 6061-T6 tube/end-caps + Type III hard anodise, print ASA/PETG-CF fairing &amp; rack at IDEA Lab, pot spare M10 penetrators. Mandatory 150 m (1.51 MPa) water-filled hydrostatic proof + −50 kPa 30-min vacuum hold BEFORE electronics enter."),
        ("Stage S4 — Integration &amp; Tank Trials (W16–W24)", "Install electronics &amp; 4S6P pack, ballast trim for slight positive buoyancy (+2–5 N), run tethered pool/tank depth-hold, live HD video, topside YOLOv8 demo, log telemetry, publish final thesis &amp; journal submission."),
    ]
    for title, desc in meth_steps:
        story.append(Paragraph(f"<b>{title}:</b> {desc}", S["bullet"]))

    # ================== PAGE 9: SECTION 15 IMPLEMENTATION ROADMAP ==================
    story.append(PageBreak())
    story.append(SectionBar("15", "IMPLEMENTATION ROADMAP (24 WEEKS FROM GRANT RELEASE W0)", cw))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "All timelines are expressed strictly relative to <b>Funding Release (W0)</b> rather than arbitrary calendar dates. "
        "The plan enforces two mandatory <b>hard stop safety gates (M3 Current/Thermal &amp; M4 Hydrostatic Proof)</b> before "
        "capital-intensive purchases or electronics submersion occur.",
        S["body_sm"]
    ))
    story.append(Spacer(1, 4))
    story.append(image_fit(CH_GANTT, cw, 235))
    story.append(Paragraph("Figure 8: AUSS 24-week Gantt chart displaying work packages WP1–WP12, hold gates, and 3 funding tranches (40% / 40% / 20%).", S["caption"]))
    story.append(Spacer(1, 6))

    ms_rows = [
        [Paragraph("Milestone", S["th_c"]), Paragraph("Window", S["th_c"]), Paragraph("Key Deliverable &amp; Verification Proof", S["th"]), Paragraph("Linked Tranche", S["th_c"])],
        [Paragraph("<b>M0</b>", S["td_b"]), Paragraph("W0–W2", S["td_c"]), Paragraph("Vendor quotes locked; R3.1 drawings frozen; GNIT PCB review closed", S["td"]), Paragraph("Tranche 1 (40%)", S["td_c"])],
        [Paragraph("<b>M1</b>", S["td_b"]), Paragraph("W2–W7", S["td_c"]), Paragraph("Dry bench stack powered safely; Pixhawk 6C / RPi 4 / Teensy comms live", S["td"]), Paragraph("Tranche 1", S["td_c"])],
        [Paragraph("<b>M2</b>", S["td_b"]), Paragraph("W5–W10", S["td_c"]), Paragraph("Custom 4L PCBs assembled &amp; tested; Bar30, BNO085, tether verified", S["td"]), Paragraph("Tranche 1", S["td_c"])],
        [Paragraph("<b>M3 ★</b>", S["td_b"]), Paragraph("W8–W12", S["td_c"]), Paragraph("<b>HOLD GATE:</b> 1× thruster/ESC tank test; ≤55 A limit &amp; ESC thermal sign-off", S["td"]), Paragraph("Releases T2 (40%)", S["td_c"])],
        [Paragraph("<b>M4 ★</b>", S["td_b"]), Paragraph("W12–W18", S["td_c"]), Paragraph("<b>SAFETY GATE:</b> CNC 6061-T6 hull 150 m proof &amp; −50 kPa vacuum hold PASS", S["td"]), Paragraph("Releases T3 (20%)", S["td_c"])],
        [Paragraph("<b>M5</b>", S["td_b"]), Paragraph("W16–W20", S["td_c"]), Paragraph("Complete integrated AUSS; ballast trimmed; full dry-checkout checklist signed", S["td"]), Paragraph("Tranche 3", S["td_c"])],
        [Paragraph("<b>M6</b>", S["td_b"]), Paragraph("W20–W24", S["td_c"]), Paragraph("Controlled tank trials demo, telemetry log, final B.Tech thesis &amp; IOP paper", S["td"]), Paragraph("Closeout", S["td_c"])],
    ]
    story.append(styled_table(ms_rows, [cw*0.10, cw*0.11, cw*0.59, cw*0.20], font_size=6.8, pad_v=3.2,
                              extra_styles=[("BACKGROUND", (0, 4), (-1, 5), C_GOLD_BG)]))

    # ================== PAGE 10: SECTIONS 16 & 17 FINANCIAL ==================
    story.append(PageBreak())
    story.append(SectionBar("16", "DETAILED FINANCIAL REQUIREMENT (₹3,00,000 EXACT)", cw, C_GOLD))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "The revised Made in JIS request of <b>₹3,00,000 (Three Lakh Rupees)</b> is derived strictly from the audited 166-line "
        "<i>AUSS_Final_Verified_Procurement_BOM.xlsx</i> (17 Dec 2026) under <b>Scenario B (Enhanced Research Prototype)</b>. "
        "It distinguishes verified cash outlays (<b>₹2,85,365.11</b>), transparent contingency &amp; iteration reserve "
        "(<b>₹14,634.89</b> = 5.13% of pre-contingency), and in-kind institutional lab assets (<b>₹65,900</b> borrowed at ₹0 cash).",
        S["body_sm"]
    ))
    story.append(Spacer(1, 4))
    story.append(image_fit(CH_BUDGET_DONUT, cw, 185))
    story.append(Spacer(1, 4))
    story.append(image_fit(CH_BRIDGE, cw, 178))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<b>Exclusion of Historical ₹20 Lakh BOM &amp; Optional Stage-2 Disclosure:</b> The superseded Master BOM Rev B "
        "(₹20,08,295.48 / ₹23.10L w/ 15% cont.) bundled defense-grade sonars (₹11.2L) and unrelated corporate outreach items—it is "
        "<b>completely excluded</b>. Separately, adding an onboard <i>Jetson Orin Nano 8 GB</i> ecosystem + 4S10P pack (Proposed Rev C) "
        "totals ₹3,74,702 (~₹74,702 above this grant) and is cleanly deferred to Stage-2.",
        S["body_sm"]
    ))

    story.append(PageBreak())
    story.append(SectionBar("17", "FUNDING UTILISATION & TRANCHE DISBURSEMENT PLAN", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    up_rows = [[Paragraph("Upgrade Item (+₹70k vs. ~₹2.30L Baseline)", S["th"]), Paragraph("Delta (₹)", S["th_r"]), Paragraph("Value Added to AUSS Prototype", S["th"])]]
    for nm, rsn, ex, imp, tot in UPGRADE_ITEMS:
        up_rows.append([Paragraph(f"<b>{nm}</b>", S["td"]), Paragraph(f"+{fmt_inr(tot, 2)}", S["td_rb"]), Paragraph(rsn, S["td"])])
    up_rows.append([Paragraph("<b>TOTAL DELTA (ScA ₹2,28,836.50 → ₹3,00,000.00)</b>", S["td_b"]), Paragraph("<b>+₹71,163.50</b>", S["td_rb"]), Paragraph("Zero price inflation; every rupee tied to a verified BOM line", S["td_b"])])
    story.append(styled_table(up_rows, [cw*0.34, cw*0.15, cw*0.51], font_size=6.7, pad_v=3.0,
                              extra_styles=[("BACKGROUND", (0, len(up_rows)-1), (-1, len(up_rows)-1), C_GREEN_BG)]))
    story.append(Spacer(1, 7))
    tr_rows = [
        [Paragraph("Tranche", S["th"]), Paragraph("Share", S["th_c"]), Paragraph("Amount (₹)", S["th_r"]), Paragraph("Release Condition", S["th"]), Paragraph("Primary Procurement Focus", S["th"])],
        [Paragraph("<b>Tranche 1</b>", S["td_b"]), Paragraph("40%", S["td_c"]), Paragraph("<b>₹1,20,000</b>", S["td_rb"]), Paragraph("Grant Sanction (W0)", S["td"]), Paragraph("Pixhawk 6C, RPi 4, Teensy+PJRC, sensors, 1× M3 thruster, 4L PCB fab + ICs, safety tools", S["td"])],
        [Paragraph("<b>Tranche 2</b>", S["td_b"]), Paragraph("40%", S["td_c"]), Paragraph("<b>₹1,20,000</b>", S["td_rb"]), Paragraph("Pass M3 Current Gate", S["td"]), Paragraph("5× thrusters/ESCs, 4S6P pack + BMS, CNC 6061-T6 hull &amp; anodising, WetLink, ASA filament", S["td"])],
        [Paragraph("<b>Tranche 3</b>", S["td_b"]), Paragraph("20%", S["td_c"]), Paragraph("<b>₹60,000</b>", S["td_rb"]), Paragraph("Pass M4 150 m Proof", S["td"]), Paragraph("D-01 optics &amp; tether integration, tank trials, spares, documentation &amp; reserve reconciliation", S["td"])],
    ]
    story.append(styled_table(tr_rows, [cw*0.13, cw*0.07, cw*0.14, cw*0.21, cw*0.45], font_size=6.8, pad_v=3.5))
    story.append(Spacer(1, 8))

    story.append(SectionBar("18", "EXPECTED OUTCOMES AND MEASURABLE DELIVERABLES", cw, C_GREEN))
    story.append(Spacer(1, 4))
    out_pts = [
        "<b>Physical Hardware Prototype:</b> One complete, proof-tested, tethered 6-DOF AUSS submarine (6061-T6 hull + R3.1 ASA fairing + 6× vectored thrusters + custom 4L EPDB/CIB PCBs).",
        "<b>Experimental Validation Report:</b> Hydrostatic proof certificate/log (150 m / 1.51 MPa), vacuum decay log (−50 kPa, 30 min), thruster current/thermal curve, PID depth-hold plot &amp; measured power draw.",
        "<b>Live Demonstration &amp; Video:</b> Controlled tank/pool trial showing 6-DOF manoeuvring, live HD subsea video over 30 m tether, Mission Control telemetry &amp; topside YOLOv8 detection.",
        "<b>Academic &amp; IP Outputs:</b> Final B.Tech thesis (2023–2027), submission of revised 20-page manuscript to <i>Engineering Research Express</i> (IOP, ₹0 route), and documented hardware package for potential JISCE patent screening.",
        "<b>Financial Audit Package:</b> Complete GST invoice ledger, asset handover register, and unspent contingency reconciliation returned to Made in JIS / JISCE accounts.",
    ]
    for pt in out_pts:
        story.append(Paragraph(f"• {pt}", S["bullet"]))

    # ================== PAGE 12: SECTIONS 19 & 20 ==================
    story.append(PageBreak())
    story.append(SectionBar("19", "COMMERCIALISATION POTENTIAL (POST-VALIDATION PATHWAY)", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<i>Note: All commercialisation avenues below are prospective post-validation pathways—no revenue, sales, or confirmed "
        "customer contracts are claimed prior to physical prototype demonstration.</i>",
        S["body_sm"]
    ))
    story.append(Spacer(1, 3))
    com_rows = [
        [Paragraph("Pathway", S["th"]), Paragraph("Target Offering", S["th"]), Paragraph("Potential Customers", S["th"]), Paragraph("Estimated Readiness", S["th_c"])],
        [Paragraph("<b>Academic ROV/AUV Kit</b>", S["td_b"]), Paragraph("Modular open-architecture lab kit (hull + PCBs + ROS 2 / ArduSub curriculum)", S["td"]), Paragraph("Indian engineering colleges, IDEA Labs, marine institutes", S["td"]), Paragraph("12–18 mo<br/>post-trial", S["td_c"])],
        [Paragraph("<b>Inspection-as-a-Service</b>", S["td_b"]), Paragraph("Low-cost tethered visual inspection of tanks, piers, dams &amp; aquaculture nets", S["td"]), Paragraph("Civil contractors, municipalities, fish farms", S["td"]), Paragraph("18–24 mo<br/>post-trial", S["td_c"])],
        [Paragraph("<b>Joint R&amp;D / Grants</b>", S["td_b"]), Paragraph("Stage-2 autonomous platform w/ Jetson 8 GB, sonar &amp; VBE/SATCOM", S["td"]), Paragraph("DST, iDEX, DRDO academia cells, CSR maritime funds", S["td"]), Paragraph("6–12 mo<br/>post-demo", S["td_c"])],
    ]
    story.append(styled_table(com_rows, [cw*0.23, cw*0.36, cw*0.26, cw*0.15], font_size=6.8, pad_v=3.5))
    story.append(Spacer(1, 9))

    story.append(SectionBar("20", "RISK ASSESSMENT AND MITIGATION MATRIX", cw, C_RED))
    story.append(Spacer(1, 4))
    risk_rows = [
        [Paragraph("Risk / Failure Mode", S["th"]), Paragraph("Impact", S["th_c"]), Paragraph("Likelihood", S["th_c"]), Paragraph("Concrete Engineering Mitigation", S["th"])],
        [Paragraph("<b>Pressure-Hull / Seal Leak</b>", S["td_b"]), Paragraph("HIGH", ParagraphStyle("rk1", parent=S["td_c"], textColor=C_RED)), Paragraph("LOW–MED", S["td_c"]), Paragraph("CNC 6061-T6 (SF 17.56), dual AS568-246 O-rings, WetLink M10, mandatory 150 m hydro proof + −50 kPa vacuum hold before electronics enter, internal leak probe.", S["td"])],
        [Paragraph("<b>Thruster Current Surge (&gt;60 A)</b>", S["td_b"]), Paragraph("HIGH", ParagraphStyle("rk2", parent=S["td_c"], textColor=C_RED)), Paragraph("MEDIUM", S["td_c"]), Paragraph("1× thruster M3 tank test before buying 5 more; enforce <code>MOT_BAT_CURR_MAX ≤ 55 A</code>; upgrade PM02 lead to XT90 + 10 AWG; 4S6P 48 A cont. check.", S["td"])],
        [Paragraph("<b>Custom 4L PCB Defect / Delay</b>", S["td_b"]), Paragraph("MEDIUM", S["td_c"]), Paragraph("MEDIUM", S["td_c"]), Paragraph("Complete GNIT external review &amp; DFM check before fab; keep commercial 100A PDB (A-14) as working bench fallback so trials never stall.", S["td"])],
        [Paragraph("<b>Import Customs Delay (Bar30/D-01)</b>", S["td_b"]), Paragraph("MEDIUM", S["td_c"]), Paragraph("MEDIUM", S["td_c"]), Paragraph("Order imported items in Week 1; 44.08% IGST/freight already budgeted; retain domestic IMX322 backup option if customs exceed 6 weeks.", S["td"])],
        [Paragraph("<b>ESC Thermal Buildup in Hull</b>", S["td_b"]), Paragraph("MEDIUM", S["td_c"]), Paragraph("MEDIUM", S["td_c"]), Paragraph("Log temperature rise on ESC aluminium heatsink during M3 continuous run; mount thermal pads to hull wall; add BME280 thermal cutoff.", S["td"])],
        [Paragraph("<b>Scope Creep (Sonar / SATCOM)</b>", S["td_b"]), Paragraph("HIGH", ParagraphStyle("rk6", parent=S["td_c"], textColor=C_RED)), Paragraph("LOW", S["td_c"]), Paragraph("Strict G/Y/R BOM lock: all defense sonars, VBE &amp; DoT-gated RockBLOCK 9603 excluded from ₹3,00,000 build.", S["td"])],
    ]
    story.append(styled_table(risk_rows, [cw*0.24, cw*0.10, cw*0.11, cw*0.55], font_size=6.7, pad_v=3.3,
                              extra_styles=[
                                  ("BACKGROUND", (1, 1), (1, 2), C_RED_BG),
                                  ("BACKGROUND", (1, 6), (1, 6), C_RED_BG),
                              ]))

    # ================== PAGE 13: SECTIONS 21, 22, 23 ==================
    story.append(PageBreak())
    story.append(SectionBar("21", "INSTITUTIONAL BENEFITS TO JIS COLLEGE OF ENGINEERING & JIS GROUP", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    ben_pts = [
        "<b>Flagship Deep-Tech Visibility:</b> Showcases an indigenous underwater robotics platform at JIS Group innovation summits, smart-campus expos, NBA/NAAC accreditation visits, and AICTE IDEA Lab evaluations.",
        "<b>Reusable Multi-Department Lab Asset:</b> Upon completion, the hardware, R3.1 CAD library, KiCad 7 PCB designs, and Mission Control software remain at JISCE as a permanent teaching and research testbed.",
        "<b>External Grant Leverage:</b> A proof-tested working prototype dramatically strengthens proposals to DST, SERB, iDEX, DRDO academia cells, and corporate CSR marine programmes for Stage-2 funding.",
        "<b>Research Output &amp; IP Pipeline:</b> Supports peer-reviewed publication (free IOP <i>ERX</i> route) and lays grounded technical evidence for potential future JISCE patent filings.",
        "<b>Student Entrepreneurship:</b> Demonstrates Made in JIS's end-to-end mandate—turning rigorous student engineering into a real, manufacturable, socially relevant product concept.",
    ]
    for pt in ben_pts:
        story.append(Paragraph(f"• {pt}", S["bullet"]))
    story.append(Spacer(1, 8))

    story.append(SectionBar("22", "PROJECT TEAM AND FACULTY SUPERVISOR", cw, C_NAVY))
    story.append(Spacer(1, 4))
    tm_rows = [[Paragraph("#", S["th_c"]), Paragraph("Name", S["th"]), Paragraph("Roll No.", S["th_c"]), Paragraph("Role &amp; Key Responsibilities", S["th"])]]
    for sl, nm, roll, role, resp in TEAM:
        tm_rows.append([Paragraph(sl, S["td_c"]), Paragraph(f"<b>{nm}</b>", S["td"]), Paragraph(roll, S["td_c"]),
                        Paragraph(f"<b>{role}:</b> {resp}", S["td"])])
    tm_rows.append([Paragraph("★", S["td_c"]), Paragraph(f"<b>{PROJECT['supervisor']}</b>", S["td"]), Paragraph("Faculty", S["td_c"]),
                    Paragraph(f"<b>Project Supervisor:</b> {PROJECT['supervisor_title']}, {PROJECT['institution']}", S["td"])])
    story.append(styled_table(tm_rows, [cw*0.05, cw*0.23, cw*0.14, cw*0.58], font_size=6.8, pad_v=3.2,
                              extra_styles=[("BACKGROUND", (0, 6), (-1, 6), C_SKY)]))
    story.append(Spacer(1, 3))
    story.append(Paragraph("<i>External Reviewer Note (Not Project Guide): Prof. Barnali Kundu (GNIT, IDEA Lab Coordinator) provides pending external PCB review. Institutional Advisory: Dr. Neeraj Saxena (Pro-Chancellor, JIS Group) advised on funding/lab pathways (16 Nov 2026).</i>", S["caption"]))
    story.append(Spacer(1, 7))

    story.append(SectionBar("23", "CONCLUSION AND FORMAL FUNDING REQUEST", cw, C_GOLD))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "AUSS represents disciplined, verification-first undergraduate engineering ready to cross the threshold from digital design "
        "to physical prototype. Every major risk—buckling collapse, thruster current surge, electrical ground loops, single-point PC "
        "failure, and cost escalation—has been systematically identified and engineered out prior to procurement. With ₹65,900 of "
        "institutional lab tools already committed in kind, a milestone-gated 24-week build plan, and complete BOM reconciliation, "
        "<b>we respectfully request ₹3,00,000 (Three Lakh Rupees) in prototype development funding from the Made in JIS Innovation "
        "&amp; Funding Platform</b> to fabricate, proof-test, and experimentally validate AUSS at JIS College of Engineering.",
        S["body_j"]
    ))
    story.append(Spacer(1, 6))
    sig_tbl = Table([
        [Paragraph("<b>Submitted By (Project Team Leader)</b><br/><br/>______________________________<br/><b>Saptarshi Majumder</b><br/>Roll No. 123231202072 · B.Tech ECE<br/>JIS College of Engineering, Kalyani", S["td"]),
         Paragraph("<b>Recommended By (Project Supervisor)</b><br/><br/>______________________________<br/><b>Dr. Moumita Pal</b><br/>Associate Professor &amp; HOD, ECE<br/>JIS College of Engineering, Kalyani", S["td"])],
    ], colWidths=[cw * 0.5, cw * 0.5])
    sig_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_PANEL),
        ("BOX", (0, 0), (-1, -1), 0.5, C_BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, C_BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(sig_tbl)
    story.append(Spacer(1, 6))
    story.append(callout_box(
        "<b>Source &amp; Integrity Separation Notice:</b> All metrics reflect authoritative workspace documents verified on 19 Dec 2026 "
        "(<i>Phase II Progress Report 17 Dec 2026</i>, <i>AUSS_Final_Verified_Procurement_BOM.xlsx</i>, <i>CAD Rev R3.1</i>, <i>PCB Rev A</i>). "
        "Predecessor AUSD records (ICICET-2026 Best Student Project Award, Aug 2026; Indian Patent App. 202631069434 A, published, not granted) "
        "belong to a prior project concept with different co-authors and are NOT cited as AUSS experimental outcomes or granted IP.",
        cw, bg=C_PANEL, border=C_MUTED, pad=5,
        style=ParagraphStyle("fn", fontName="DV", fontSize=6.4, leading=8.8, textColor=C_MUTED)
    ))

    hf = make_header_footer("Detailed Funding Proposal", "AUSS-MIJ-2026-D03", skip_first=True)
    doc.build(story, onFirstPage=draw_cover_bg, onLaterPages=hf)
    return out_pdf

def build_docx():
    """Generate clean editable DOCX companion of the Detailed Funding Proposal."""
    doc = docx.Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.65); sec.bottom_margin = Inches(0.6)
        sec.left_margin = Inches(0.7); sec.right_margin = Inches(0.7)
    doc.styles["Normal"].font.name = "DejaVu Sans"
    doc.styles["Normal"].font.size = Pt(9.2)

    def add_banner(text, sub):
        t = doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.cell(0, 0)
        tcPr = c._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="0B1F3A"/>'))
        p = c.paragraphs[0]
        r = p.add_run(text); r.font.name = "DejaVu Sans"; r.font.size = Pt(18); r.font.bold = True; r.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
        p2 = c.add_paragraph()
        r2 = p2.add_run(sub); r2.font.name = "DejaVu Sans"; r2.font.size = Pt(9.5); r2.font.color.rgb = RGBColor(0xCB,0xD5,0xE1)

    def h(num, title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(11); p.paragraph_format.space_after = Pt(3)
        p._p.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="8" w:space="2" w:color="0E7C86"/></w:pBdr>'))
        r = p.add_run(f"{num}. {title}")
        r.font.name = "DejaVu Sans"; r.font.size = Pt(11.5); r.font.bold = True; r.font.color.rgb = RGBColor(0x0B,0x1F,0x3A)

    def body(txt):
        p = doc.add_paragraph(txt)
        p.paragraph_format.space_after = Pt(4); p.paragraph_format.line_spacing = 1.18
        for r in p.runs: r.font.name = "DejaVu Sans"; r.font.size = Pt(9.0)

    add_banner("AUSS — Autonomous Underwater Surveillance Submarine",
               f"Detailed Funding Proposal · Made in JIS Innovation & Funding Platform · Requested: ₹3,00,000 · {PROJECT['institution']}")

    sections = [
        ("2", "Executive Summary", "AUSS is an indigenous, modular, 6-DOF underwater robotic platform developed by five final-year B.Tech ECE students at JIS College of Engineering, Kalyani, under Dr. Moumita Pal (HOD, ECE). Targeting affordable harbour inspection, civil infrastructure assessment, environmental monitoring, and STEM research, AUSS replaces hazardous diving or ₹20–50L+ imported ROVs with a proof-testable 6061-T6 pressure hull, modular R3.1 3D-printed fairing, Pixhawk 6C/ArduSub + RPi 4/BlueOS + isolated Teensy 4.1 electronics, and custom 4-layer PCBs on a 14.4 V DC 4S Li-ion bus (5–8 h analytical hotel estimate on 4S10P; pending tank verification). Current spend is ₹0. We request ₹3,00,000 for Scenario B fabrication, 150 m hydrostatic proof testing, and tank validation."),
        ("3", "Background and Motivation", "India's 7,500+ km coastline, ports, dams, pipelines, and aquaculture zones need safe, affordable submerged inspection. Leveraging the AICTE IDEA Lab at JISCE, AUSS applies rigorous pre-procurement engineering to deliver an indigenous, repairable underwater robotics platform."),
        ("4", "Problem Statement", "Seawater blocks RF signals at 534.7–864.4 dB/m (eliminating underwater GPS/Wi-Fi); pressure climbs ~100.4 mbar/m (buckling thin shells within metres); imported ROVs cost ₹20–50L+; and low-cost student builds lack fault isolation or proof testing."),
        ("5", "Need and Significance", "Reduces diver exposure, cuts inspection platform cost by ~85–90% vs. imported systems, builds multidisciplinary B.Tech engineering capability, and creates a reusable institutional testbed at JISCE."),
        ("6", "Project Objectives", "OBJ-1 Fault-isolated multi-processor architecture (Complete) | OBJ-2 56-equation quantitative closure (Complete) | OBJ-3 Hybrid R3.1 CAD 84-part assembly (Digital PASS) | OBJ-4 Custom 4L EPDB/CIB PCBs (In Review) | OBJ-5 CNC hull & 150 m proof test (Pending Funding) | OBJ-6 Controlled tank validation (Planned W19–W24)."),
        ("7", "Proposed Technological Solution", "6061-T6 Al inner hull (Ø130 OD / Ø120 ID × 5 mm wall × 400 mm L, 100 m design / 150 m proof target) inside a flooded 900 mm × Ø160 mm ASA fairing. 6× IP68 BLDC vectored thrusters (3 CW + 3 CCW), 6× 40A ESCs, Pixhawk 6C, RPi 4, Teensy 4.1 + PJRC Ethernet, Bar30 depth, BNO085 AHRS, Blue Robotics D-01 camera, 4× WetLink M10 penetrators, 30 m Cat6 STP tether, and 14.4 V 4S6P Samsung 35E pack (21 Ah / 302.4 Wh nom.)."),
        ("8", "System Architecture Overview", "Three isolated failure domains: (1) Pixhawk 6C / ArduSub flight control; (2) RPi 4 / BlueOS tether routing & topside QGC/YOLOv8/Mission Control; (3) Teensy 4.1 safety supervisor on PCB-02 CIB monitoring INA228 pack telemetry, BME280 internal P/T/H, leak probe & reed latch."),
        ("9", "Innovation and Differentiating Features", "Role-separated fault domains; 56-equation pre-build design gate tied to 166 BOM lines; hybrid R3.1 CNC + 35 printable part families; custom 4L EPDB & CIB PCBs; explicit telemetry freshness UX; and ACK-gated Stage-2 recovery concept."),
        ("10", "Engineering Feasibility Analysis", "Hull yield SF 23.45 & Windenburg–Trilling buckling SF 17.56 @ 100 m; 93.62 N analytical surge @ 55 A cap; 5.31–8.12 h analytical hotel endurance (4S10P, 0 prop.) / 1.36–5.07 h w/ prop.; 12–60 m RMS drift w/o DVL (Monte-Carlo); 100,000/100,000 codec round-trips exact."),
        ("11", "Current Development Progress", "Completed: Handbook Rev 8.0, 54-ref IEEE draft (unpublished), 166-line BOM audit, electrical audit (17 Dec 2026). Digital PASS: R3.1 CAD (84 parts, 0 collisions). In Review: KiCad 7 PCBs (ERC/DRC=0, GNIT review pending). PC Verified: Codec & C2 dashboard (simulated). Pending: ₹0 spent on physical hardware."),
        ("12", "Potential Applications and Beneficiaries", "Port/harbour inspection, dam & bridge-pier checks, river/reservoir monitoring, aquaculture net inspection, search-and-recovery sweeps, and STEM robotics labs."),
        ("13", "Comparison with Existing Technologies", "Hover AUVs (₹50L–₹2Cr+) and BlueROV2 Heavy (₹7L–₹15L) exceed typical academic budgets; hobby PVC builds (<₹50k) are unsafe at depth. AUSS Scenario B (₹3.00L domestic) delivers fault isolation, proof-testable metallurgy & modularity."),
        ("14", "Prototype Development Methodology", "Verification-gated S0–S4 progression: R3.1/GNIT freeze → Wave 1 dry bench & 4L PCB fab → M3 single-thruster thermal/current hold gate → CNC hull + 150 m proof & −50 kPa vacuum gate → integrated tank trials."),
        ("15", "Implementation Roadmap", "24 weeks from grant release (W0): M0 (W0–2), M1 (W2–7), M2 (W5–10), M3 HOLD GATE (W8–12), M4 PROOF GATE (W12–18), M5 (W16–20), M6 FINAL DEMO & THESIS (W20–24)."),
        ("16", "Detailed Financial Requirement (₹3,00,000)", "Scenario A core base: ₹2,17,939.52 pre-cont. + ₹10,896.98 (5%) = ₹2,28,836.50 (~₹2.30L historical). Scenario B upgrades (+₹71,163.50): Pixhawk 6C (+₹20,674), BR D-01 camera (+₹12,235), 4L PCB fab (+₹11,000), PCB ICs/coating (+₹10,680), 4× WetLink (+₹7,112), 4S6P pack (+₹5,192), PJRC Eth. (+₹533), reserve delta (+₹3,738). Pre-cont: ₹2,85,365.11 + ₹14,268.26 (5%) + ₹366.63 buffer = ₹3,00,000.00. Borrowed lab assets: ₹65,900 (17 tools @ ₹0). Excluded: ₹20.08L defense-sonar BOM. Deferred Stage-2 Rev C (Jetson 8GB + 4S10P): ₹3,74,702."),
        ("17", "Funding Utilisation Plan", "3 milestone-linked tranches: Tranche 1 (40%, ₹1,20,000) at W0; Tranche 2 (40%, ₹1,20,000) after M3 gate; Tranche 3 (20%, ₹60,000) after M4 150 m proof test."),
        ("18", "Expected Outcomes and Deliverables", "Proof-tested 6-DOF AUSS prototype, hydrostatic/vacuum logs, controlled tank demo video, final B.Tech thesis, IOP ERX journal submission, and full GST invoice audit ledger."),
        ("19", "Commercialisation Potential", "Prospective post-validation pathways: educational ROV/AUV lab kits, inspection-as-a-service for civil/port/aquaculture SMEs, and joint Stage-2 DST/iDEX/CSR R&D."),
        ("20", "Risk Assessment and Mitigation", "Key mitigations: 150 m proof gate & leak probe; M3 1× thruster test & 55 A firmware cap; commercial PDB fallback if custom PCB slips; early Week-1 ordering for imports; strict G/Y/R scope lock."),
        ("21", "Institutional Benefits to JIS Group", "Flagship deep-tech visibility, permanent multidisciplinary lab testbed, stronger external grant proposals, peer-reviewed research & IP pipeline, and Made in JIS entrepreneurial impact."),
        ("22", "Project Team and Supervisor", "Team (5 students, Dept. of ECE, 2023–2027): Saptarshi Majumder (Lead, 123231202072), Sneha Kumari Shaw (123231202080), Samridhya Das (123231202069), Debanjan Biswas (123231202019), Ayantika Biswas (123241202204). Supervisor: Dr. Moumita Pal, Associate Professor & HOD, ECE, JISCE."),
        ("23", "Conclusion and Funding Request", "We respectfully request ₹3,00,000 (Three Lakh Rupees) in milestone-gated prototype development funding from the Made in JIS Innovation & Funding Platform. Predecessor AUSD records (ICICET-2026 award & patent app. 202631069434 A) are distinct prior conceptual work and NOT claimed as AUSS outcomes."),
    ]
    for num, title, txt in sections:
        h(num, title)
        body(txt)

    # Compact category table
    h("16A", "Category-Wise Budget Summary (₹3,00,000 Exact)")
    tb = doc.add_table(rows=len(BUDGET_CATEGORIES_3L)+2, cols=3)
    tb.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, hd in enumerate(["Functional Category", "Allocated (₹)", "% Share"]):
        cc = tb.cell(0, i); cc._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="0B1F3A"/>'))
        rr = cc.paragraphs[0].add_run(hd); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(8.5); rr.font.bold = True; rr.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
    for ri, (cn, amt, _) in enumerate(BUDGET_CATEGORIES_3L, 1):
        for ci, val in enumerate([cn, fmt_inr(amt, 2), f"{amt/300000*100:.1f}%"]):
            cc = tb.cell(ri, ci); rr = cc.paragraphs[0].add_run(val); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(8.2)
    for ci, val in enumerate(["TOTAL MADE IN JIS REQUEST", "₹3,00,000.00", "100.0%"]):
        cc = tb.cell(len(BUDGET_CATEGORIES_3L)+1, ci)
        cc._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="E6F4EC"/>'))
        rr = cc.paragraphs[0].add_run(val); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(8.5); rr.font.bold = True

    out_docx = os.path.join(DIR_EDITABLE, "03_AUSS_Detailed_Funding_Proposal.docx")
    doc.save(out_docx)
    return out_docx

if __name__ == "__main__":
    print("Wrote:", build_pdf())
    print("Wrote:", build_docx())
