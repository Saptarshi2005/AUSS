# -*- coding: utf-8 -*-
"""Deliverable 01: Made in JIS Online Application Content (.docx and .txt)."""
import os, sys, shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    DIR_ONLINE, DIR_EDITABLE, PROJECT, TEAM, FINANCE, UPGRADE_ITEMS, fmt_inr
)

SHORT_DESC = (
    "AUSS (Autonomous Underwater Surveillance Submarine) is an indigenous, modular, 6-DOF underwater robotic platform "
    "developed by final-year B.Tech ECE students at JIS College of Engineering, Kalyani, under the supervision of "
    "Dr. Moumita Pal. Underwater infrastructure inspection, harbour monitoring, and water-body assessment traditionally "
    "rely on high-risk commercial divers or imported ROVs costing ₹20–50 lakh or more. AUSS addresses this gap through a "
    "compact 6061-T6 aluminium pressure hull (Ø130 mm OD / Ø120 mm ID × 400 mm internal length) housed within a modular "
    "ASA flooded fairing (900 mm × Ø160 mm), six vectored thrusters, dual-layer sensor and autopilot electronics "
    "(Pixhawk 6C/ArduSub, Raspberry Pi 4/BlueOS, Teensy 4.1 safety supervisor), and custom 4-layer power/interface PCBs "
    "on a 14.4 V DC 4S Li-ion bus (analytical hotel-load estimate: 5–8 h on 4S10P pack; pending experimental verification). "
    "The team has completed Phase II design, R3.1 CAD (84-part digital assembly), KiCad 7 PCB layouts (0 ERC/DRC errors), "
    "and simulated mission-control software. We request ₹3,00,000 from Made in JIS to procure components, fabricate the "
    "prototype, perform 150 m hydrostatic proof testing, and validate controlled underwater operation."
)

DETAILED_DESC = """PROBLEM STATEMENT
Underwater assets—harbour walls, jetty piles, dam intakes, bridges, pipelines, and aquaculture zones—require regular inspection. In India, this relies largely on human divers operating in turbid, hazardous waters or imported ROVs/AUVs costing ₹20–50 lakh+. Subsea physics adds steep challenges: seawater attenuates radio signals at 535–864 dB/m (eliminating GPS/Wi-Fi), pressure climbs ~100.4 mbar/m (buckling thin shells within metres), and hobby builds lack fault isolation or proof testing.

NEED FOR THE TECHNOLOGY
India needs an affordable, indigenous, modular, and rigorously engineered underwater robotic platform that lowers barriers for universities, utilities, ports, and environmental agencies—while building hands-on engineering capability in marine robotics, embedded control, power electronics, and pressure-vessel design.

PROPOSED SOLUTION
AUSS (Autonomous Underwater Surveillance Submarine) is a compact, modular, 6-DOF vectored underwater robotic platform built with COTS components, locally CNC-machined 6061-T6 aluminium pressure hardware, and 3D-printed ASA/PETG-CF structures. Its architecture separates depth-hold and thrust mixing (Pixhawk 6C / ArduSub), tethered HD video and MAVLink routing (Raspberry Pi 4 / BlueOS), and isolated safety supervision (Teensy 4.1 MCU on custom 4-layer PCBs). It runs on a 14.4 V nominal 4S Li-ion bus (11.2–16.8 V; 4S6P 21 Ah / 302.4 Wh in this build; earlier tables use generic 14.8 V notation) with live HD video streamed over a 30 m Cat6 Ethernet tether to QGroundControl and our custom Mission Control dashboard.

INNOVATIVE FEATURES
• Fault-Domain Separation: Isolates safety monitoring onto Teensy 4.1 so companion-PC crashes cannot disable recovery logic.
• Verification-Gated Design: 56 analytical equations tied to a 166-line audited BOM and 77-item verification register catch failure modes before spending ₹1.
• Hybrid R3.1 Modularity: Combines a proof-testable CNC 6061-T6 hull with 35 printable part families (68 pcs, 84-part assembly, 0 collisions) for low-cost repair.
• Scalable Architecture: Supports future Stage-2 onboard AI (Jetson Orin Nano 8 GB), acoustic altimetry, and recovery payloads.

TECHNICAL FEASIBILITY
The 5 mm 6061-T6 hull achieves an analytical yield safety factor of 23.45 and Windenburg–Trilling buckling safety factor of 17.56 at 100 m (150 m proof target = 1.51 MPa). Analytical hotel-load endurance is 5–8 hours with zero propulsion on a 4S10P 504 Wh pack (1.36–5.07 h with propulsion; proportional scaling for 4S6P). An independent 17 Dec 2026 electrical audit corrected bus protection, star grounding, and thruster balance prior to purchase.

CURRENT PROGRESS
AUSS is strictly at the digital design and PC-software stage (₹0 spent on hardware): completed Master Handbook (Rev 8.0), 54-reference IEEE-format draft (unpublished; target: IOP Engineering Research Express), R3.1 CAD (35/35 clean STL/STEP/3MF), KiCad 7 layouts for three custom 4-layer PCBs (0 ERC/DRC errors; GNIT review pending), PC-verified codec (100,000/100,000 exact), and a simulated Mission Control dashboard. Procurement, fabrication, and wet trials await funding.

APPLICATIONS, IMPACT & COMMERCIALISATION
Applications span harbour/jetty inspection, dam and bridge checks, river/reservoir monitoring, aquaculture net inspection, search-and-recovery sweeps, and STEM robotics labs. Expected impact includes safer inspections, ~85–90% lower platform cost than imports, and a reusable JISCE testbed. Prospective post-validation commercialisation includes educational ROV/AUV lab kits, inspection-as-a-service platforms, and joint R&D grants.

PURPOSE OF ₹3,00,000 FUNDING
Requested funds execute the audited Scenario B prototype: electronics/Pixhawk 6C/sensors (₹80,458), 6-DOF propulsion (₹40,120), 4S6P power (₹41,492), custom 4L PCBs (₹21,680), CNC hull (₹25,500), WetLink/sealing (₹23,286), 3D printing/fairing (₹12,100), tether/GCS (₹8,770), proof testing/safety (₹20,330), import/IGST (₹11,629), and 5.1% contingency reserve (₹14,635)—plus ₹65,900 of borrowed JISCE/IDEA Lab tools at ₹0 cash. The +₹70,000 over ~₹2.30L funds verified reliability upgrades, not price inflation."""

