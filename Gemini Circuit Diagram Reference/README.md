# AUSS — Gemini Circuit Diagram Reference Package

**Project:** Autonomous Underwater Surveillance Submarine (AUSS) — B.Tech Final-Year Prototype (JIS College of Engineering, Dept. of ECE)  
**Purpose:** Verified electrical, PCB, and wiring reference package for generating accurate electrical circuit diagrams and wiring schematics using Google Gemini.  
**Controlling Baseline:** `AUSS_Authoritative_Document_Index.md` (17 Dec 2026), `AUSS_Final_Verified_Procurement_BOM.xlsx` (Scenario A & B), `AUSS-PCB-PKG-001 Rev A` (17 Nov 2026), and core verified sections of `AUSS-MERH-001 Rev 8.0`.

---

## CRITICAL INSTRUCTIONS FOR GEMINI (READ FIRST)

1. **DO NOT use superseded AUSD / company-specific / legacy files** (all confirmed AUSD & company-specific files have been archived out of the active repository):
   - **IGNORE** any historical references to `ckt_diagram_AUSD_pinout_matrix.xlsx` (archived AUSD Arduino Mega + RC Receiver + Ultrasonic + RPi 5 concept).
   - **IGNORE** any legacy `24 V` / `48 V` schematics (`ref1/ref2/ref3`); AUSS is strictly **4S Li-ion (`11.2 V – 16.8 V`)**.
   - **IGNORE** superseded hardware: VectorNav VN-100 IMU, Water Linked DVL A50, Bosch BNO055, SparkFun Swarm M138, 2-thruster layout, 70 A Rev A fuse, and Teensy-as-primary-flight-controller.
2. **Respect Prototype Scope vs. Deferred R&D Scope**:
   - The **Approved B.Tech Functional Prototype (Scenario 1 / Scenario 2)** uses a 4S Li-ion bus (`14.8 V` nominal, `16.8 V` max), 6-thruster vectored propulsion, ArduSub flight controller (`Matek H743 / Pixhawk 4` in Scenario 1 or `Pixhawk 6C` in Scenario 2), `Raspberry Pi 4 (BlueOS)`, `Teensy 4.1 (Safety/Telemetry FSM)`, `Bar30` depth sensor, `BNO085` 9-DOF IMU, USB UVC low-light camera (`IMX322` in Sc1 / `BR D-01` in Sc2), Cat5e/Cat6 Ethernet tether, and safety interlocks (leak sensor, `BME280`, reed kill switch, main switch `SW1`, main fuse `F1`).
   - **Scenario 2** additionally fabricates the custom 4-layer `PCB-01 EPDB` and `PCB-02 CIB` boards (after resolving open design blockers).
   - **Deferred (DO NOT wire into the B.Tech Scenario 1/2 schematic unless explicitly drawing Scenario 3 R&D):** `Jetson Orin Nano`, `Ping2`, `Fathom-X`, `VBE / PCB-03 VBED`, `RockBLOCK 9603` (DoT hold), `GNSS`, `Ping360`, `Omniscan 450 SS`, `Oculus M750d FLS`, `Acoustic Modem`, and `WPT Docking`.
3. **Never treat unverified/provisional specs as finalized:** Flag every open blocker (`BV-01`, `MH-EVR-09`, `MH-EVR-27`, `D-01..D-20`, `CONN-01`) clearly on generated diagrams.

---

## Correct Order for Gemini to Analyse References

Read and process the files in this exact sequence:

1. **`README.md`** *(this file)* — Scope rules, exclusions, and reading order.
2. **`01_Approved_Prototype_Scope_and_Architecture.md`** — Approved B.Tech prototype electrical architecture, voltage rails (`VBAT_E`, `+5V_SYS`, `+5V_CTRL`, `+3V3_P`), current limits, and Scenario 1 vs. Scenario 2 vs. Scenario 3 boundaries.
3. **`02_Final_Essential_Component_List.csv`** *(and `.md`)* — Verified essential electrical components, exact part numbers, power requirements, communication interfaces, and compatibility status.
4. **`03_PCB_and_Electrical_Documentation_Index.md`** — Exact repository paths to the KiCad 7 schematics, routed layouts, PDFs, `Connector_Pinouts_all_boards.csv`, `Harness_Wiring_List.csv`, and `design_calcs.txt`.
5. **`04_Component_Compatibility_and_Datasheet_Index.md`** — Verified vendor/manufacturer links, logic levels (`3.3 V` vs `5 V`), bus protocols (`I2C`, `UART`, `PWM`, `Ethernet`, `USB`), and pinout integration notes.
6. **`05_Outstanding_Electrical_Uncertainties_and_Blockers.md`** — Mandatory list of open engineering holds and unresolved pinouts/ratings that require bench confirmation before fabrication or final sign-off.
