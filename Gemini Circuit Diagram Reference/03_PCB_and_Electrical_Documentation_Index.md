# 03 — PCB and Electrical Documentation Index

All existing custom PCB CAD designs, schematics, assembly drawings, harness wiring tables, and engineering calculations reside inside the AUSS repository and are preserved intact.

---

## 1. Authoritative Custom PCB Package (`AUSS-PCB-PKG-001 Rev A`, 17 Nov 2026)

| Artifact | Local AUSS Path | GitHub Repository Path | Status & Purpose |
| :--- | :--- | :--- | :--- |
| **Master PCB Package PDF (60 pp)** | `PCB Design/AUSS_PCB_Development/Documentation/AUSS_PCB_Design_Fabrication_Assembly_BringUp_Package_RevA.pdf` | `Hardware/PCB_Design/Documentation/AUSS_PCB_Design_Fabrication_Assembly_BringUp_Package_RevA.pdf` | Full schematics, layer plots, DFM, bring-up plan (unreleased prototype) |
| **Board 01: EPDB (Power Dist.)** | `PCB Design/AUSS_PCB_Development/Board_01_EPDB/` | `Hardware/PCB_Design/Board_01_EPDB/` | 4-layer 95x110 mm (2/1/1/2 oz): KiCad PCB, schematic PDF, BOM CSV, Gerbers, DRC/ERC (0 errors) |
| **Board 02: CIB (Controller/Teensy)** | `PCB Design/AUSS_PCB_Development/Board_02_CIB/` | `Hardware/PCB_Design/Board_02_CIB/` | 4-layer 95x110 mm (1/1/1/1 oz): Teensy 4.1 carrier, SATCOM/GNSS/I2C/probe interfaces (0 DRC/ERC errors) |
| **Board 03: VBED (Buoyancy Driver)** | `PCB Design/AUSS_PCB_Development/Board_03_VBED/` | `Hardware/PCB_Design/Board_03_VBED/` | 4-layer 60x80 mm (2/1/1/2 oz): **DEFERRED IN SCENARIO 1/2** (blocked by SAT-EVR-07 VBE return) |
| **Connector Pinouts (All 3 Boards)** | `PCB Design/AUSS_PCB_Development/Bring_Up/Connector_Pinouts_all_boards.csv` | `Hardware/PCB_Design/Bring_Up/Connector_Pinouts_all_boards.csv` | Exact pin-by-pin net assignments for `J101–J106`, `J201–J206`, `J301–J304` |
| **Harness Wiring List (`W1–W10`)** | `PCB Design/AUSS_PCB_Development/Bring_Up/Harness_Wiring_List.csv` | `Hardware/PCB_Design/Bring_Up/Harness_Wiring_List.csv` | Complete wire gauges, connector pairs, and inter-board harness definitions |
| **Harness Diagram** | `PCB Design/AUSS_PCB_Development/Bring_Up/Harness_Diagram.pdf` | `Hardware/PCB_Design/Bring_Up/Harness_Diagram.pdf` | Visual inter-board harness overview |
| **Interboard Interface Check** | `PCB Design/AUSS_PCB_Development/Bring_Up/Interboard_Interface_Check.txt` | `Hardware/PCB_Design/Bring_Up/Interboard_Interface_Check.txt` | Scripted 1:1 netlist parity verification (`PASS`) |
| **Electrical Design Calculations** | `PCB Design/AUSS_PCB_Development/Design_Inputs/design_calcs.txt` | `Hardware/PCB_Design/Design_Inputs/design_calcs.txt` | I2C pull-up rise time, IPC-2221 trace widths, LDO thermal, voltage drop calculations |
| **Board Design Inputs & Blockers** | `PCB Design/AUSS_PCB_Development/Design_Inputs/Board_Design_Inputs.csv` & `Design_Input_and_Blocker_Table.csv` | `Hardware/PCB_Design/Design_Inputs/` | Exact design specifications and blockers `D-01` through `TEENSY-01` |
| **Bring-Up & Bench Test Procedure** | `PCB Design/AUSS_PCB_Development/Bring_Up/Bring_Up_and_Bench_Test_Procedure.md` | `Hardware/PCB_Design/Bring_Up/Bring_Up_and_Bench_Test_Procedure.md` | Step-by-step power-up, short check, smoke-limit, and verification protocol |

---

## 2. Handbook, System Architecture & BOM References

| Artifact | Local AUSS Path | GitHub Repository Path | Notes |
| :--- | :--- | :--- | :--- |
| **Master Engineering Handbook (Rev 8.0)** | `Handbooks/AUSS_Final_Master_Engineering_Handbook.pdf` | `Documentation/Master_Handbook/AUSS_Final_Master_Engineering_Handbook.pdf` | Ch. 4–5 (Electrical & Power Architecture), Ch. 6–9 (Sensors/ROS2), App. A & I |
| **Authoritative Master BOM (Rev B)** | `BOM/GitHub_BOM_and_Procurement/AUSS_Official_Procurement_BOM.pdf` | `Hardware/BOM_and_Procurement/AUSS_Final_Master_BOM.xlsx` | Source of part numbers, vendor links, and validation IDs |
| **System Architecture Diagrams** | `Diagram/Block_Diagrams/` | `System_Architecture/Block_Diagrams/Engineering_Diagrams_Source/` | Ch. 4–5 electrical/power vector diagrams (SVG/PNG) |
| **BNO085 + ROS 2 Handbook** | `Handbooks/AUSS_BNO085_ROS2_Integration_Handbook.pdf` | `System_Architecture/Integration_Documentation/AUSS_BNO085_ROS2_Integration_Handbook.pdf` | IMU driver & interface notes |
| **Re-Audited Prototype BOM** | `Budget Audit and Cost Optimization/AUSS_Final_Verified_Procurement_BOM.xlsx` | `Budget Audit and Cost Optimization/AUSS_Final_Verified_Procurement_BOM.xlsx` | Scenario A & B approved B.Tech prototype configurations (see also `AUSS_Authoritative_Document_Index.md`) |

---

## 3. Superseded / Legacy Files (Archived & Excluded — DO NOT USE FOR CIRCUIT DESIGN)

The following legacy files were moved out of the active workspace to `AUSS_Protected_Archive_2026-12-17/` and must **never** be used for AUSS circuit design:
- `Hardware/Circuit_Diagrams/ckt_diagram_AUSD_pinout_matrix.xlsx` (AUSD Arduino Mega phase)
- `Hardware/Circuit_Diagrams/ref1_system_layout_schematic.jpg` (Legacy)
- `Hardware/Circuit_Diagrams/ref2_schematic_wiring_24v.jpg` (Legacy 24V system)
- `Hardware/Circuit_Diagrams/ref3_electronics_design_48v.jpg` (Legacy 48V system)
- `Software and Firmware/meaga_code_for_AUSD.ino` (Legacy Arduino Mega firmware)