FUNDING_JUSTIFICATION = (
    "The previous documented B.Tech budget baseline was approximately ₹2,30,000 (Scenario A exact verified total: "
    "₹2,28,836.50, using domestic substitutions and omitting custom 4-layer PCBs and factory WetLink seals). "
    "For Made in JIS, the team requests ₹3,00,000 (exact Scenario B Enhanced Research Prototype: ₹2,85,365.11 "
    "pre-contingency + ₹14,268.26 [5%] contingency + ₹366.63 rounding/iteration reserve = ₹3,00,000.00). "
    "The additional ₹70,000 (₹71,163.50 vs. Scenario A) funds strictly essential engineering upgrades rather than "
    "inflated pricing: Pixhawk 6C + PM02 V3 (+₹20,674), Blue Robotics D-01 low-light HD camera (+₹12,235 incl. import), "
    "domestic 4-layer EPDB+CIB PCB fabrication (+₹11,000), PCB monitoring/protection ICs & MG 422B coating (+₹10,680), "
    "4× WetLink M10 factory penetrators (+₹7,112 incl. import), 4S6P battery upgrade (+₹5,192), Teensy PJRC Ethernet kit "
    "(+₹533 incl. import), and proportional contingency/iteration reserve (+₹3,738). Seventeen institutional lab tools "
    "valued at ₹65,900 are borrowed from AICTE IDEA Lab JISCE / ECE Lab at ₹0 cash outlay. An optional Stage-2 upgrade "
    "(onboard NVIDIA Jetson Orin Nano 8 GB + 4S10P pack, total ₹3,74,702) is transparently deferred outside this grant."
)

