# AUSS — Custom 3D Models & Manufacturing Package (CAD Revision R3.1)

**Project:** Development and Evaluation of an Autonomous Underwater Surveillance Submarine (AUSS)  
**Authoritative Baselines Referenced:** `AUSS-MERH-001 Rev 8.0` | `Master BOM Rev B` | `PCB Package Rev A` | `Pre-Fab Audit ISS-PRE-01..10`  
**Package Status:** Digitally Verified (`35` custom printable part families / `68` pcs | `35/35` STL+STEP+3MF clean | `84`-part complete assembly `PASS`, `0` collisions). Requires guide/engineering sign-off prior to safety-critical fabrication.

## Folder Hierarchy (`~/Desktop/AUSS/3D Models/`)
- `00 - Master Documentation/` — `AUSS_Master_3D_Printing_BOM.xlsx`, `AUSS_Non_Printable_and_CNC_Components_Register.xlsx`, `AUSS_3D_Printing_and_Assembly_Handbook.pdf` & `.docx`.
- `01 - Complete AUSS Assembly/` — Full 84-part complete & exploded assemblies (`.stl`, `.step`, `.3mf`), high-res preview renders, and 2D hull packaging schematic.
- `02 - External Fairing and Structure/` — Flooded segmented ASA fairing (`EXT01..07`) & provisional syntactic buoyancy pods (`EXT08`).
- `03 - Internal Electronics Mounts/` — Removable 3-bay avionics rack bulkheads, Jetson/Pi4/Pixhawk trays & ESC thermal side carriers (`INT01..05`).
- `04 - PCB Mounting Structures/` — Exact KiCad Rev A custom carriers for `PCB-01 EPDB`, `PCB-02 CIB`, and `PCB-03 VBED` (`PCB01..03`).
- `05 - Battery and Power Mounts/` — Provisional 4S10P cradle (`BAT01` @ `Y=-41 mm`), retention saddle (`BAT02`), and switch/fuse bracket (`PWR01`).
- `06 - Thruster Mounting Structures/` — 45° canted horizontal pylons (`THR01` @ `R=172 mm`) and vertical pylons (`THR02` @ `R=145 mm`).
- `07 - Sensor Mounts/` — Nose camera/light rig (`SNS01`), ventral Ping2/Bar30 shoe (`SNS02`), and provisional sonar carrier (`SNS03`).
- `08 - Mast and Communication Supports/` — Dorsal mast saddle (`MST01`), radome internal carrier (`MST02`), and **`FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED`** GRP radome (`MST03`).
- `09 - Cable Management and Accessories/` — Internal harness comb (`CBL01`), external T200 fairlead (`CBL02`), and tie-rod dielectric bushings (`CBL03`).
- `10 - Assembly and Testing Fixtures/` — Vehicle cradle stand (`FIX01`), internal rack bench jig (`FIX02`), Priority 1 coupon (`FIX03`), and Ø120 mm fit-check sleeve (`FIX04`).
- `11 - Print Ready STL Files/` — Consolidated manifold millimeter binary STLs (`3MF/` subfolder contains `.3mf` packages).
- `12 - STEP Files/` — ISO-10303-21 AP214 solid boundary representations for all 35 custom parts.
- `13 - Editable CAD Source Files/` — Parametric Python CSG/mesh CAD suite (`python_cad/`) and synchronized OpenSCAD parametric files (`openscad/`).
- `14 - Engineering Drawings/` — Dimensioned PDF orthographic/isometric drawings (`35` part sheets + `3` Master/Exploded/Packaging sheets) and PNG previews (`Previews/`).
- `15 - 3D Printing Instructions/` — `AUSS_3D_Printing_Priority_and_Sequence.xlsx` and `AUSS_3D_Printing_Instructions_R31.md`.
- `16 - Design Verification/` — `AUSS_3D_Model_Design_Verification_Report.pdf`, `AUSS_Design_Assumptions_and_Issues_Register.xlsx`, and machine-verified JSON manifests.
- `17 - Provisional Models - Review Required/` — Consolidated copies of provisional/on-hold parts awaiting missing hardware specs or structural/architectural decisions.

## Key Engineering Warning
1. **DO NOT 3D PRINT** the Al 6061-T6 pressure hull (`Ø130/120 x 400 mm`), Ø150 mm O-ring end-caps, M6 316L tie-rods, M10 WetLink/potted penetrators, AS568-246 O-rings, GRP SATCOM radome (`A-21`), or 15 bar VBE hydraulic hardware.
2. **CRITICAL ARCHITECTURAL FINDING (`R31-NEW-03`):** 3D internal packaging proves the 400 mm clear hull bore is saturated (`~398 mm` consumed by Bay 1 PCBs, Bay 2 compute, and Bay 3 4S10P battery + autopilot + ESCs). The 0.8–1.0 L VBE hydraulic reservoir/pump **cannot** fit internally without extending the hull (`+100 mm`) or moving the VBE into an external pressure pod (`PRV01`).
