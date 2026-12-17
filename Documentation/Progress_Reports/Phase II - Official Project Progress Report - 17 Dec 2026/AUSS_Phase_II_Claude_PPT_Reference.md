# AUSS Phase II — Claude Official 23-Slide PPT Reference Brief

**Purpose:** Authoritative, verified reference brief for generating the **23-slide JIS College of Engineering official format PowerPoint presentation** for the Phase II Submission and Technical Review Round on **17 December 2026**.  
**Primary Consolidation Source:** `AUSS_Official_Project_Progress_Report_Phase_II_17_Dec_2026.pdf` (44 pages) and `AUSS_Progress_Report_Source_Verification.xlsx` (8 worksheets).  
**Prepared Date:** 14 December 2026 (strictly read-only verified against `~/Desktop/AUSS/`).

---

## 1. Mandatory Project & Institutional Metadata

| Field | Verified Value | Controlling Source |
|---|---|---|
| **Official Project Title** | AUSS: Development and Evaluation of an Autonomous Underwater Surveillance Submarine | HOD Application (20 Jul 2026); 17 Dec PPT S1 |
| **Short Name** | AUSS (Autonomous Underwater Surveillance Submarine) | Master Handbook Rev 8.0 |
| **Institution** | JIS College of Engineering, Kalyani (Autonomous · Affiliated to MAKAUT) | Official College Records |
| **Department** | Department of Electronics & Communication Engineering (ECE) | HOD Application |
| **Programme & Batch** | B.Tech in ECE (2023–2027) · Academic Session 2026–2027 | 17 Dec PPT S1 |
| **Assessment & Date** | Phase II Submission and Technical Review Round — **17 December 2026** | Official Schedule |
| **Internal Project Guide** | **Dr. Moumita Pal**, Associate Professor & Head of the Department, ECE, JISCE | HOD Application; 17 Dec PPT S1 |
| **External Project Guide** | **None formally appointed.** *(Do NOT list Prof. Barnali Kundu or Dr. Neeraj Saxena as project guides.)* | MoM Draft v3.1/v3.2; PCB Pkg Rev A |
| **External Technical Reviewer** | Prof. Barnali Kundu (GNIT — IDEA Lab Coordinator; external PCB reviewer, feedback pending) | MoM v3.1/v3.2; Action Plan |
| **Institutional Advisory** | Dr. Neeraj Saxena (Pro-Chancellor, JIS Group — advised on funding/lab pathways 16 Nov 2026) | MoM v3.1/v3.2 |

### Verified Student Roster (Preserve Exact Order & Roll Numbers)
1. **Saptarshi Majumder** — University Roll No. `123231202072` — **Team Lead** (Student Ambassador, AICTE IDEA Lab JISCE)
2. **Sneha Kumari Shaw** — University Roll No. `123231202080`
3. **Samridhya Das** — University Roll No. `123231202069`
4. **Debanjan Biswas** — University Roll No. `123231202019`
5. **Ayantika Biswas** — University Roll No. `123241202204`

---

## 2. Critical Accuracy Rules & Discrepancy Warnings (MUST READ BEFORE BUILDING SLIDES)

1. **Current Project Stage (NEVER Overclaim):**
   - AUSS is strictly at the **preliminary design, analytical assessment, CAD, and PC-software verification stage**.
   - **ZERO** hardware has been procured, machined, 3D-printed for AUSS, assembled, or wet-tested.
   - Do **NOT** claim hardware is built, tested, waterproofed, or deployed; do **NOT** claim operational targets (e.g., 18 h endurance, >95% sonar AI accuracy) have been achieved.
2. **Endurance Figures (Strict Qualification Required):**
   - **5.31–8.12 hours** (`≈ 5–8 h`): Analytical **electronics-only** estimate with **ZERO propulsion** (49.64 W core = 8.12 h; 75.89 W full payload = 5.31 h, on 403.2 Wh usable / 504 Wh nominal 4S10P pack).
   - **1.36–5.07 hours** (`3.08 h` reference at 0.5 m/s, $C_d A = 0.04\text{ m}^2$): Analytical mission estimate **including propulsion**.
   - **18 hours**: A **design requirement**, NOT an achieved result. Achieving 18 h with full payload requires **~1,708 Wh** nominal (2,158 Wh with 20 W propulsion), which is **physically infeasible** inside the 120 mm × 400 mm pressure hull (`MH-EVR-34` open).
