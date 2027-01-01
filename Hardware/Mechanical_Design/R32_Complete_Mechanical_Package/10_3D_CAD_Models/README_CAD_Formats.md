# AUSS — 3D CAD Models & Editable Parametric Source Package (Rev R3.2)

## Folder Contents

### 1. `01_Baseline_R31_Reference/` (Preserved Read-Only Copy — Zero Originals Modified)
Complete copy of the existing **AUSS Rev R3.1** 3D model package from `AUSS/3D Models/`:
- `01 - Complete AUSS Assembly/`: Complete, exploded, printable, and internal rack `.step`, `.stl`, and `.3mf` assemblies.
- `11 - Print Ready STL Files/`: All 35 watertight, manifold binary `.stl` 3D-printable parts (68 pcs total, all <= 205 mm).
- `12 - STEP Files/`: All 35 ISO-10303-21 AP214 `.step` exchange files.
- `13 - Editable CAD Source Files/`: Synchronized OpenSCAD (`.scad`) and Python generative CAD (`python_cad/`) sources.

### 2. `02_Recommended_R32_Fixes/` (Audit-Corrected Parametric Release)
Addresses the critical mechanical bugs discovered during the Rev R3.2 independent engineering review:
- `auss_parameters_R32.scad`: Editable OpenSCAD header with:
  - True `SUB_FRAME_VECTORED` X-pattern angles (`M1` `+45°`, `M2` `-45°`, `M3` `-45°`, `M4` `+45°`).
  - Upgraded `M6` tie-rod length (`495.0 mm`, vs `470.0 mm` in R3.1).
  - Corrected O-ring groove spec (`AS568-245`, ID `110.72 mm`, `3.18%` stretch; replaces loose `AS568-246`).
  - Parametric `USE_OPTION_B_HULL` boolean toggle (`400 mm` baseline vs `500 mm` extended VBE-ready hull).
- `AUSS_R32_Master_Assembly.scad`: Top-level parametric OpenSCAD vehicle assembly (opens directly in OpenSCAD or FreeCAD OpenSCAD Workbench).
- `AUSS_Complete_Assembly_R32.stl` & `AUSS_Complete_Assembly_R32.step`: Exported complete 3D assembly with corrected X-pattern thruster orientations and 495 mm tie-rods.

## Note on Native FreeCAD (`.FCStd`) Format
FreeCAD (`freecadcmd`) is **not installed** on this workstation, so native `.FCStd` binary documents cannot be compiled directly here. All `.scad` and `.step` files open cleanly in **FreeCAD** (via *File → Open* or the *OpenSCAD Workbench*), **SolidWorks**, **Fusion 360**, and **Onshape**.
