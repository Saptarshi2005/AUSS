# AUSS — Source Reference & Discrepancy Reconciliation Report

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