3. **Budget & Funding Figures (Do NOT Conflate Scopes):**
   - **₹2.30 lakh** (cited on Slide 14 of `AUSS_Final_Preliminary_Project_Presentation_17_Dec_2026.pptx`): Rounded shorthand for **BOM Rev B Category A Core Build** (exact: **₹1,99,042** ex-import / **₹2,34,860.22** incl. estimated import; 54 Ready-to-Purchase lines). **NOT** the full-vehicle R&D total.
   - **₹20,08,295.48** (`₹23,09,539.81` incl. 15% contingency): Full Master BOM Rev B procurement total (`A+B+C+G`, 133 lines, incl. imported sonar payloads).
   - **₹2.50 lakh** (`₹2.00–2.50 lakh`): Institutional grant request to JIS Group leadership (`AUSS_Institutional_Proposal_Leadership.pptx`).
   - **₹2,96,873**: Corporate non-equity Phase-1 DPR ask (`AUSS_Detailed_Project_Report.docx`, Rev 2.0, 22 Nov 2026; Pkg 1 + 1×T200 test unit + 5% contingency).
   - **₹8,49,725**: Superseded DPR v1.0 PDF ask (retained only for traceability; appears in older 18-slide ZIP deck).
   - **Sanctioned / Received / Spent:** **₹0** as of 14 Dec 2026.
4. **CAD Revision R3 Status Warning:**
   - Do **NOT** claim CAD R3 is ready for machining. The 30 Nov 2026 pre-fabrication audit and 17 Dec PPT Slide 8 document **10 critical/major issues (`ISS-PRE-01` to `ISS-PRE-10`)**: tie-rod PCD `131 mm` collides with `130 mm` tube (needs `140 mm`), end-cap flange `136 mm` too small (needs `150 mm`), T200 standoff `R=125 mm` collides with `160 mm` fairing (needs `R=145 mm`), **`-2.84 kgf` net negative buoyancy deficit** (`16.05 kg` dry vs `13.21 kgf` internal displacement), and 6 internal STLs are 12-triangle placeholders. All pressure parts remain **ON HOLD**.
   - Note: Native R3 CAD files (`CAD Diagram/`) live on the user's external HDD (inaccessible in this session); only `Photos and Visuals/Concept_Renders/` (conceptual Blender renders) and handbook vector cross-sections exist locally. Always label concept renders as **"Digital Concept Render — Not Built Hardware."**
5. **PCB Status Warning:**
   - 3 four-layer KiCad 7.0.11 boards (`PCB-01 EPDB` 95×110 mm, `PCB-02 CIB` 95×110 mm, `PCB-03 VBED` 60×80 mm) passed **ERC, DRC, schematic–layout parity, and Gerber inspection (0 errors)**.
   - However, they are **NOT fabricated**, `Bench_Test_Record.csv` is **100% NOT TESTED**, **13 design inputs are blocked**, and Prof. Barnali Kundu's GNIT external review is pending.
6. **Mission Control Dashboard Warning:**
   - Every screenshot MUST carry the prominent banner: **`SIMULATED DATA — NO PHYSICAL VEHICLE CONNECTED`**.
   - Disclose that while the React TSX source has **36 modules** across 6 groups (earlier HTML / 17 Dec PPT states **34 modules**), the demo/simulation datasets still contain outdated Rev 7 strings (**23 `VN-100` hits** and **71 `DVL` hits**, e.g. `AUSS-SIM-002` *"DVL Bottom Lock"*), both superseded in Rev 8.0 (`BNO085` + experimental `PMW3901` + `Ping2`).
