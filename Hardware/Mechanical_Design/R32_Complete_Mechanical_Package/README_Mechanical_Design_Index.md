# AUSS — Complete Mechanical Design, Engineering Blueprint & Construction Package (Rev R3.2)

**Project:** AUSS — Autonomous Underwater Surveillance Submarine  
**Date:** 2026-12-25  
**Source Safety:** **ZERO** original files inside `AUSS/` were modified, renamed, moved, or deleted. All deliverables reside inside `AUSS/Mechanical Design/`.

## Folder Index

| # | Folder | Key Deliverables |
|---|---|---|
| 01 | `01_General_Arrangement/` | `DWG-AUSS-MECH-001` (PDF, SVG, DXF) — Overall General Arrangement (Side, Top, Front, Rear, ISO A3) |
| 02 | `02_Pressure_Hull_Design/` | `DWG-AUSS-MECH-002` (PDF, SVG, DXF) — Pressure Hull Section A-A, B-B, Nose/Tail, Stepped Joint |
| 03 | `03_Internal_Mechanical_Assembly/` | `DWG-AUSS-MECH-003` (PDF, SVG, DXF) — Longitudinal Cutaway, Bay 1/2/3 Sections, Clash Audit & Option B |
| 04 | `04_Thruster_Mounting/` | `DWG-AUSS-MECH-004` (PDF, SVG, DXF) — True `SUB_FRAME_VECTORED` X-Pattern, THR01/02 Pylons & Mixing Matrix |
| 05 | `05_Surveillance_Payload/` | `DWG-AUSS-MECH-005` (PDF, SVG, DXF) — Nose Dome, SNS01/02/03, SATCOM Mast & Ø70 ID GRP Radome |
| 06 | `06_Exploded_Assembly/` | `DWG-AUSS-MECH-006` (PDF, SVG, DXF) — Numbered Exploded View (1–24) & Parts List |
| 07 | `07_Manufacturing_Drawings/` | `DWG-AUSS-MECH-007` (Bulkheads, 6:1 O-Ring Gland, Penetrators) & `DWG-AUSS-MECH-008` (Build Sequence & Torque) |
| 08 | `08_Engineering_Calculations/` | `AUSS_Engineering_Calculations_Report.pdf`, `.xlsx` workbook, `auss_structural_calculations.py`, `.json` |
| 09 | `09_BOM_and_Fasteners/` | `AUSS_Master_Mechanical_BOM_and_Fasteners_R32.xlsx` (4 sheets) & `.csv` |
| 10 | `10_3D_CAD_Models/` | Preserved R3.1 `.step`/`.stl`/`.3mf`/`.scad` copy + R3.2 fixed parametric `.scad`, `.stl`, `.step`, `.3mf` |
| 11 | `11_Construction_Guide/` | `AUSS_Physical_Construction_and_Assembly_Guide.pdf` — Shop-floor fabrication & pre-dive checklist |

## Critical Pre-Fabrication Gate Summary
Do **NOT** cut metal or start wet-hardware prints until these R3.2 findings are reviewed and signed off:
1. **True X-Pattern Thrusters** (`M1||M4`, `M2||M3`; 3 CW + 3 CCW) fixed in `DWG-004` & R3.2 CAD (R3.1 `build_assemblies.py` was chevron/V).
2. **O-Ring Upgrade**: Use **AS568-245** (ID `110.72 mm`, `3.18%` stretch, 80–90A NBR) instead of loose `AS568-246` (`0.31%`).
3. **Tie-Rod Length**: Upgrade M6 316L rods from `470 mm` to **`495 mm`** (`~15.5 mm/end` nut engagement).
4. **Buoyancy Deficit**: `EXT08` pods are only `0.32 L` solid / `0.66 L` bbox each — ~**`6.0 kgf` negative** without foam (`~12.4 L` @ `500 kg/m³` needed for `+0.50 kgf`). Mast raises `CG_Y` to `+9.4 mm`.
5. **Internal Volume Saturation & Rack Clashes**: 400 mm bore is 100% full (no space for `0.8–1.0 L` VBE, BNO085, BMS, PWR01). **Option B (`500 mm` clear / `544 mm` tube)** strongly recommended before machining!
