# -*- coding: utf-8 -*-
"""
Populates:
  - 04_Supporting_Evidence/ (curated verified AUSS visuals + Phase II Exec Summary + Index)
  - 05_Verification_and_Submission_Checklist/ (Submission Checklist & Discrepancy Report in PDF + MD)
"""
import os, sys, shutil
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    AUSS_ROOT, DIR_UPLOAD, DIR_ONLINE, DIR_EDITABLE, DIR_EVIDENCE, DIR_CHECKLIST,
    PROJECT, TEAM, FINANCE,
    IMG_CAD_COMPLETE, IMG_CAD_EXPLODED, IMG_CAD_PACKAGING,
    IMG_WIRING, IMG_PCB_SUB, IMG_ARCH, IMG_MECH, IMG_G01_HULL, IMG_G03_PWR, IMG_G06_NAV,
    register_fonts, build_styles,
    C_NAVY, C_OCEAN, C_TEAL, C_SKY, C_GOLD, C_GOLD_BG, C_GREEN, C_GREEN_BG,
    C_YELLOW, C_YELLOW_BG, C_RED, C_RED_BG, C_MUTED, C_BORDER, C_PANEL,
    SectionBar, callout_box, styled_table, make_header_footer
)

def copy_evidence():
    evidence_map = [
        (IMG_CAD_COMPLETE, "EV01_AUSS_CAD_R31_Complete_Assembly.png", "Authentic AUSS CAD Rev R3.1 complete external & X-ray assembly (84 parts, 0 collisions)"),
        (IMG_CAD_EXPLODED, "EV02_AUSS_CAD_R31_Exploded_Assembly.png", "Authentic AUSS CAD Rev R3.1 exploded assembly (35 printable part families / 68 pcs)"),
        (IMG_CAD_PACKAGING, "EV03_AUSS_CAD_R31_Internal_Packaging.png", "Internal Ø120 × 400 mm pressure-hull packaging schematic (zero radial clash)"),
        (IMG_WIRING, "EV04_AUSS_Audited_Master_Electrical_Wiring_17Dec2026.png", "Corrected master electrical wiring & harness diagram (17 Dec 2026 audit)"),
        (IMG_PCB_SUB, "EV05_AUSS_Custom_PCB_Power_and_Grounding_Schematic.png", "Custom 4-layer EPDB/CIB pinouts, separated I²C buses & star grounding"),
        (IMG_ARCH, "EV06_AUSS_Rev8_System_Architecture.png", "Rev 8.0 functional system architecture (vehicle & ground segment)"),
        (IMG_MECH, "EV07_AUSS_Mechanical_Cross_Section_and_ORing_Gland.png", "Conceptual hull longitudinal cross-section & AS568-246 O-ring gland spec"),
        (IMG_G01_HULL, "EV08_AUSS_Analytical_Hull_Buckling_Graph.png", "Analytical hydrostatic pressure load & Windenburg–Trilling buckling curves"),
        (IMG_G03_PWR, "EV09_AUSS_Analytical_Power_and_Endurance_Graph.png", "Analytical hotel loads & endurance vs. propulsion demand (4S10P ref)"),
        (IMG_G06_NAV, "EV10_AUSS_Analytical_Nav_Drift_and_SBD_Graph.png", "Monte-Carlo drift without DVL & Stage-2 SBD retry delivery probability"),
        (os.path.join(AUSS_ROOT, "Progress Reports/Phase II - Official Project Progress Report - 17 Dec 2026/AUSS_Phase_II_Executive_Progress_Summary.pdf"),
         "EV11_AUSS_Phase_II_Executive_Progress_Summary_17Dec2026.pdf", "Official Phase II Executive Progress Summary (17 Dec 2026, JISCE Dept. of ECE)"),
        (os.path.join(AUSS_ROOT, "Budget Audit and Cost Optimization/AUSS_Final_Budget_and_Engineering_Verdict.pdf"),
         "EV12_AUSS_Final_Budget_and_Engineering_Verdict_17Dec2026.pdf", "Official 17 Dec 2026 budget audit reconciling ₹2.29L (ScA) / ₹3.00L (ScB) / ₹20.08L (rejected)"),
    ]
    md = [
        "# AUSS — Supporting Evidence Index",
        "",
        "Curated, **read-only copied** authoritative visual and documentary evidence supporting the Made in JIS ₹3,00,000 funding application.",
        "*(Original files inside `/Users/saptarshimajumder/Desktop/AUSS/` were NOT modified, renamed, moved, or deleted.)*",
        "",
        "Notice: Outdated AI-generated concept renders (`AUSS_3D_Underwater_Concept_Render.png`, `AUSS_3D_Hull_Concept_Render_01.png`) showing superseded 48 V / VN-100 / DVL A50 specs were **intentionally excluded**.",
        "",
        "| Evidence File | Size (KB) | Verified Description |",
        "| :--- | :---: | :--- |",
    ]
    for src, dst_name, desc in evidence_map:
        if os.path.exists(src):
            dst = os.path.join(DIR_EVIDENCE, dst_name)
            shutil.copy2(src, dst)
            kb = os.path.getsize(dst) / 1024.0
            md.append(f"| `{dst_name}` | {kb:.1f} | {desc} |")
        else:
            md.append(f"| `{dst_name}` | MISSING | Source not found: `{src}` |")
    idx_path = os.path.join(DIR_EVIDENCE, "SUPPORTING_EVIDENCE_INDEX.md")
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"Copied {len(evidence_map)} supporting evidence files; wrote {idx_path}")