7. **Publications, Award & Patent Warning:**
   - **AUSS Journal Manuscript** (`auss_manuscript.pdf`, 20 pp., IEEEtran): **Prepared, NOT submitted.** Do NOT call it an IEEE publication. Recommended target: *Engineering Research Express* (IOP, 79/100, ₹0 route).
   - **AUSS Conference Manuscript**: **Under revision, NOT submitted.**
   - **ICICET-2026 Presentation & Best Student Project Award** (Aug 2026) and **Indian Patent Application 202631069434 A** (published 19 Jun 2026, **not granted**): Both belong to the **predecessor AUSD concept** (different student co-authors), NOT AUSS experimental results or peer-reviewed AUSS publications.
8. **Slide Count Warning:**
   - `AUSS_Final_Preliminary_Project_Presentation_17_Dec_2026.pptx` only had **19 slides**. The official college format requires **23 slides** in the exact order below.

---

## 3. Slide-by-Slide Reference Material (All 23 Official College Slides)

### Slide 1: End semester Assessment – Final Year Project
- **Report Ref:** Cover Page & Submission Summary (`pp. 1–2`)
- **Slide Content:** Institution (`JIS College of Engineering, Kalyani`), Department (`Department of Electronics & Communication Engineering`), Assessment (`Phase II Submission and Technical Review Round — 17 December 2026`), B.Tech Batch (`2023–2027`), Project Title (`AUSS: Development and Evaluation of an Autonomous Underwater Surveillance Submarine`), Stage Banner (`Design, Analytical, CAD & PC-Software Stage — No Physical Hardware Procured, Fabricated, or Tested`).
- **Visuals:** College color logo (`logo_color.png` from `AUSS_Project_Submission_17_December_2026.zip`), optional `AUSS_3D_Underwater_Concept_Render.png` (captioned *Concept Render*).

### Slide 2: Project Identification
- **Report Ref:** Chapter 1 (`pp. 9–10`, Table 1.1)
- **Key Facts:** Compact COTS-based hovering underwater vehicle: `120 mm` bore × `5 mm` wall × `400 mm` internal length 6061-T6 Al pressure hull inside `900 × 160 mm` flooded fairing; `6 × T200` ArduSub vectored thrusters; `4` processors (`Pixhawk 6C`, `Raspberry Pi 4`, `Jetson Orin Nano 8 GB`, `Teensy 4.1`); `100 m` conditional design depth (`150 m` proof); Master Handbook `AUSS-MERH-001 Rev 8.0 (01 Nov 2026)`.

### Slide 3: Student Details
- **Report Ref:** Cover Page (`p. 1`), Chapter 1 (`p. 9`, Table 1.2)
- **Exact Table:**
  1. Saptarshi Majumder — `123231202072` (Team Lead; Systems, CAD, PCB, Documentation; AICTE IDEA Lab Student Ambassador)
  2. Sneha Kumari Shaw — `123231202080` (Embedded Systems, Sensor Integration)
  3. Samridhya Das — `123231202069` (Mission Control Software, Navigation)
  4. Debanjan Biswas — `123231202019` (Power Electronics, BOM & Testing Plan)
  5. Ayantika Biswas — `123241202204` (Comms, Acoustic/AI Survey, Documentation)

### Slide 4: Guide Details
- **Report Ref:** Cover Page (`p. 1`), Prelim (`p. 2`), Chapter 1 (`p. 9`, Table 1.2)
- **Verified Details:**
  - **Internal Project Guide:** **Dr. Moumita Pal**, Associate Professor & Head of the Department, ECE, JIS College of Engineering, Kalyani.
  - **External Guide:** None formally appointed.
  - **Advisory / Technical Review Note (Clarify Roles):** Dr. Neeraj Saxena (Pro-Chancellor, JIS Group — institutional advisory); Prof. Barnali Kundu (GNIT — external PCB technical reviewer, not a project guide).

