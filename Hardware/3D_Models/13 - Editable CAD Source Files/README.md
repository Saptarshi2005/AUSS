# AUSS Editable Parametric CAD Sources (Rev R3.1)

This folder contains two synchronized parametric CAD representations so any engineering change (hull length, thruster radius, PCB hole pitch, battery cell swell margin, fairing wall thickness) propagates consistently across the entire vehicle:

## 1. Authoritative Generative Python CAD (`python_cad/`)
Generates exact watertight binary `.stl`, ISO-10303-21 AP214 `.step`, `.3mf`, 84-part complete & exploded assemblies, automated collision audit JSON, 38 PDF drawings, 38 PNG previews, Excel workbooks, Handbook, and Verification Report.

### Workflow to Modify & Regenerate Everything
1. Edit the parametric constants inside `python_cad/auss_parameters.py`.
2. Re-run the full verified pipeline from terminal (`python3` 3.10+ with `numpy`, `matplotlib`, `reportlab`, `openpyxl`, `python-docx`):
   ```bash
   cd "/Users/saptarshimajumder/Desktop/AUSS/3D Models/13 - Editable CAD Source Files/python_cad"
   PYTHONPATH=. python3 build_all_parts.py
   PYTHONPATH=. python3 build_assemblies.py
   PYTHONPATH=. python3 generate_openscad_sources.py
   PYTHONPATH=. python3 render_previews_and_drawings.py
   PYTHONPATH=. python3 generate_workbooks.py
   PYTHONPATH=. python3 generate_handbook_and_reports.py
   ```
3. Inspect `16 - Design Verification/auss_cad_verification_manifest.json` and `auss_assembly_collision_report.json` to confirm `0` mesh failures and `0` assembly collisions.

## 2. Synchronized OpenSCAD Parametric Sources (`openscad/`)
- `auss_parameters.scad`: Shared parametric header imported via `use <auss_parameters.scad>` / `include <auss_parameters.scad>`.
- `AUSS_Master_Assembly_R31.scad`: Top-level parametric OpenSCAD vehicle layout.
- All 35 individual `AUSS_3DP_<ID>_<NAME>_R31.scad` files matching `auss_parameters.scad`.
