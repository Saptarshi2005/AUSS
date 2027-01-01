# -*- coding: utf-8 -*-
"""Generates final Submission Checklist (PDF + MD) in 05_Verification_and_Submission_Checklist."""
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    DIR_CHECKLIST, PROJECT, register_fonts, build_styles,
    C_NAVY, C_OCEAN, C_GREEN, C_GREEN_BG, C_SKY, C_GOLD, C_GOLD_BG, C_YELLOW_BG,
    SectionBar, callout_box, styled_table, make_header_footer
)

def build_checklist():
    register_fonts()
    S = build_styles()
    out_md = os.path.join(DIR_CHECKLIST, "AUSS_Made_in_JIS_Submission_Checklist.md")
    out_pdf = os.path.join(DIR_CHECKLIST, "AUSS_Made_in_JIS_Submission_Checklist.pdf")

    md = """# AUSS — Made in JIS Final Submission Checklist

**Output Folder:** `/Users/saptarshimajumder/Desktop/AUSS/Made_in_JIS_Funding_Submission`
**Prepared:** 19 December 2026 | **Funding Request:** `300000` (₹3,00,000 — Three Lakh Rupees)

## 1. Portal Entry Values
- **Idea Category:** Robotics & Automation / Autonomous Systems *(verify exact portal dropdown label)*
- **Idea Title:** `AUSS: Modular Autonomous Underwater Surveillance Submarine for Smart Inspection & Environmental Monitoring`
- **Describe Your Idea:** Copy from `01_Online_Application/01_AUSS_Made_in_JIS_Application_Content.txt` (557 words; short 177-word version also included)
- **Team Size:** `5` *(B.Tech ECE student team; excludes Faculty Supervisor Dr. Moumita Pal)*
- **Funds Needed (₹):** `300000`
- **Campaigner's Declaration & Terms:** Review & accept **personally** in the live portal (NOT pre-accepted by any tool)

## 2. File Upload vs. Internal Reference Matrix

| File Name | Location | Size | Pages/Sheets | Action |
| :--- | :--- | :---: | :---: | :--- |
| `02_AUSS_Executive_Summary.pdf` | `02_Final_Upload_Ready_Documents/` | 1.12 MB | 2 pp | **UPLOAD — Essential** |
| `03_AUSS_Detailed_Funding_Proposal.pdf` | `02_Final_Upload_Ready_Documents/` | 5.21 MB | 14 pp | **UPLOAD — Essential** |
| `04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pdf` | `02_Final_Upload_Ready_Documents/` | 5.38 MB | 12 pp | **UPLOAD — Essential** |
| `05_AUSS_Budget_and_Fund_Utilisation.pdf` | `02_Final_Upload_Ready_Documents/` | 0.64 MB | 6 pp | **UPLOAD — Essential** |
| `05_AUSS_Budget_and_Fund_Utilisation.xlsx` | `02_Final_Upload_Ready_Documents/` | 0.04 MB | 8 sheets | **UPLOAD — Essential** |
| `06_AUSS_Technical_Overview.pdf` | `02_Final_Upload_Ready_Documents/` | 6.26 MB | 6 pp | **UPLOAD — Recommended** |
| `07_AUSS_Development_Progress_and_Achievements.pdf` | `02_Final_Upload_Ready_Documents/` | 3.79 MB | 3 pp | **UPLOAD — Recommended** |
| `08_AUSS_Project_Concept_Poster.pdf` | `02_Final_Upload_Ready_Documents/` | 1.67 MB | 1 pp (A3) | **UPLOAD — Recommended** |
| `09_AUSS_Implementation_and_Milestone_Roadmap.pdf` | `02_Final_Upload_Ready_Documents/` | 0.34 MB | 2 pp | **UPLOAD — Recommended** |
| `04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pptx` | `02_Final_Upload_Ready_Documents/` | 4.42 MB | 12 slides | Optional (PPTX backup) |
| `08_AUSS_Project_Concept_Poster.png` | `02_Final_Upload_Ready_Documents/` | 1.09 MB | A3 PNG | Optional (Image preview) |
| `01_AUSS_Made_in_JIS_Application_Content.docx/.txt` | `01_Online_Application/` | 0.04/0.01 MB | — | Internal Copy-Paste Kit |
| `03_AUSS_Detailed_Funding_Proposal.docx` | `03_Editable_Source_Files/` | 0.04 MB | — | Internal Editable Source |
| `EV01..EV12` + `SUPPORTING_EVIDENCE_INDEX.md` | `04_Supporting_Evidence/` | ~5.0 MB | — | Internal / On-Demand Proof |
| `AUSS_Source_Reference_and_Discrepancy_Report.pdf/.md` | `05_Verification_and_Submission_Checklist/` | 0.07 MB | 1 pp | Internal Audit Only |

## 3. Pre-Submission Confirmation Checklist (For Saptarshi Majumder)
- [ ] Visually inspect the live Made in JIS portal dropdown options and confirm the closest category label.
- [ ] Paste Title, Description (557 words), Team Size (`5`), and Funds Needed (`300000`).
- [ ] Confirm Dr. Moumita Pal's awareness/endorsement before final submission.
- [ ] Confirm contact email/phone fields on your Made in JIS account profile.
- [ ] Upload Essential (5) + Recommended (4) files — every single file is well under the 30 MB limit.
- [ ] Verify whether portal limits total number of attachments (if capped at 5, upload the 5 Essential files first).
- [ ] Read and personally tick the **Campaigner's Declaration & Terms** checkbox before clicking Submit.
- [ ] Save a screenshot / confirmation receipt PDF of the submitted application inside `05_Verification_and_Submission_Checklist/`.
"""
    with open(out_md, "w", encoding="utf-8") as f:
        f.write(md)

    W, H = A4; lm = rm = 34; cw = W - lm - rm
    doc = SimpleDocTemplate(out_pdf, pagesize=A4, leftMargin=lm, rightMargin=rm, topMargin=38, bottomMargin=38,
                            title="AUSS — Made in JIS Submission Checklist", author="Saptarshi Majumder | JISCE")
    story = [
        SectionBar("SC", "MADE IN JIS FINAL SUBMISSION CHECKLIST", cw, C_GREEN),
        Spacer(1, 5),
        callout_box(
            "<b>Portal Quick Entries:</b> Title: <i>AUSS: Modular Autonomous Underwater Surveillance Submarine for Smart Inspection &amp; Environmental Monitoring</i> &nbsp;|&nbsp; "
            "Category: <b>Robotics &amp; Automation / Autonomous Systems</b> &nbsp;|&nbsp; Team Size: <b>5</b> &nbsp;|&nbsp; Funds Needed: <b>300000</b> (₹3,00,000).",
            cw, bg=C_SKY, border=C_OCEAN, pad=6
        ),
        Spacer(1, 5),
    ]
    rows = [
        [Paragraph("File", S["th"]), Paragraph("Size", S["th_c"]), Paragraph("Pages/Type", S["th_c"]), Paragraph("Disposition", S["th_c"])],
        [Paragraph("02_AUSS_Executive_Summary.pdf", S["td_b"]), Paragraph("1.12 MB", S["td_c"]), Paragraph("2 pp PDF", S["td_c"]), Paragraph("<b>UPLOAD — Essential</b>", S["td_c"])],
        [Paragraph("03_AUSS_Detailed_Funding_Proposal.pdf", S["td_b"]), Paragraph("5.21 MB", S["td_c"]), Paragraph("14 pp PDF", S["td_c"]), Paragraph("<b>UPLOAD — Essential</b>", S["td_c"])],
        [Paragraph("04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pdf", S["td_b"]), Paragraph("5.38 MB", S["td_c"]), Paragraph("12 pp PDF", S["td_c"]), Paragraph("<b>UPLOAD — Essential</b>", S["td_c"])],
        [Paragraph("05_AUSS_Budget_and_Fund_Utilisation.pdf", S["td_b"]), Paragraph("0.64 MB", S["td_c"]), Paragraph("6 pp PDF", S["td_c"]), Paragraph("<b>UPLOAD — Essential</b>", S["td_c"])],
        [Paragraph("05_AUSS_Budget_and_Fund_Utilisation.xlsx", S["td_b"]), Paragraph("0.04 MB", S["td_c"]), Paragraph("8-sheet XLSX", S["td_c"]), Paragraph("<b>UPLOAD — Essential</b>", S["td_c"])],
        [Paragraph("06_AUSS_Technical_Overview.pdf", S["td"]), Paragraph("6.26 MB", S["td_c"]), Paragraph("6 pp PDF", S["td_c"]), Paragraph("UPLOAD — Recommended", S["td_c"])],
        [Paragraph("07_AUSS_Development_Progress_and_Achievements.pdf", S["td"]), Paragraph("3.79 MB", S["td_c"]), Paragraph("3 pp PDF", S["td_c"]), Paragraph("UPLOAD — Recommended", S["td_c"])],
        [Paragraph("08_AUSS_Project_Concept_Poster.pdf", S["td"]), Paragraph("1.67 MB", S["td_c"]), Paragraph("1 p A3 PDF", S["td_c"]), Paragraph("UPLOAD — Recommended", S["td_c"])],
        [Paragraph("09_AUSS_Implementation_and_Milestone_Roadmap.pdf", S["td"]), Paragraph("0.34 MB", S["td_c"]), Paragraph("2 pp PDF", S["td_c"]), Paragraph("UPLOAD — Recommended", S["td_c"])],
        [Paragraph("04_...Pitch_Deck.pptx / 08_...Poster.png", S["td"]), Paragraph("4.42 / 1.09 MB", S["td_c"]), Paragraph("PPTX / PNG", S["td_c"]), Paragraph("Optional Backup", S["td_c"])],
        [Paragraph("01_...Application_Content.docx/.txt", S["td"]), Paragraph("0.04 / 0.01 MB", S["td_c"]), Paragraph("DOCX / TXT", S["td_c"]), Paragraph("Internal Copy-Paste", S["td_c"])],
        [Paragraph("03_...Proposal.docx &amp; EV01..EV12", S["td"]), Paragraph("Editable / Ref", S["td_c"]), Paragraph("DOCX / PNG", S["td_c"]), Paragraph("Internal Reference", S["td_c"])],
        [Paragraph("Source_Reference_and_Discrepancy_Report.pdf", S["td"]), Paragraph("0.07 MB", S["td_c"]), Paragraph("1 p PDF", S["td_c"]), Paragraph("Internal Audit Only", S["td_c"])],
    ]
    story.append(styled_table(rows, [cw*0.46, cw*0.14, cw*0.15, cw*0.25], font_size=6.8, pad_v=3.0,
                              extra_styles=[("BACKGROUND", (3, 1), (3, 5), C_GREEN_BG),
                                            ("BACKGROUND", (3, 6), (3, 9), C_SKY),
                                            ("BACKGROUND", (3, 10), (3, 10), C_YELLOW_BG)]))
    story.append(Spacer(1, 8))
    story.append(SectionBar("✓", "FINAL PRE-SUBMISSION ACTIONS FOR TEAM LEAD", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    actions = [
        "☐  Verify exact Idea Category dropdown wording on the live Made in JIS portal (3 screenshots were not attached in chat).",
        "☐  Copy-paste Title, Detailed Description (557 words), Team Size (<b>5</b>), and Funds Needed (<b>300000</b>).",
        "☐  Confirm supervisor (<b>Dr. Moumita Pal</b>) awareness/endorsement &amp; contact details.",
        "☐  Upload the 5 Essential + 4 Recommended files (all verified &lt; 6.3 MB, well below the 30 MB per-file cap).",
        "☐  Personally review and accept the <b>Campaigner's Declaration &amp; Terms</b> — never delegated to automation.",
        "☐  Archive portal submission receipt screenshot inside <code>05_Verification_and_Submission_Checklist/</code>.",
    ]
    for a in actions:
        story.append(Paragraph(a, S["bullet"]))
    story.append(Spacer(1, 6))
    story.append(callout_box(
        "<b>Final QA Summary:</b> All 9 deliverables generated &amp; verified · ₹3,00,000 exact consistency across every file · "
        "Historical ~₹2,30,000 baseline (ScA ₹2,28,836.50) documented · Superseded ₹20.08L defense-sonar BOM excluded · "
        "Excel formulas verified · Zero existing workspace files altered · Not submitted online on user's behalf.",
        cw, bg=C_GOLD_BG, border=C_GOLD, pad=6
    ))
    hf = make_header_footer("Submission Checklist", "AUSS-MIJ-2026-SC", skip_first=False)
    doc.build(story, onFirstPage=hf, onLaterPages=hf)
    print("Wrote:", out_md)
    print("Wrote:", out_pdf)

if __name__ == "__main__":
    build_checklist()