### Slide 5: Problem Statement
- **Report Ref:** Chapter 2 (`pp. 11–12`), Chapter 10 (`p. 28`)
- **Key Points & Verified Numbers:**
  1. **RF Opacity:** Seawater attenuation at 1.621 GHz is **534.7–864.4 dB/m** ($\sigma = 3–5\text{ S/m}$; 100 dB skin depth **14.2 cm**) → no GPS or Wi-Fi underwater.
  2. **Hydrostatic Pressure:** **~100.4 mbar/m** (**1.005 MPa** at 100 m, **1.508 MPa** at 150 m proof) → thin yield-only shells fail by elastic buckling at 2–12 m.
  3. **Acoustic & Optical Limits:** Acoustic links **100–500 bit/s**; turbid water limits optical cameras to metres; hovering propulsion fights compact battery capacity.
  4. **Motivation:** Affordable, open-component platform for supervised inspection of jetty piles, intakes, and piers without diver risk or crore-rupee ROVs.
- **Visual:** `Diagram/Block_Diagrams/AUSS_Engineering_Diagrams_Source/ch02/Fig_2-4_rf_attenuation_seawater.png` or `Paper/.../figures/graphs/g01_hull.png`.

### Slide 6: Objectives of the Project
- **Report Ref:** Chapter 2 (`p. 12`, Table 2.1)
- **4 Verified Objectives + Status:**
  1. **Architecture (Complete — Prelim Design):** Role-separated 4-processor vehicle with 3 failure domains so safety does not depend on Jetson.
  2. **Quantitative Analysis (Complete — Analytical/Comp.):** Analyse hull, propulsion, endurance, EKF drift, VBE, and SBD before purchasing hardware.
  3. **Electronics & Software (Designed — In Review):** Design 3 custom 4-layer PCBs, CAD R3, and Mission Control dashboard.
  4. **Prototype & Validation (Pending Funding):** Build tethered prototype, 150 m proof-test hull, and validate depth calibration/depth hold in tank.

### Slide 7: Survey of Existing Systems
- **Report Ref:** Chapter 3 (`pp. 12–13`, Table 3.1)
- **Comparison Matrix:** Girona 500 [4] & Sparus II [5] (hover AUVs, fixed trim, high cost) vs. BlueROV2 conversions [6], [7] (6-thruster vectored, tether/camera, rarely isolate companion-PC failure) vs. Gliders SLOCUM/Seaglider/Spray [8]–[10] (VBE + Iridium, cannot hover) vs. **AUSS (Design)** (6×T200 hover + hydraulic VBE + Iridium SBD mast + isolated Teensy 4.1 failsafe).

### Slide 8: Literature Review
- **Report Ref:** Chapter 3 (`pp. 12–13`, Table 3.2)
- **Summary of 54 Verified References (`auss_refs.bib`, 35 Crossref DOIs verified 02 Nov 2026):**
  - AUV Control & Hovering: Wynn 2014 [1], Yuh 2000 [2], Sahoo 2019 [3], Ribas 2012 [4], Carreras 2018 [5], Willners 2021 [6], von Benzon 2022 [7].
  - VBE & Gliders: Webb 2001 [8], Eriksen 2001 [9], Sherman 2001 [10], Tangirala 2007 [11], Worall 2007 [12].
  - Navigation & Refraction: Paull 2014 [13], Kalman 1960 [14], Moore & Stouch 2016 [15], Macenski 2022 [16], Treibitz 2012 [24].
  - Acoustics, AI & Mechanics: Urick 1983 [18], Francois & Garrison 1982 [19], Thorp 1967 [20], Valdenegro-Toro 2016 [25], Hornung 2013 [27], Fossen 2011 [21], Windenburg & Trilling 1934 [23].

### Slide 9: Research Gap
- **Report Ref:** Chapter 3 (`p. 13`, Table 3.3)
- **Four Quantified Gaps:**
  1. **Uncoupled Subsystem Sizing:** Combined closure of hull volume, battery energy, thrust current, and VBE timing is rarely verified pre-build.
  2. **Single-Point Companion PC Failure:** Low-cost ROV conversions rarely separate failsafe/surfacing onto an isolated low-power MCU.
  3. **Unbounded DVL-Free Drift:** Optical-flow/low-cost substitutions lack Monte-Carlo drift bounds.
  4. **Unrealistic AI Priors:** Curated offline FLS mAP@0.5 sits at 74–88%; >95% cannot be claimed without an in-water dataset.

