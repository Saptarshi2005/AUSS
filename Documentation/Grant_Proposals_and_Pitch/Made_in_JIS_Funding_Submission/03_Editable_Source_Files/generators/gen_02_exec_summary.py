# -*- coding: utf-8 -*-
"""Deliverable 02: 2-Page Executive Summary PDF."""
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    DIR_UPLOAD, PROJECT, TEAM, FINANCE, BUDGET_CATEGORIES_3L,
    IMG_CAD_COMPLETE, CH_BUDGET_DONUT, fmt_inr, register_fonts, build_styles,
    C_NAVY, C_OCEAN, C_TEAL, C_CYAN, C_SKY, C_GOLD, C_GOLD_BG, C_GREEN, C_GREEN_BG,
    C_YELLOW, C_YELLOW_BG, C_RED, C_RED_BG, C_TEXT, C_MUTED, C_BORDER, C_PANEL, C_WHITE,
    HEX_NAVY, HEX_TEAL, HEX_GOLD, HEX_GREEN, HEX_OCEAN, HEX_MUTED, HEX_CYAN,
    SectionBar, callout_box, kpi_strip, styled_table, make_header_footer, image_fit
)

def build():
    register_fonts()
    S = build_styles()
    out_pdf = os.path.join(DIR_UPLOAD, "02_AUSS_Executive_Summary.pdf")
    W, H = A4
    lm, rm = 34, 34
    cw = W - lm - rm

    doc = SimpleDocTemplate(
        out_pdf, pagesize=A4,
        leftMargin=lm, rightMargin=rm, topMargin=38, bottomMargin=38,
        title="AUSS — Executive Summary (Made in JIS Funding Application)",
        author="Saptarshi Majumder | JIS College of Engineering",
    )

    story = []

    # ---- PAGE 1 HERO BANNER ----
    hero_html_l = (
        f'<font name="DVB" size="7.2" color="{HEX_CYAN}">MADE IN JIS INNOVATION &amp; FUNDING APPLICATION  ·  EXECUTIVE SUMMARY</font><br/>'
        f'<font name="DVB" size="18" color="#FFFFFF">AUSS</font><br/>'
        f'<font name="DVB" size="11.2" color="#E6F4F8">Autonomous Underwater Surveillance Submarine</font><br/>'
        f'<font name="DV" size="7.4" color="#CBD5E1">Indigenous, Modular, 6-DOF Underwater Robotic Platform for Smart Inspection, '
        f'Environmental Monitoring &amp; Applied Research</font>'
    )
    hero_html_r = (
        f'<font name="DVB" size="7.0" color="#F5B041">FUNDING REQUEST</font><br/>'
        f'<font name="DVB" size="17" color="#FFFFFF">₹3,00,000</font><br/>'
        f'<font name="DV" size="6.6" color="#CBD5E1">Three Lakh Rupees</font><br/>'
        f'<font name="DV" size="6.4" color="#E6F4F8">Scenario B Prototype<br/>+ ₹65,900 Lab Assets (@ ₹0)</font>'
    )
    hero = Table(
        [[Paragraph(hero_html_l, ParagraphStyle("hl", leading=15)),
          Paragraph(hero_html_r, ParagraphStyle("hr", leading=13, alignment=TA_RIGHT))]],
        colWidths=[cw * 0.72, cw * 0.28],
    )
    hero.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_NAVY),
        ("LINEBELOW", (0, 0), (-1, 0), 3, C_TEAL),
        ("LINEAFTER", (0, 0), (0, 0), 0.8, C_OCEAN),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 11),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(hero)
    story.append(Spacer(1, 6))

    # Meta strip
    meta_txt = (
        f"<b>Institution:</b> {PROJECT['institution']} &nbsp;|&nbsp; "
        f"<b>Dept.:</b> ECE (B.Tech 2023–2027) &nbsp;|&nbsp; "
        f"<b>Lead:</b> {PROJECT['team_lead']} ({PROJECT['team_lead_roll']}) &nbsp;|&nbsp; "
        f"<b>Supervisor:</b> {PROJECT['supervisor']} (HOD, ECE)"
    )
    story.append(callout_box(meta_txt, cw, bg=C_PANEL, border=C_OCEAN, pad=5,
                             style=ParagraphStyle("meta", fontName="DV", fontSize=6.8, leading=9.5, textColor=C_NAVY)))
    story.append(Spacer(1, 6))

    # KPI Strip
    story.append(kpi_strip([
        ("₹3,00,000", "REVISED REQUEST", "vs. ~₹2.30L prior baseline", HEX_TEAL),
        ("5–8 Hours*", "HOTEL ENDURANCE", "*Analytical 4S10P; 0 prop.", HEX_OCEAN),
        ("14.4 V DC", "NOMINAL 4S BUS", "11.2–16.8 V (INR18650-35E)", HEX_NAVY),
        ("100 m / 150 m", "DESIGN / PROOF", "6061-T6 Al (SF 17.56)", HEX_GREEN),
        ("₹0 Spent", "CURRENT SPEND", "Design & CAD stage only", HEX_GOLD),
    ], cw))
    story.append(Spacer(1, 7))

    # Two-column: Problem/Opportunity + Proposed Solution + CAD visual
    left_html = (
        f'<font name="DVB" size="8.8" color="{HEX_NAVY}">1. PROBLEM &amp; OPPORTUNITY</font><br/>'
        f'<font name="DV" size="7.5" color="#1E293B">Inspecting harbours, jetty piles, dams, pipelines, and reservoirs '
        f'currently forces reliance on hazardous human diving or imported ROVs/AUVs costing <b>₹20–50 lakh+</b>. '
        f'Subsea physics makes low-cost design unforgiving: seawater blocks RF signals at <b>535–864 dB/m</b> '
        f'(no GPS/Wi-Fi underwater), pressure climbs ~100.4 mbar/m, and unengineered shells buckle within metres. '
        f'There is a clear opportunity for an indigenous, modular, repairable underwater robotic platform priced '
        f'for Indian universities, utilities, and industry.</font><br/><br/>'
        f'<font name="DVB" size="8.8" color="{HEX_NAVY}">2. PROPOSED SOLUTION</font><br/>'
        f'<font name="DV" size="7.5" color="#1E293B"><b>AUSS</b> combines a CNC-machined <b>6061-T6 aluminium pressure hull</b> '
        f'(Ø130 OD / Ø120 ID × 5 mm wall × 400 mm internal L) inside a flooded <b>900 mm × Ø160 mm ASA fairing</b> '
        f'with <b>6-DOF vectored propulsion</b> (3 CW + 3 CCW), <b>Bar30 depth</b>, <b>BNO085 9-DOF AHRS</b>, '
        f'<b>Blue Robotics D-01 low-light HD camera</b>, and a <b>30 m Cat6 Ethernet tether</b> linked to QGroundControl '
        f'and our custom Mission Control web dashboard (simulated demo ready; YOLOv8 vision runs topside in Scenario B).</font>'
    )
    img_cad = image_fit(IMG_CAD_COMPLETE, cw * 0.44, 155)
    cap_cad = Paragraph("<b>Authentic CAD Rev R3.1 Assembly</b> (pre-fabrication; 84 parts, 0 collisions, 35 printable part families).",
                        ParagraphStyle("cc", fontName="DVI", fontSize=6.2, leading=8, textColor=C_MUTED, alignment=TA_CENTER))
    t_top = Table(
        [[Paragraph(left_html, ParagraphStyle("lt", leading=10.8)), [img_cad, Spacer(1, 2), cap_cad]]],
        colWidths=[cw * 0.54, cw * 0.46],
    )
    t_top.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("RIGHTPADDING", (0, 0), (0, 0), 10),
        ("LEFTPADDING", (1, 0), (1, 0), 4),
        ("RIGHTPADDING", (1, 0), (1, 0), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(t_top)
    story.append(Spacer(1, 7))

    # 3. Technological Innovation (4 pillars)
    story.append(SectionBar("3", "KEY TECHNOLOGICAL INNOVATIONS", cw))
    story.append(Spacer(1, 4))
    inno_data = [
        [Paragraph("<b>Role-Separated Fault Domains</b>", S["td_b"]),
         Paragraph("<b>56-Equation Design Gate</b>", S["td_b"]),
         Paragraph("<b>Hybrid R3.1 Modular Hull</b>", S["td_b"]),
         Paragraph("<b>Custom 4-Layer PCB Stack</b>", S["td_b"])],
        [Paragraph("Pixhawk 6C (control), RPi 4 (BlueOS tether) &amp; isolated Teensy 4.1 (safety FSM) prevent companion-PC crashes from disabling recovery.", S["td"]),
         Paragraph("Coupled hull buckling (SF 17.56), drag, battery &amp; drift analysis tied to 166 BOM lines &amp; 77 EVR checks <i>before</i> spending ₹1.", S["td"]),
         Paragraph("Proof-testable CNC 6061-T6 core + 35 printable ASA/PETG-CF part families (68 pcs) for rapid, low-cost institutional repair.", S["td"]),
         Paragraph("Dedicated EPDB (power, ideal diode, INA228, eFuse) &amp; CIB (3.3 V Teensy isolation, ESD) — KiCad 7, 0 ERC/DRC errors.", S["td"])],
    ]
    ti = Table(inno_data, colWidths=[cw/4]*4)
    ti.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), C_SKY),
        ("BACKGROUND", (0, 1), (-1, 1), C_WHITE),
        ("LINEABOVE", (0, 0), (-1, 0), 1.8, C_TEAL),
        ("GRID", (0, 0), (-1, -1), 0.4, C_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(ti)
    story.append(Spacer(1, 7))

    # 4. Current Development Status (Honest Separation)
    story.append(SectionBar("4", "VERIFIED CURRENT DEVELOPMENT STATUS (AS OF 19 DEC 2026)", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    status_rows = [
        [Paragraph("Workstream", S["th"]), Paragraph("Key Verified Output / Metric", S["th"]), Paragraph("Status", S["th_c"])],
        [Paragraph("System Eng. &amp; Calculations", S["td_b"]), Paragraph("MERH Rev 8.0 handbook; 54-ref IEEE draft (unpublished); 56 analytical eqs; hull SF 17.56", S["td"]), Paragraph("<b>COMPLETED</b>", ParagraphStyle("sc1", parent=S["td_c"], textColor=C_GREEN))],
        [Paragraph("Mechanical CAD (Rev R3.1)", S["td_b"]), Paragraph("35 printable part families / 68 pcs (STL+STEP+3MF); 84-part assembly, 0 collisions", S["td"]), Paragraph("<b>DIGITAL PASS</b>", ParagraphStyle("sc2", parent=S["td_c"], textColor=C_TEAL))],
        [Paragraph("Custom PCBs (Rev A)", S["td_b"]), Paragraph("KiCad 7 EPDB, CIB &amp; VBED (deferred); 0 ERC/DRC errors; GNIT external review pending", S["td"]), Paragraph("<b>IN REVIEW</b>", ParagraphStyle("sc3", parent=S["td_c"], textColor=C_YELLOW))],
        [Paragraph("Software &amp; C2 Dashboard", S["td_b"]), Paragraph("100,000/100,000 codec round-trips; React/FastAPI dashboard (simulated data only)", S["td"]), Paragraph("<b>PC VERIFIED</b>", ParagraphStyle("sc4", parent=S["td_c"], textColor=C_YELLOW))],
        [Paragraph("Procurement, Build &amp; Wet Test", S["td_b"]), Paragraph("Zero hardware purchased (₹0 spent); 150 m proof &amp; pool trials await funding", S["td"]), Paragraph("<b>PENDING GRANT</b>", ParagraphStyle("sc5", parent=S["td_c"], textColor=C_RED))],
    ]
    ts = styled_table(status_rows, [cw*0.26, cw*0.56, cw*0.18], font_size=7.0, pad_v=3.5, pad_h=5,
                      extra_styles=[
                          ("BACKGROUND", (2, 1), (2, 1), C_GREEN_BG),
                          ("BACKGROUND", (2, 2), (2, 2), C_SKY),
                          ("BACKGROUND", (2, 3), (2, 4), C_YELLOW_BG),
                          ("BACKGROUND", (2, 5), (2, 5), C_RED_BG),
                          ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                      ])
    story.append(ts)
    story.append(Spacer(1, 5))

    story.append(callout_box(
        "<b>Integrity Notice:</b> All endurance, depth, and thrust metrics are <b>analytical / design targets</b>—not yet experimentally measured in water. "
        "Note on predecessor records: ICICET-2026 Best Student Project Award (Aug 2026) and Indian Patent App. 202631069434 A (published, not granted) belong "
        "to the predecessor <i>AUSD</i> concept (different co-authors) and are NOT claimed as AUSS experimental outcomes.",
        cw, bg=C_GOLD_BG, border=C_GOLD, pad=5,
        style=ParagraphStyle("in", fontName="DV", fontSize=6.7, leading=9.3, textColor=C_TEXT)))

    # ---- PAGE 2 ----
    story.append(PageBreak())

    story.append(SectionBar("5", "FUNDING REQUIREMENT & TRANSPARENT ALLOCATION (₹3,00,000)", cw))
    story.append(Spacer(1, 5))

    story.append(Paragraph(
        "The earlier rounded project baseline was <b>~₹2,30,000</b> (Scenario A verified total: <b>₹2,28,836.50</b> — domestic substitutions, no custom 4-layer PCBs or factory WetLink seals). "
        "The <b>₹3,00,000</b> Made in JIS request funds <b>Scenario B (Enhanced Research Prototype)</b>: <b>₹2,85,365.11</b> pre-contingency + <b>₹14,268.26 (5%)</b> contingency + "
        "<b>₹366.63</b> iteration/rounding reserve = <b>₹3,00,000.00 exact</b>. Seventeen institutional lab assets valued at <b>₹65,900</b> are borrowed from AICTE IDEA Lab JISCE / ECE Lab at ₹0 cash outlay. "
        "<i>(Superseded ₹20.08L defense-sonar BOM and unrelated corporate DPRs are completely excluded; optional onboard Jetson Orin Nano 8 GB + 4S10P Stage-2 upgrade totals ₹3,74,702.)</i>",
        S["body_sm"]
    ))
    story.append(Spacer(1, 4))

    # Donut chart
    story.append(image_fit(CH_BUDGET_DONUT, cw, 128))
    story.append(Spacer(1, 2))

    # Compact reconciliation table
    fin_rows = [
        [Paragraph("Budget Baseline / Comparison", S["th"]),
         Paragraph("Pre-Cont. (₹)", S["th_r"]),
         Paragraph("Reserve / Cont.", S["th_r"]),
         Paragraph("Total Cash (₹)", S["th_r"]),
         Paragraph("Scope Summary", S["th"])],
        [Paragraph("Scenario A — Core B.Tech (Prior ~₹2.30L)", S["td"]),
         Paragraph("₹2,17,939.52", S["td_r"]),
         Paragraph("₹10,896.98 (5%)", S["td_r"]),
         Paragraph("₹2,28,836.50", S["td_r"]),
         Paragraph("Domestic 6-DOF ROV; omits Pixhawk 6C, D-01, 4L PCBs", S["td"])],
        [Paragraph("<b>+ Upgrades (Justifies +₹70k Provision)</b>", S["td_b"]),
         Paragraph("<b>+₹67,425.59</b>", S["td_rb"]),
         Paragraph("<b>+₹3,737.91</b>", S["td_rb"]),
         Paragraph("<b>+₹71,163.50</b>", S["td_rb"]),
         Paragraph("Pixhawk 6C, BR D-01, 4L PCBs, WetLink, 4S6P, PJRC", S["td"])],
        [Paragraph("<b>Made in JIS Request (Scenario B)</b>", S["td_b"]),
         Paragraph("<b>₹2,85,365.11</b>", S["td_rb"]),
         Paragraph("<b>₹14,634.89 (5.1%)</b>", S["td_rb"]),
         Paragraph("<b>₹3,00,000.00</b>", S["td_rb"]),
         Paragraph("<b>Complete prototype, proof-tested &amp; validated</b>", S["td_b"])],
        [Paragraph("Borrowed Lab Assets (17 Tools, Non-Cash)", S["td"]),
         Paragraph("₹65,900.00", S["td_r"]),
         Paragraph("—", S["td_r"]),
         Paragraph("₹0.00 Cash", S["td_r"]),
         Paragraph("IDEA Lab / ECE Lab tools (scope, PSU, printer, etc.)", S["td"])],
        [Paragraph("Optional Stage-2 (Proposed Rev C)", S["td"]),
         Paragraph("₹3,56,859.26", S["td_r"]),
         Paragraph("₹17,842.96 (5%)", S["td_r"]),
         Paragraph("₹3,74,702.22", S["td_r"]),
         Paragraph("Deferred: onboard Jetson Orin Nano 8 GB + 4S10P", S["td"])],
    ]
    story.append(styled_table(fin_rows, [cw*0.30, cw*0.145, cw*0.145, cw*0.14, cw*0.27], font_size=6.5, pad_v=2.2, pad_h=4,
                              extra_styles=[("BACKGROUND", (0, 3), (-1, 3), C_GREEN_BG)]))
    story.append(Spacer(1, 5))

    # Section 6: Expected Outcomes + Applications + Institutional Significance (2-col)
    col_l = (
        f'<font name="DVB" size="7.8" color="{HEX_NAVY}">6. EXPECTED DELIVERABLES (24 WEEKS POST-W0)</font><br/>'
        f'<font name="DV" size="6.7" color="#1E293B">'
        f'• <b>M0–M1 (W0–7):</b> R3.1 freeze, dry bench bring-up &amp; ArduSub calibration.<br/>'
        f'• <b>M2–M3 (W5–12):</b> Custom 4L PCBs, 30 m tether &amp; 1× thruster current gate.<br/>'
        f'• <b>M4 (W12–18):</b> CNC 6061-T6 hull + 150 m hydrostatic &amp; −50 kPa vacuum proof.<br/>'
        f'• <b>M5–M6 (W16–24):</b> Full integration, depth-hold tank demo, thesis &amp; IOP paper.</font><br/><br/>'
        f'<font name="DVB" size="7.8" color="{HEX_NAVY}">7. POTENTIAL APPLICATIONS</font><br/>'
        f'<font name="DV" size="6.7" color="#1E293B">'
        f'• Harbour, jetty-pile, dam intake &amp; submerged pipeline visual inspection.<br/>'
        f'• Inland reservoir, river &amp; aquaculture water-quality &amp; net monitoring.<br/>'
        f'• Search-and-recovery support reducing diver risk in turbid waters.<br/>'
        f'• Indigenous undergraduate/postgraduate robotics &amp; AI testbed.</font>'
    )
    col_r = (
        f'<font name="DVB" size="7.8" color="{HEX_NAVY}">8. INSTITUTIONAL &amp; INDUSTRIAL SIGNIFICANCE</font><br/>'
        f'<font name="DV" size="6.7" color="#1E293B">'
        f'• Positions <b>JISCE &amp; JIS Group</b> as a regional hub for indigenous marine '
        f'robotics and multidisciplinary ECE–ME–AI capstone innovation.<br/>'
        f'• Generates reusable lab IP: calibrated 6-DOF testbed, custom 4-layer EPDB/CIB '
        f'PCBs, R3.1 modular CAD library &amp; Mission Control software.<br/>'
        f'• Enables future <b>industry–academia collaboration</b>, external DST/iDEX/CSR '
        f'grants (Stage-2 Jetson/sonar path), and peer-reviewed publications.<br/>'
        f'• Establishes a credible entrepreneurial foundation for affordable Indian '
        f'educational ROV kits and inspection-as-a-service prototypes.</font><br/><br/>'
        f'<font name="DVB" size="7.8" color="{HEX_NAVY}">9. FUNDING TRANCHE STRUCTURE</font><br/>'
        f'<font name="DV" size="6.7" color="#1E293B">'
        f'• <b>Tranche 1 (40%, ₹1.20L):</b> W0 — Wave 1 bench, FC, sensors &amp; 4L PCBs.<br/>'
        f'• <b>Tranche 2 (40%, ₹1.20L):</b> Post-M3 gate — 5× thrusters, 4S6P &amp; CNC hull.<br/>'
        f'• <b>Tranche 3 (20%, ₹0.60L):</b> Post-M4 proof — Integration, tank trials &amp; closeout.</font>'
    )
    t_two = Table(
        [[Paragraph(col_l, ParagraphStyle("cl", leading=9.2)), Paragraph(col_r, ParagraphStyle("cr", leading=9.2))]],
        colWidths=[cw * 0.49, cw * 0.51],
    )
    t_two.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, -1), C_PANEL),
        ("BOX", (0, 0), (-1, -1), 0.5, C_BORDER),
        ("LINEBEFORE", (1, 0), (1, 0), 0.6, C_BORDER),
        ("LINEABOVE", (0, 0), (-1, 0), 2.0, C_TEAL),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(t_two)
    story.append(Spacer(1, 5))

    # 10. Team & Supervisor Compact Card
    story.append(SectionBar("10", "PROJECT TEAM & FACULTY SUPERVISOR", cw, C_NAVY))
    story.append(Spacer(1, 3))
    team_rows = [
        [Paragraph("#", S["th_c"]), Paragraph("Name", S["th"]), Paragraph("Roll No.", S["th_c"]),
         Paragraph("Role", S["th"]), Paragraph("Core Domain", S["th"])],
    ]
    for sl, nm, roll, role, resp in TEAM:
        team_rows.append([
            Paragraph(sl, S["td_c"]), Paragraph(f"<b>{nm}</b>", S["td"]), Paragraph(roll, S["td_c"]),
            Paragraph(role, S["td"]), Paragraph(resp.split(";")[0], S["td"]),
        ])
    team_rows.append([
        Paragraph("★", S["td_c"]),
        Paragraph(f"<b>{PROJECT['supervisor']}</b>", S["td"]),
        Paragraph("Faculty", S["td_c"]),
        Paragraph("<b>Project Supervisor</b>", S["td_b"]),
        Paragraph(f"{PROJECT['supervisor_title']}, JISCE", S["td"]),
    ])
    story.append(styled_table(team_rows, [cw*0.04, cw*0.23, cw*0.14, cw*0.17, cw*0.42],
                              font_size=6.5, pad_v=2.0, pad_h=3.5,
                              extra_styles=[("BACKGROUND", (0, 6), (-1, 6), C_SKY)]))
    story.append(Spacer(1, 4))

    # Call-to-action bar
    cta = Table([[Paragraph(
        f'<font name="DVB" size="8.2" color="#FFFFFF">DECISION REQUESTED: Sanction </font>'
        f'<font name="DVB" size="9.0" color="#F5B041">₹3,00,000</font>'
        f'<font name="DVB" size="8.2" color="#FFFFFF"> in milestone-gated prototype funding to convert a verified digital submarine design into a proof-tested, working Made in JIS innovation.</font>',
        ParagraphStyle("cta", alignment=TA_CENTER, leading=11)
    )]], colWidths=[cw])
    cta.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_NAVY),
        ("LINEBEFORE", (0, 0), (0, -1), 4, C_GOLD),
        ("LINEAFTER", (-1, 0), (-1, -1), 4, C_GOLD),
        ("TOPPADDING", (0, 0), (-1, -1), 6.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6.5),
    ]))
    story.append(cta)

    hf = make_header_footer("Executive Summary", "AUSS-MIJ-2026-D02", skip_first=True)
    doc.build(story, onFirstPage=hf, onLaterPages=hf)
    return out_pdf

if __name__ == "__main__":
    print("Wrote:", build())
