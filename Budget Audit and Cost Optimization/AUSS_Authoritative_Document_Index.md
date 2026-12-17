# AUSS — Authoritative Document Index & Source-of-Truth Hierarchy

**Project:** AUSS — Autonomous Underwater Surveillance Submarine (B.Tech Final-Year Project, JIS College of Engineering, Dept. of ECE)  
**Revision Date:** 17 December 2026 (Post-Cleanup & Budget Re-Audit)  
**Purpose:** Definitive list of verified **GREEN** documents to use for all future engineering, procurement, CAD, PCB, and AI-assisted circuit development—alongside **YELLOW** manual-review documents and a summary of archived **RED** exclusions.

---

## 1. Source-of-Truth Priority Hierarchy (GREEN — Authoritative Active Documents)

Where documents conflict, resolve strictly in this order (`1` = highest authority):

| Rank | Category | Authoritative Local Path (`~/Desktop/AUSS/`) | GitHub Repository Path | Governing Scope |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Phase II Official Submission (17 Dec 2026)** | `Progress Reports/Phase II - Official Project Progress Report - 17 Dec 2026/AUSS_Official_Project_Progress_Report_Phase_II_17_Dec_2026.pdf` (`.docx`, `AUSS_Phase_II_Executive_Progress_Summary.pdf`, `AUSS_Progress_Report_Source_Verification.xlsx`) | `Documentation/Progress_Reports/Phase II - Official Project Progress Report - 17 Dec 2026/` | Official academic status, INR 0 hardware spend baseline, verification matrix |
| **2** | **Final Verified Procurement & Budget** | `Budget Audit and Cost Optimization/AUSS_Final_Verified_Procurement_BOM.xlsx` & `AUSS_Final_Budget_and_Engineering_Verdict.pdf` | `Budget Audit and Cost Optimization/` | Authoritative Scenario A (₹2.29L) & Scenario B (₹3.00L) BOM, G/Y/R priorities, staged waves |
| **3** | **Thesis & Phase I/II Reports** | `Thesis and Dissertation/AUSS_Final_Phase_II_Progress_Report.pdf`, `01_AUSS_Official_Project_Progress_Report (1).pdf`, `02_AUSS_Preliminary_Thesis (2).pdf`; `Progress Reports/AUSS_Phase1_Progress_Report_Final.pdf` | `Documentation/Thesis_and_Dissertation/` & `Documentation/Progress_Reports/` | Official academic chapters, methodology, analytical results |
| **4** | **Official College & Action Plan** | `Official Documents for College/HOD_Application_AUSS.docx`, `AUSS Project Action Plan - 18 Nov 2026.pdf` (`.docx`) | `Documentation/Official_College_Documents/` | Departmental approval, team roster, institutional action plan |
| **5** | **Approved Presentations (17 Dec 2026)** | `PPTs/AUSS_Final_Preliminary_Project_Presentation_17_Dec_2026.pptx`, `AUSS_Phase_II_Technical_Review_Final.pptx`, `AUSS_Phase_II_Technical_Review_Visual_Interactive_Final.pptx` | `Documentation/Presentations/` | Current Phase II review slides |
| **6** | **Autopilot & Core Engineering Guide** | `Handbooks/Complete_ArduSub_Installation_Guide.pdf` (`AUSS-HB-001 Rev 1.0`) | `System_Architecture/Integration_Documentation/Complete_ArduSub_Installation_Guide.pdf` | Pixhawk 6C/ArduSub, Bar30 integration |
| **7** | **CAD & 3D Printing (Rev R32 / R31)** | `3D Models/Modular Part-by-Part 3D Models/` (`AUSS_Modular_3D_Printing_Master_BOM.xlsx`, `AUSS_Step_by_Step_Mechanical_Assembly_Handbook.pdf`, folder `11` STLs) + `3D Models/16 - Design Verification/AUSS_Design_Assumptions_and_Issues_Register.xlsx` + `CAD Design/Mechanical_Design_References/What_is_a_Face_Seal.docx` | `Hardware/3D_Models/` & `Hardware/Mechanical_Design/` | Mechanical hull, modular 3DP parts, CNC end-caps, O-ring seal specs |
| **8** | **PCB & Electrical Package (`Rev A`)** | `PCB Design/AUSS_PCB_Development/` (`Board_01_EPDB`, `Board_02_CIB`, `Design_Inputs/`, `Bring_Up/`) | `Hardware/PCB_Design/AUSS_PCB_Development/` | KiCad 7 layouts, pinouts, harnesses (for Scenario B after `D-01..D-20` & GNIT review; `Board_03_VBED` deferred) |
| **9** | **Gemini Circuit Reference Package** | `Gemini Circuit Diagram Reference/` (`README.md`, `01`–`05`) | `Gemini Circuit Diagram Reference/` | Curated circuit-diagram reference for Google Gemini |
| **10** | **Mission Control Dashboard** | `Mission Control Website/AUSS_Mission_Control_Center_Dashboard/` | `Software/Mission_Control_Dashboard/` | React/Vite/Express/PHP/SQLite C2 app (cleaned of AUSD/company `reference_docs`) |
| **11** | **Research Manuscript & Publication** | `Paper/AUSS_LaTeX_Source_Project/` & `Publication Strategy/` | `Documentation/Research_Papers/LaTeX_Manuscript_Source/` & `Documentation/Publication_Strategy/` | IEEEtran analytical manuscript & journal target audit |