### Slide 10: Novelty of the Project
- **Report Ref:** Chapter 4 (`p. 14`, Table 4.1)
- **Key Points (Strict Integrity — No World-First Claims):**
  - **Novel Behaviour:** Acknowledgement-gated low-battery recovery (20% SOC surface → GNSS → SBD alert → 12-min bounded hold for MT ACK `0x81+HMAC`; 6 retries = **0.25 Wh / 0.096%** pack).
  - **Novel Application:** Dual-use of mandated surfacing for GNSS drift reset + covariance-jump self-measurement.
  - **Methodological:** 56-equation pre-procurement design-closure gate tied to 166 BOM lines & 77 EVR holds.
  - **Adapted / Unevaluated:** ArduSub/ROS 2/KiCad 7 PCBs/React dashboard are adapted; all physical metrics remain unevaluated.

### Slide 11: Proposed System Overview
- **Report Ref:** Chapter 5 (`pp. 15–16`, Figs. 5.1–5.3, Table 5.1)
- **Visuals to Embed:**
  - `Paper/AUSS_LaTeX_Source_Project/figures/diagrams/d01_architecture.png` (4-processor & 3-failure-domain architecture)
  - `Paper/AUSS_LaTeX_Source_Project/figures/diagrams/d02_mechanical.png` (mechanical concept elevation)
  - `Diagram/Block_Diagrams/AUSS_Engineering_Diagrams_Source/ch01/Fig_1-2_mission_control_c2_architecture.png` (end-to-end C2)
- **Key Specs:** 4 processors (`Pixhawk 6C`, `Pi 4`, `Jetson Orin Nano`, `Teensy 4.1`), dashed open links (`MH-EVR-02, -03, -06, -23, -27`), `6061-T6` inner hull + flooded `900×160 mm` fairing + dorsal SATCOM mast.

### Slide 12: Methodology Used
- **Report Ref:** Chapter 6 (`pp. 17–18`, Fig. 6.1, Table 6.1)
- **Visual to Embed:** `hb_fig14-1_staged.png` (Stages S0–S8 gated validation pipeline).
- **Content:** Verification-gated methodology separating completed desktop stages (Requirements → 54-ref Literature → Rev 8.0 Architecture → BOM Rev B → 56-eq Python Analysis → CAD R3 & Pre-Fab Audit → KiCad 7 PCB Checks → PC Software/Codec) from pending stages (GNIT/R3.1 review → Funded Procurement → Proof Test → Bench/Tank Validation).

### Slide 13: Hardware Components
- **Report Ref:** Chapter 7 (`pp. 19–21`), Chapter 8 (`pp. 22–24`), Chapter 12 (`p. 31`)
- **Visuals to Embed:**
  - `Diagram/Block_Diagrams/AUSS_Engineering_Diagrams_Source/ch03/Fig_3-1_pressure_hull_section.png`
  - `Diagram/Block_Diagrams/AUSS_Engineering_Diagrams_Source/ch04/Fig_4-1_complete_electrical_architecture.png`
  - `pcb_layouts_combined.png` (KiCad 7 EPDB / CIB / VBED layouts — label *CAD Only, Not Fabricated*)
  - `Photos and Visuals/Concept_Renders/AUSS_3D_Hull_Concept_Render_01.png` (label *Digital Concept Render*)
- **Key Verified Numbers:** 166 BOM Rev B lines (54 ready `₹1,99,042` ex-imp / Cat A `₹2,34,860` incl. imp; 74 tech hold; 1 DoT hold; Full A+B+C+G `₹20.08 L` / `₹23.10 L` w/ 15% cont.); 3×4-layer PCBs (`ERC/DRC/parity = 0`, `Bench_Test_Record = NOT TESTED`, 13 blockers); CAD R3 has 10 pre-fab issues (`ISS-PRE-01..10`) on hold.