def build_txt():
    lines = [
        "==============================================================================",
        "AUSS — MADE IN JIS ONLINE APPLICATION CONTENT (COPY-PASTE READY)",
        "Prepared: 19 December 2026 | JIS College of Engineering, Kalyani (JIS Group)",
        "==============================================================================",
        "",
        "NOTE ON PORTAL SCREENSHOTS:",
        "The three screenshots referenced in the prompt were not attached in this session.",
        "Fields below match the exact required portal schema. Verify exact dropdown wording",
        "and the Campaigner's Declaration checkbox directly on the live portal before submitting.",
        "",
        "------------------------------------------------------------------------------",
        "1. RECOMMENDED IDEA CATEGORY (MANDATORY)",
        "------------------------------------------------------------------------------",
        "Primary Recommended Category : Robotics & Automation / Autonomous Systems",
        "                               (or 'Engineering & Deep-Tech Innovation' if grouped)",
        "Alternative Suitable Categories:",
        "  • Electronics, Embedded Systems & IoT",
        "  • Smart Infrastructure, Maritime & Surveillance Technology",
        "  • Environmental Monitoring & Clean Technology",
        "  • Defence, Security & Aerospace (only if civilian/dual-use track exists)",
        "  • Hardware Prototype / Student Innovation (R&D)",
        "",
        "------------------------------------------------------------------------------",
        "2. FINAL IDEA TITLE (MANDATORY)",
        "------------------------------------------------------------------------------",
        PROJECT["idea_title"],
        "",
        "Short Variant (if character limit applies):",
        "AUSS — Autonomous Underwater Surveillance Submarine",
        "",
        "------------------------------------------------------------------------------",
        "3. ONE-LINE PROJECT INTRODUCTION",
        "------------------------------------------------------------------------------",
        PROJECT["one_liner"],
        "",
        "------------------------------------------------------------------------------",
        "4. SHORT IDEA DESCRIPTION (~185 WORDS — FOR SUMMARY FIELDS)",
        "------------------------------------------------------------------------------",
        SHORT_DESC,
        "",
        "------------------------------------------------------------------------------",
        "5. DETAILED IDEA DESCRIPTION (~580 WORDS — PASTE INTO 'DESCRIBE YOUR IDEA')",
        "------------------------------------------------------------------------------",
        DETAILED_DESC,
        "",
        "------------------------------------------------------------------------------",
        "6. TEAM SIZE (OPTIONAL)",
        "------------------------------------------------------------------------------",
        f"Verified Team Size : {PROJECT['team_size']} (excluding Faculty Supervisor)",
        "Verified Student Team (Dept. of ECE, B.Tech Batch 2023–2027):",
    ]
    for sl, nm, roll, role, resp in TEAM:
        lines.append(f"  {sl}. {nm} — Roll No. {roll} ({role})")
    lines += [
        f"Faculty Supervisor : {PROJECT['supervisor']}, {PROJECT['supervisor_title']}, {PROJECT['institution']}",
        "",
        "------------------------------------------------------------------------------",
        "7. FUNDS NEEDED (₹) (MANDATORY — ENTER DIGITS ONLY)",
        "------------------------------------------------------------------------------",
        "300000",
        "(Formatted: ₹3,00,000 — Three Lakh Rupees)",
        "",
        "------------------------------------------------------------------------------",
        "8. FUNDING JUSTIFICATION (₹2,30,000 BASELINE → ₹3,00,000 REQUEST)",
        "------------------------------------------------------------------------------",
        FUNDING_JUSTIFICATION,
        "",
        "Key Upgrade Breakdown (Scenario A → Scenario B / Made in JIS ₹3,00,000):",
    ]
    for item, reason, ex, imp, tot in UPGRADE_ITEMS:
        lines.append(f"  • {item:<44s} +{fmt_inr(tot, 2):>11s}  ({reason})")
    lines += [
        "",
        "------------------------------------------------------------------------------",
        "9. KEY TECHNICAL & STATUS SNAPSHOT (FOR REVIEWER Q&A)",
        "------------------------------------------------------------------------------",
        f"Nominal DC Bus Voltage : {PROJECT['nominal_voltage']}",
        f"Estimated Endurance    : {PROJECT['endurance_target']}",
        f"Pressure Hull          : {PROJECT['hull_spec']}",
        f"External Fairing       : {PROJECT['fairing_spec']}",
        f"Current Status         : {PROJECT['stage_notice']}",
        "Predecessor Separation : ICICET-2026 Best Student Project Award (Aug 2026) and",
        "                         Indian Patent App. 202631069434 A (published 19 Jun 2026,",
        "                         not granted) belong to the predecessor AUSD concept with",
        "                         different student co-authors — NOT claimed as AUSS results.",
        "",
        "------------------------------------------------------------------------------",
        "10. RECOMMENDED UPLOAD-READY FILES (ALL < 30 MB EACH)",
        "------------------------------------------------------------------------------",
        "From folder: Made_in_JIS_Funding_Submission/02_Final_Upload_Ready_Documents/",
        "  [Essential] 02_AUSS_Executive_Summary.pdf",
        "  [Essential] 03_AUSS_Detailed_Funding_Proposal.pdf",
        "  [Essential] 04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pdf",
        "  [Essential] 05_AUSS_Budget_and_Fund_Utilisation.pdf",
        "  [Essential] 05_AUSS_Budget_and_Fund_Utilisation.xlsx",
        "  [Recommended] 06_AUSS_Technical_Overview.pdf",
        "  [Recommended] 07_AUSS_Development_Progress_and_Achievements.pdf",
        "  [Recommended] 08_AUSS_Project_Concept_Poster.pdf (or .png)",
        "  [Recommended] 09_AUSS_Implementation_and_Milestone_Roadmap.pdf",
        "  [Optional]    04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pptx",
        "",
        "11. CAMPAIGNER'S DECLARATION & TERMS:",
        "Do NOT let any automated tool accept this declaration. Review every field and",
        "confirm the declaration personally inside the Made in JIS portal before submission.",
        "==============================================================================",
    ]
    out_txt = os.path.join(DIR_ONLINE, "01_AUSS_Made_in_JIS_Application_Content.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return out_txt

def _set_cell_bg(cell, hex_col):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_col.lstrip("#")}"/>')
    tcPr.append(shd)