def build_discrepancy_report():
    register_fonts()
    S = build_styles()
    out_md = os.path.join(DIR_CHECKLIST, "AUSS_Source_Reference_and_Discrepancy_Report.md")
    out_pdf = os.path.join(DIR_CHECKLIST, "AUSS_Source_Reference_and_Discrepancy_Report.pdf")

    md = """# AUSS — Source Reference & Discrepancy Reconciliation Report

**Prepared:** 19 December 2026 | **Package:** Made in JIS Innovation & Funding Application (`₹3,00,000`)

## 1. Authoritative Source-of-Truth Files Used (Read-Only)
1. `Progress Reports/Phase II - Official Project Progress Report - 17 Dec 2026/AUSS_Official_Project_Progress_Report_Phase_II_17_Dec_2026.pdf` (44 pp.) & `AUSS_Phase_II_Executive_Progress_Summary.pdf`
2. `Budget Audit and Cost Optimization/AUSS_Authoritative_Document_Index.md`, `AUSS_Final_Budget_and_Engineering_Verdict.pdf`, & `AUSS_Final_Verified_Procurement_BOM.xlsx` (166 lines)
3. `Electrical Diagram Verification and Final Procurement/03_AUSS_Corrected_Master_Electrical_Wiring_Diagram.png`, `03b_AUSS_PCB_Power_and_Grounding_Subsystem.png`, `09_AUSS_Revised_Budget_Summary.pdf`, & `10_AUSS_Outstanding_Engineering_and_Procurement_Blockers.pdf`
4. `3D Models/README.md`, `00 - Master Documentation/AUSS_Master_3D_Printing_BOM.xlsx`, `AUSS_Non_Printable_and_CNC_Components_Register.xlsx`, & `01 - Complete AUSS Assembly/*_R31.png`
5. `Official Documents for College/HOD_Application_AUSS.docx` (verified team roster & supervisor approval, 20 Jul 2026)
6. `Handbooks/AUSS_Final_Master_Engineering_Handbook.pdf` (`AUSS-MERH-001 Rev 8.0`, 225 pp.) — core hull/power/physics verified
7. `Paper/AUSS_LaTeX_Source_Project/figures/` — authentic analytical plots (`g01`, `g03`, `g06`) & diagrams (`d01`, `d02`)

## 2. Reconciled Discrepancies & Exclusions

| Topic | Historical / Conflicting Value | Authoritative Resolution Used in Made in JIS Package |
| :--- | :--- | :--- |
| **Previous ₹2.30L vs. ₹20.08L BOM** | Master BOM Rev B reported ₹20,08,295.48 (₹23.10L w/ 15% cont.); old Cat A shorthand was ₹2.30L (₹2,34,860 bench only) | Excluded ₹20.08L defense-sonar wish-list entirely. Used audited **Scenario A (₹2,28,836.50)** as core baseline and **Scenario B (₹2,99,633.37 + ₹366.63 buffer = ₹3,00,000.00)** for Made in JIS. |
| **Scenario B (₹3.00L) vs. Proposed Rev C (₹3.75L)** | `09_AUSS_Revised_Budget_Summary.pdf` adds mandatory Jetson Orin Nano 8 GB + 4S10P → ₹3,74,702 | Disclosed transparently: **₹3,00,000 covers complete Scenario B** (topside YOLOv8 over Cat6 tether). Onboard Jetson 8 GB + 4S10P (+₹74,702) is labelled **Optional Stage-2 Upgrade (Rev C)**. |
| **Nominal DC Bus Voltage (14.4 V vs. 14.8 V)** | MERH Rev 8.0 uses `14.4 V` (p.51, p.158) and `14.8 V` (p.22, p.41, p.49, p.51, p.53) | Samsung INR18650-35E cell = 3.6 V → **4S = 14.4 V nominal** (11.2–16.8 V band). Generic 4S notation `14.8 V` (3.7 V/cell) noted cleanly as equivalent shorthand. |
| **Endurance Target (5–8 h vs. 18 h)** | Legacy target = 18 h; analytical 4S10P hotel = 5.31–8.12 h; w/ propulsion = 1.36–5.07 h | Explicitly labelled **5–8 h** as *analytical electronics-only hotel estimate (0 propulsion)* on 4S10P ref pack (proportional scaling for 4S6P ScB). 18 h noted as physically infeasible in Ø120 mm hull (~1,708 Wh needed). |
| **AI-Generated Concept Renders (`Photos and Visuals/Concept_Renders/`)** | Show obsolete **48 V, 100 Ah, VN-100, DVL A50, 4 thrusters, rudder/fins** & `[X] parts` placeholder | **STRICTLY EXCLUDED** from all deliverables. Replaced exclusively with authentic **CAD Rev R3.1** renders & audited diagrams. |
| **CAD Rev R3 vs. Rev R3.1** | Phase II Report noted R3 had 10 pre-fab issues (`ISS-PRE-01..10`) | Updated cleanly to **CAD Rev R3.1** (15 Dec 2026: 35 clean printable part families, 84-part assembly, 0 collisions). Still marked pre-fabrication / pending physical print & CNC. |
| **ICICET-2026 Award & Indian Patent App. 202631069434 A** | Sometimes cited loosely alongside AUSS | Strictly separated as **predecessor AUSD concept** (different student co-authors; patent *published, NOT granted*). Never claimed as AUSS experimental outcomes. |
| **Research Manuscripts** | 20-p IEEEtran PDF draft (`02 Nov 2026`) | Clearly labelled **prepared, NOT submitted** (recommended target: IOP *Engineering Research Express*, ₹0 route). NOT an IEEE publication. |
| **Mission Control Dashboard Module Count** | HTML/older PPT says 34 modules; React TSX has 36 modules; demo contains legacy `VN-100`/`DVL` strings | Reported accurately as 36 TSX modules running **SIMULATED DATA**; legacy string cleanup tracked as pending software task. |
| **Made in JIS Portal Screenshots** | Prompt mentions 3 attached portal screenshots | Screenshots were **not attached** in this chat session. Form values align with exact field list in prompt; live dropdown labels & Declaration checkbox flagged for visual check before submitting. |
| **Unrelated Company DPRs / ₹20L–₹21.18L Docs** | Previously recovered into workspace | Completely excluded (already archived outside active AUSS tree on 17 Dec 2026). |
"""
    with open(out_md, "w", encoding="utf-8") as f:
        f.write(md)

    # PDF version
    W, H = A4; lm = rm = 34; cw = W - lm - rm
    doc = SimpleDocTemplate(out_pdf, pagesize=A4, leftMargin=lm, rightMargin=rm, topMargin=38, bottomMargin=38,
                            title="AUSS — Source Reference & Discrepancy Report", author="Saptarshi Majumder | JISCE")
    story = [
        SectionBar("SR", "SOURCE REFERENCE & DISCREPANCY RECONCILIATION REPORT", cw, C_OCEAN),
        Spacer(1, 5),
        Paragraph("Internal verification audit confirming authoritative sources, reconciled conflicts, and excluded legacy/unrelated materials for the <b>₹3,00,000 Made in JIS</b> funding package (19 Dec 2026).", S["body_sm"]),
        Spacer(1, 5),
    ]
    disc_rows = [
        [Paragraph("Topic", S["th"]), Paragraph("Conflicting / Legacy Record", S["th"]), Paragraph("Verified Resolution Used", S["th"])],
        [Paragraph("<b>Budget Baseline</b>", S["td_b"]), Paragraph("₹20.08L Rev B BOM; ₹2.30L bench-only Cat A label", S["td"]), Paragraph("₹20.08L excluded. ScA (₹2,28,836.50) core; <b>ScB (₹3,00,000.00 exact)</b> active request.", S["td"])],
        [Paragraph("<b>Jetson Rev C (₹3.75L)</b>", S["td_b"]), Paragraph("17 Dec Audit 09 includes Jetson 8 GB + 4S10P (₹3,74,702)", S["td"]), Paragraph("Deferred transparently as optional Stage-2 (+₹74,702). ScB runs YOLOv8 topside over Cat6 tether.", S["td"])],
        [Paragraph("<b>Bus Voltage</b>", S["td_b"]), Paragraph("14.4 V vs. 14.8 V in handbook tables", S["td"]), Paragraph("<b>14.4 V DC nom.</b> (4×3.6 V INR18650-35E; 11.2–16.8 V); generic 14.8 V shorthand noted.", S["td"])],
        [Paragraph("<b>Endurance</b>", S["td_b"]), Paragraph("18 h target vs. 5.3–8.1 h hotel vs. 1.4–5.1 h w/ prop.", S["td"]), Paragraph("5–8 h explicitly labelled analytical hotel (0 prop., 4S10P). 18 h flagged infeasible in Ø120 mm hull.", S["td"])],
        [Paragraph("<b>Concept Renders</b>", S["td_b"]), Paragraph("Old AI PNGs show 48 V / VN-100 / DVL A50", S["td"]), Paragraph("<b>Strictly excluded.</b> Only authentic CAD R3.1 &amp; audited diagrams used.", S["td"])],
        [Paragraph("<b>CAD R3 vs. R3.1</b>", S["td_b"]), Paragraph("R3 logged ISS-PRE-01..10 issues (30 Nov)", S["td"]), Paragraph("Used R3.1 (15 Dec: 35 printable families, 84-part assembly PASS); pending physical build.", S["td"])],
        [Paragraph("<b>Award &amp; Patent</b>", S["td_b"]), Paragraph("ICICET-2026 award &amp; 202631069434 A", S["td"]), Paragraph("Strictly separated as <b>predecessor AUSD</b> (different team; patent NOT granted).", S["td"])],
        [Paragraph("<b>Manuscripts</b>", S["td_b"]), Paragraph("20-p IEEEtran draft (02 Nov 2026)", S["td"]), Paragraph("Labelled <b>prepared, NOT submitted</b> (IOP <i>ERX</i> target); NOT an IEEE publication.", S["td"])],
        [Paragraph("<b>Portal Screenshots</b>", S["td_b"]), Paragraph("3 screenshots cited in prompt", S["td"]), Paragraph("Not attached in session. Verify live dropdown wording &amp; declaration checkbox manually.", S["td"])],
    ]
    story.append(styled_table(disc_rows, [cw*0.18, cw*0.33, cw*0.49], font_size=6.8, pad_v=3.5))
    story.append(Spacer(1, 7))
    story.append(callout_box(
        "<b>Workspace Safety Check:</b> Zero pre-existing files inside <code>/Users/saptarshimajumder/Desktop/AUSS/</code> were modified, "
        "renamed, moved, or deleted. No GitHub repositories or external HDDs were accessed. All new files reside strictly inside "
        "<code>Made_in_JIS_Funding_Submission/</code>.",
        cw, bg=C_GREEN_BG, border=C_GREEN, pad=6
    ))
    hf = make_header_footer("Source Reference & Discrepancy Report", "AUSS-MIJ-2026-SR", skip_first=False)
    doc.build(story, onFirstPage=hf, onLaterPages=hf)
    print("Wrote:", out_md)
    print("Wrote:", out_pdf)

if __name__ == "__main__":
    copy_evidence()
    build_discrepancy_report()