### Slide 14: Software / Tools Used
- **Report Ref:** Chapter 9 (`pp. 25–27`, Figs. 9.1–9.2, Table 9.1)
- **Visuals to Embed:** `d04_controllers.png`, `d06_navigation.png`.
- **Content:** ArduSub 4.7.x / BlueOS / QGroundControl 5.x; Teensyduino C++ (Listings G.9–G.10); ROS 2 Humble (`robot_localization` 30 Hz EKF, `Nav2–MAVROS` bridge with `type_mask 1479` fix); KiCad 7.0.11; Python (`numpy`, `matplotlib`); React 18 / TypeScript / Tailwind + FastAPI / SQLite Mission Control stack. Note: Zero software has executed on target hardware.

### Slide 15: Prototype Development
- **Report Ref:** Chapter 11 (`p. 31`, Table 11.1), Chapters 7–8 (`pp. 19–24`)
- **Explicit Status Message:** Designed, analytically closed, and CAD/software-prototyped — **ZERO hardware procured, machined, fabricated, or physically tested** (`Budget_Dashboard spent = ₹0`; `Handbook App. K` and `Bench_Test_Record.csv` empty). Include compact subsystem status matrix (Designed / Analysed / CAD-SW Built / Procured = No / Built = No / Tested = No).

### Slide 16: Demonstration
- **Report Ref:** Chapter 9 (`pp. 26–27`, Figs. 9.3–9.4), Chapter 11 (`p. 31`)
- **Visuals to Embed:** `dash_overview.png`, `dash_power.png` (from `AUSS_Project_Submission_17_December_2026.zip`), with bold **`SIMULATED DATA — NO VEHICLE CONNECTED`** badge.
- **Content:** Live browser walkthrough of Mission Control Console (36 TSX routes / 34 in HTML build, 6 groups) running 5 replayable scenarios (`AUSS-SIM-001..005`) with explicit freshness tags (`LIVE`, `DELAYED`, `STALE`, `UNAVAILABLE`, `SIMULATED`), plus 100,000-case Python codec test. Disclose legacy `VN-100` (23 hits) & `DVL` (71 hits) strings pending Rev 8.0 dataset refresh.

### Slide 17: Results and Observations
- **Report Ref:** Chapter 10 (`pp. 28–30`, Figs. 10.1–10.5, Table 10.1)
- **Visuals to Embed:** `g01_hull.png`, `g03_power_endurance.png`, `g04_vbe.png`, `g06_nav_sbd.png`.
- **Key Numbers (Tag Every Class):**
  - Hull `[Analytical]`: Yield SF **23.45**, WT buckling SF **17.56** at 100 m (`P_cr = 17.65 MPa`); `0.65 mm` yield wall buckles at `2–12 m`.
  - Propulsion `[Analytical]`: Rank 5 mixer (`pitch = 0`); **93.62 N** surge at `55 A` firmware limit (`145.62 N` uncapped).
  - Endurance `[Analytical Est.]`: **5.31–8.12 h** electronics-only (NO propulsion); **1.36–5.07 h** (`3.08 h` ref) with propulsion; `18 h` infeasible (`1,708 Wh` needed).
  - VBE `[Computational]`: **210–840 s** emergence fill at `50–200 mL/min` vs `120 s` timeout (`>= 350 mL/min` needed).
  - Navigation `[Monte-Carlo]`: **12–60 m RMS** drift over `600 m` without DVL.
  - SBD `[Analytical]` & Codec `[PC Test]`: `p >= 0.39` per attempt (6 tries for 95% delivery); **100,000 / 100,000** codec round-trips exact (found 6-bit >63% battery wrap).

### Slide 18: Paper Publication Status
- **Report Ref:** Chapter 13 (`p. 33`, Table 13.1)
- **Exact Status (Do NOT Misrepresent):**
  - **AUSS Journal Manuscript** (`20 pp.`, IEEEtran): Prepared (02 Nov 2026); **NOT submitted**. Target 1: *Engineering Research Express* (IOP, 79/100, ₹0); Backup: *IEI Series C* (72/100).
  - **AUSS Conference Manuscript**: Under revision; **NOT submitted**; venue TBC.
  - **Predecessor AUSD Only (Not AUSS Evidence):** ICICET-2026 presentation & **Best Student Project Award** (Aug 2026, different team); **Indian Patent App. 202631069434 A** (published 19 Jun 2026, **not granted**).