def _set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)

def build_docx():
    doc = docx.Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.65)
        sec.bottom_margin = Inches(0.6)
        sec.left_margin = Inches(0.7)
        sec.right_margin = Inches(0.7)

    normal = doc.styles["Normal"]
    normal.font.name = "DejaVu Sans"
    normal.font.size = Pt(9.5)
    normal.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # Header banner table
    hdr = doc.add_table(rows=1, cols=1)
    hdr.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = hdr.cell(0, 0)
    _set_cell_bg(c, "0B1F3A")
    _set_cell_margins(c, 220, 220, 260, 260)
    p = c.paragraphs[0]
    r = p.add_run("MADE IN JIS — ONLINE APPLICATION CONTENT")
    r.font.name = "DejaVu Sans"; r.font.size = Pt(9); r.font.bold = True; r.font.color.rgb = RGBColor(0x29, 0xB6, 0xD1)
    p2 = c.add_paragraph()
    p2.paragraph_format.space_before = Pt(4); p2.paragraph_format.space_after = Pt(2)
    r2 = p2.add_run("AUSS — Autonomous Underwater Surveillance Submarine")
    r2.font.name = "DejaVu Sans"; r2.font.size = Pt(17); r2.font.bold = True; r2.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    p3 = c.add_paragraph()
    p3.paragraph_format.space_after = Pt(0)
    r3 = p3.add_run(f"Copy-Paste Ready Submission Kit  |  {PROJECT['institution']} · {PROJECT['department']}  |  Requested: ₹3,00,000")
    r3.font.name = "DejaVu Sans"; r3.font.size = Pt(8.5); r3.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    def add_section(num, title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(4)
        pPr = p._p.get_or_add_pPr()
        pbdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="10" w:space="2" w:color="0E7C86"/></w:pBdr>')
        pPr.append(pbdr)
        rn = p.add_run(f"{num}. {title}")
        rn.font.name = "DejaVu Sans"; rn.font.size = Pt(11.5); rn.font.bold = True; rn.font.color.rgb = RGBColor(0x0B, 0x1F, 0x3A)

    def add_box(text, bg="F1F5F9"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        _set_cell_bg(cell, bg)
        _set_cell_margins(cell, 110, 110, 160, 160)
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:tcBorders {nsdecls("w")}><w:left w:val="single" w:sz="18" w:color="0E7C86"/><w:top w:val="single" w:sz="4" w:color="CBD5E1"/><w:right w:val="single" w:sz="4" w:color="CBD5E1"/><w:bottom w:val="single" w:sz="4" w:color="CBD5E1"/></w:tcBorders>'))
        for i, blk in enumerate(text.strip().split("\n\n")):
            para = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
            para.paragraph_format.space_after = Pt(4)
            para.paragraph_format.line_spacing = 1.18
            for j, ln in enumerate(blk.split("\n")):
                if j > 0:
                    para.add_run("\n")
                rr = para.add_run(ln)
                rr.font.name = "DejaVu Sans"
                rr.font.size = Pt(9.0)
                if ln.isupper() and len(ln) > 3 and not ln.startswith("•"):
                    rr.font.bold = True
                    rr.font.color.rgb = RGBColor(0x12, 0x3B, 0x66)
                else:
                    rr.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # Quick Portal Summary Table
    add_section("1", "Portal Field Quick-Reference Matrix")
    rows = [
        ("Idea Category (Mandatory)", "Primary: Robotics & Automation / Autonomous Systems\nAlternatives: Electronics, Embedded Systems & IoT | Smart Infrastructure & Maritime Technology | Environmental Monitoring & Clean Tech"),
        ("Idea Title (Mandatory)", PROJECT["idea_title"]),
        ("Short Title Variant", "AUSS — Autonomous Underwater Surveillance Submarine"),
        ("Team Size (Optional)", "5 (Verified B.Tech ECE student team; excludes Faculty Supervisor Dr. Moumita Pal)"),
        ("Funds Needed (₹) (Mandatory)", "300000   (Three Lakh Rupees — Scenario B Enhanced Research Prototype)"),
        ("Supporting Files Limit", "PDF, DOC, PPT, Image, Video · Max 30 MB per individual attachment"),
        ("Declaration & Terms", "To be reviewed and accepted personally by Team Lead on the live portal"),
    ]
    t = doc.add_table(rows=len(rows)+1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdrs = ["Portal Field", "Recommended Copy-Paste Entry"]
    for idx, h in enumerate(hdrs):
        cell = t.cell(0, idx)
        _set_cell_bg(cell, "123B66"); _set_cell_margins(cell, 80, 80, 120, 120)
        rr = cell.paragraphs[0].add_run(h)
        rr.font.name = "DejaVu Sans"; rr.font.size = Pt(8.8); rr.font.bold = True; rr.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for r_i, (k, v) in enumerate(rows, 1):
        bg = "FFFFFF" if r_i % 2 == 1 else "F1F5F9"
        c0, c1 = t.cell(r_i, 0), t.cell(r_i, 1)
        _set_cell_bg(c0, bg); _set_cell_bg(c1, bg)
        _set_cell_margins(c0, 70, 70, 110, 110); _set_cell_margins(c1, 70, 70, 110, 110)
        rk = c0.paragraphs[0].add_run(k); rk.font.name = "DejaVu Sans"; rk.font.size = Pt(8.6); rk.font.bold = True
        rv = c1.paragraphs[0].add_run(v); rv.font.name = "DejaVu Sans"; rv.font.size = Pt(8.6)
        if "300000" in v:
            rv.font.bold = True; rv.font.color.rgb = RGBColor(0x0E, 0x7C, 0x86)
    for row in t.rows:
        row.cells[0].width = Inches(2.2)
        row.cells[1].width = Inches(4.9)

    add_section("2", "One-Line Project Introduction")
    add_box(PROJECT["one_liner"], "E6F4F8")

    add_section("3", "Short Idea Description (~185 Words — Summary / Elevator Pitch)")
    add_box(SHORT_DESC)

    add_section("4", "Detailed Idea Description (~580 Words — Copy into 'Describe Your Idea')")
    add_box(DETAILED_DESC)

    add_section("5", "Funding Request & Justification (₹2,30,000 → ₹3,00,000)")
    add_box(FUNDING_JUSTIFICATION, "FEF5E7")

    p_sp = doc.add_paragraph(); p_sp.paragraph_format.space_before = Pt(4); p_sp.paragraph_format.space_after = Pt(2)
    ut = doc.add_table(rows=len(UPGRADE_ITEMS)+2, cols=3)
    ut.alignment = WD_TABLE_ALIGNMENT.CENTER
    uh = ["Incremental Upgrade Item (Scenario A → B)", "Additional Cost (₹)", "Engineering Justification"]
    for i, h in enumerate(uh):
        cc = ut.cell(0, i); _set_cell_bg(cc, "0B1F3A"); _set_cell_margins(cc, 70, 70, 95, 95)
        rr = cc.paragraphs[0].add_run(h); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(8.2); rr.font.bold = True; rr.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for r_i, (nm, rsn, ex, imp, tot) in enumerate(UPGRADE_ITEMS, 1):
        bg = "FFFFFF" if r_i % 2 == 1 else "F1F5F9"
        vals = [nm, f"+{fmt_inr(tot, 2)}", rsn]
        for ci, val in enumerate(vals):
            cc = ut.cell(r_i, ci); _set_cell_bg(cc, bg); _set_cell_margins(cc, 55, 55, 95, 95)
            para = cc.paragraphs[0]
            if ci == 1: para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            rr = para.add_run(val); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(7.9)
            if ci == 1: rr.font.bold = True
    # Total row
    for ci, val in enumerate(["TOTAL INCREMENTAL DELTA (ScA ₹2,28,836.50 → ₹3,00,000.00)", "+₹71,163.50", "Exact match to ₹3,00,000 (+₹70,000 vs. ~₹2.30L baseline)"]):
        cc = ut.cell(len(UPGRADE_ITEMS)+1, ci); _set_cell_bg(cc, "E6F4EC"); _set_cell_margins(cc, 70, 70, 95, 95)
        para = cc.paragraphs[0]
        if ci == 1: para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rr = para.add_run(val); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(8.0); rr.font.bold = True; rr.font.color.rgb = RGBColor(0x1B, 0x7A, 0x43)

    add_section("6", "Verified Project Team & Faculty Supervisor")
    tt = doc.add_table(rows=len(TEAM)+2, cols=4)
    tt.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(["Name", "Roll No.", "Role", "Primary Engineering Responsibility"]):
        cc = tt.cell(0, i); _set_cell_bg(cc, "123B66"); _set_cell_margins(cc, 65, 65, 90, 90)
        rr = cc.paragraphs[0].add_run(h); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(8.0); rr.font.bold = True; rr.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for r_i, (_, nm, roll, role, resp) in enumerate(TEAM, 1):
        bg = "FFFFFF" if r_i % 2 == 1 else "F1F5F9"
        for ci, val in enumerate([nm, roll, role, resp]):
            cc = tt.cell(r_i, ci); _set_cell_bg(cc, bg); _set_cell_margins(cc, 55, 55, 90, 90)
            rr = cc.paragraphs[0].add_run(val); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(7.9)
            if ci == 0: rr.font.bold = True
    # Supervisor row
    for ci, val in enumerate([PROJECT["supervisor"], "Faculty Guide", "Project Supervisor", f"{PROJECT['supervisor_title']}, {PROJECT['institution']}"]):
        cc = tt.cell(len(TEAM)+1, ci); _set_cell_bg(cc, "E6F4F8"); _set_cell_margins(cc, 60, 60, 90, 90)
        rr = cc.paragraphs[0].add_run(val); rr.font.name = "DejaVu Sans"; rr.font.size = Pt(7.9); rr.font.bold = (ci == 0)

    p_note = doc.add_paragraph()
    p_note.paragraph_format.space_before = Pt(8)
    rn = p_note.add_run("Note on Screenshot Availability & Integrity: ")
    rn.font.name = "DejaVu Sans"; rn.font.size = Pt(7.8); rn.font.bold = True; rn.font.color.rgb = RGBColor(0xB7, 0x79, 0x1F)
    rn2 = p_note.add_run("The three Made in JIS portal screenshots referenced in the brief were not attached in this session. Verify exact category dropdown wording and personally confirm the Campaigner's Declaration before final submission. Predecessor AUSD records (ICICET-2026 award & patent app. 202631069434 A) are NOT claimed as AUSS experimental outcomes.")
    rn2.font.name = "DejaVu Sans"; rn2.font.size = Pt(7.8); rn2.font.italic = True; rn2.font.color.rgb = RGBColor(0x5B, 0x6B, 0x7F)

    out_docx = os.path.join(DIR_ONLINE, "01_AUSS_Made_in_JIS_Application_Content.docx")
    doc.save(out_docx)
    shutil.copy2(out_docx, os.path.join(DIR_EDITABLE, "01_AUSS_Made_in_JIS_Application_Content.docx"))
    return out_docx

if __name__ == "__main__":
    print("Wrote:", build_txt())
    print("Wrote:", build_docx())