---

## 2. YELLOW — Manual Review Register (Retained Locally, Excluded from Scenario A/B Sizing)

These files remain in the workspace for traceability or pending administrative review, and **must NOT override** the GREEN sources above:

| Path (`~/Desktop/AUSS/`) | Reason Classified YELLOW | Required Resolution |
| :--- | :--- | :--- |
| `BOM/GitHub_BOM_and_Procurement/AUSS_Official_Procurement_BOM.pdf` *(and GitHub `AUSS_Final_Master_BOM.xlsx`)* | Superseded ₹20.08L Rev B BOM; contains defense R&D sonars/VBE/SATCOM and misclassified Cat A `Q` lines | Retained as historical escalation reference ONLY; use `AUSS_Final_Verified_Procurement_BOM.xlsx` |
| `Handbooks/AUSS_Final_Master_Engineering_Handbook.pdf` (`AUSS-MERH-001 Rev 8.0`) | Core hull/sealing/propulsion physics valid, but bundles defense-grade R&D subsystems (VBE, SATCOM, Sonar, Jetson) | Use Ch. 2–5 & 15 safety/hull equations; ignore deferred Scenario C subsystems |
| `Handbooks/AUSS_SATCOM_Integration_Handbook.pdf`, `AUSS_BNO085_ROS2_Integration_Handbook.pdf`, `Addendum_Dual_Modal_Threat_Classification.docx` | Scenario C / ROS 2 Jetson / DoT-gated SATCOM guides | Valid for future Scenario C only |
| `Official Documents for College/AUSS_Official_MoM_16_Nov_2026_Revised.pdf`, `Proposed_Corrections_v3.2/*`, `AUSS_Application.docx`, `AUSS_Meeting_Preparation.docx` | Draft MoM v3.1/v3.2 pending participant confirmation; blank HOD signature; ₹2.50L JIS note based on old Cat A | Obtain signatures / update ₹2.50L note to Scenario A (₹2.29L) before circulation |
| `PPTs/AUSS_Institutional_Proposal_Leadership.pptx` & `DPR and Funding/AUSS_Pitch_Script.docx` | Internal JIS leadership pitch citing old ₹2.35L–₹2.50L Cat A / 8-subsystem vision | Update budget slide to Scenario A (₹2.29L) / Scenario B (₹3.00L) before reuse |
| `CAD Design/Blender_Concept_Source/Untitled.blend` & `Photos and Visuals/Concept_Renders/*` | Early artistic concept renders (superseded geometry) | Visual concept reference ONLY — never use for CNC/3DP |
| `Thesis and Dissertation/02_AUSS_Preliminary_Thesis.pdf` | Earlier preliminary draft superseded by `(2)` | Keep for archive diff or delete duplicate after thesis submission |

---

## 3. Summary of Archived RED Exclusions

All **169 RED files** were verified by file size and SHA-256 checksum, archived cleanly to `/Users/saptarshimajumder/Projects/AUSS_Protected_Archive_2026-12-17/`, and removed from both active `~/Desktop/AUSS/` and active GitHub `main`:
- **91 AUSD / Legacy Files:** `(AUSD)- Project Brief`, `Project Proposal.docx` (NEPTUNE-AI), `Earlier_Proposals_2026_03/*`, `FOSET_16th_Academic_Meet_2026/*`, `AUSD_ICICET_2026/*`, `AUSD_Patent*`, `meaga_code_for_AUSD.ino`, `ckt_diagram_AUSD_pinout_matrix.xlsx`, `ref1..3` 24V/48V schematics, `3D Printing/*` (March 2026 RPi5/PLA prints), and mixed AUSD preview drafts.
- **29 Company-Specific DPR / Corporate CSR Docs:** `AUSS_Detailed_Project_Report.docx` (`Rev 2.0`), `AUSS_Executive_Summary.pdf`, `AUSS_Internal_Review_Notes.docx`, `Earlier_Revision_v1_0_849725/AUSS_Detailed_Project_Report.pdf`, `Corporate_CSR_ProjectOverview.docx`, `Annexure2/3`, `Proposed_Solution*`, `Challenge_Templates/*`, `mail body .docx`, `AUSS_Budget_BOM.docx` (IT-company ₹21.18L), `AUSS_Pro_Chancellor_Pitch.pptx`, and `reference_docs/Funds/*`.
- **49 Superseded / Duplicate / Invoice Files:** `Invoice-P1MN3DUS-0001.pdf` (personal Claude Pro receipt), `AUSS_Hardware_Component_List.xlsx` (Rev A BOM w/ VN-100/DVL), `VN-100 Purchasing Guide_R7.pdf`, `Doppler_Velocity_Log_DVL_Technical_Guide.docx`, `Handbooks/Alternate_Revisions/*`, `UPDATED_MASTER_ENGINEERING_REFERENCE_HANDBOOK.docx`, `AUSS_Master_Engineering_Handbook_Illustrated.docx`, `Hardware Procurement Planning/` (Rev 2), `Previous Revisions/GitHub_Commit_dc63477_Initial/*`, redundant backup `.zip` files, and the 7 earlier unconsolidated reports.

*(Full file-by-file paths, sizes, SHA-256 checksums, and GitHub sync statuses are logged in [`AUSS_Cleanup_and_GitHub_Synchronization_Log.csv`](AUSS_Cleanup_and_GitHub_Synchronization_Log.csv).)*