### Slide 19: Challenges and Solutions
- **Report Ref:** Chapter 15 (`p. 35`, Table 15.1)
- **8 Key Challenges + Proposed Mitigations (Clearly Marked *Proposed, Not Implemented*):**
  1. No hardware / funding awaited (`₹0` spent) → Staged Phase-1 funding (`₹2.35L–2.97L`).
  2. Endurance gap (`5.3–8.1 h` elec / `3.1 h` prop vs `18 h`) → Decision `MH-EVR-34` (accept Phase-1 duration or add pod).
  3. CAD R3 10 pre-fab issues (`-2.84 kgf` deficit, PCD/T200 clashes) → R3.1 geometry update + external foam pods.
  4. `144 A` T200 surge vs `60 A` PM02 → `55 A` firmware cap + M3 single-thruster test (`MH-EVR-09`).
  5. VBE `210–840 s` vs `120 s` timeout & oil return → `>= 350 mL/min` pump or FSM update (`SAT-EVR-07/08`).
  6. DVL omission (`12–60 m` drift) → Surfaced GNSS covariance reset + tank-only `PMW3901`.
  7. Open interfaces & low-battery FSM conflict (`MH-EVR-02, -03, -13, -14, -23, -27`).
  8. DoT clearance for RockBLOCK 9603 (`MH-EVR-33`) & legacy dashboard labels.

### Slide 20: Future Scope
- **Report Ref:** Chapter 16 (`p. 36`, Fig. 16.1, Table 16.1)
- **Visual to Embed:** `gantt_plan.png` (24-week `M0–M6` schedule from fund release `W0`).
- **Milestones (Conditional on Funding `W0`):** `M0` (W0–2) Quotations & R3.1 sync → `M1` (W2–7) Dry bench → `M2` (W5–10) Sensors & 30 m tether → **`M3` (W8–12, Gate)** Single-T200 tank test & Verification Closure → `M4` (W12–18) Hull CNC & 150 m proof test → `M5` (W14–20) Full integration → `M6` (W20–24) Supervised tethered tank demonstration & Final Thesis / ERX submission.

### Slide 21: Conclusion
- **Report Ref:** Chapter 17 (`p. 37`), Chapter 14 (`p. 34`, Table 14.1)
- **Key Takeaways:** Consolidated, verification-gated, traceable Rev 8.0 engineering design ready for staged procurement; analytical studies uncovered critical structural, current, endurance, and CAD conflicts *before* funds were spent; PCB CAD (under review), PC-verified software, and IEEE manuscript are ready; hardware fabrication and validation await funding sanction.

### Slide 22: References
- **Report Ref:** References Section (`pp. 38–39`, `[1]`–`[32]`)
- **Selected Core IEEE Citations (Crossref Verified 02 Nov 2026):** Yuh [2], Ribas [4] (Girona 500), Carreras [5] (Sparus II), Willners [6] (ROV→AUV), Webb [8] (SLOCUM), Paull [13] (AUV Nav), Fossen [21], Windenburg & Trilling [23], Francois & Garrison [19], Macenski [16] (ROS 2), Al-Shamma'a [31], Majumder [32] (AUSS Handbook Rev 8.0).

### Slide 23: Thank You
- **Report Ref:** Cover Page (`p. 1`), Conclusion (`p. 37`), Appendices A–D (`pp. 40–44`)
- **Content:** Thank You · Questions Welcome · Team Lead Contact (`Saptarshi Majumder, Roll 123231202072, Dept. of ECE, JISCE`) · Guide (`Dr. Moumita Pal, HOD ECE`) · Reference to Full 44-Page Official Phase II Progress Report & 8-Sheet Source Verification Workbook.
