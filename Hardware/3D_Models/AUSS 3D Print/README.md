# AUSS 3D Print — Modular Internal Pressure Hull Chassis Kit

**Project:** AUSS — Autonomous Underwater Surveillance Submarine  
**Revision:** R3.2-KIT (2026-12-25)  
**Verified Envelope:** `Ø117.0 mm OD × 464.0 mm L` (1.50 mm radial gap inside `Ø120.00 mm` Al 6061-T6 bore)  
**Print Integrity:** **23 / 23 unique STLs watertight & manifold** (`0` boundary edges, `0` non-manifold edges, `0` bore failures), **100% fit `300 × 300 mm`** (max part dimension = `226.0 mm`).

## Folder Structure
- `3D Models/` — Complete assembled (`AUSS_Internal_Chassis.step/.stl/.3mf/.scad`), exploded (`AUSS_Exploded_Assembly.step/.stl`), and cutaway pressure-hull reference (`AUSS_Chassis_Inside_Hull_Ref.step/.stl`).
- `STL Files/` — All 23 individually printable binary `.stl` files (34 total printed pieces).
- `STEP Files/` — All 23 editable ISO-10303-21 AP214 `.step` files.
- `Assembly Drawing/` — `DWG_AUSS_Internal_Chassis_ISO_A3` (`PDF`/`SVG`/`DXF`), `AUSS_Assembly_Guide.pdf`, `AUSS_Internal_Chassis_3D_Views.png`, `AUSS_Individual_Parts_Gallery.png`.
- `Print Guide/` — `AUSS_3D_Printing_Guide.pdf` (material, walls, infill, orientation, supports, est. grams & print time).
- `Parts List/` — `AUSS_Modular_Chassis_BOM.xlsx`, `.csv`, and `auss_kit_verification.json`.

## Read Before Printing
1. **ESP32 vs Teensy 4.1:** Active AUSS specs (`MERH Rev 8.0`, `BOM Rev B`, `KiCad Rev A`) contain **zero ESP32 references** — they use a **PJRC Teensy 4.1** socketed on `PCB-02 CIB (95×110 mm)`. `CH-19` matches verified `PCB-02 CIB`; `CH-23` is a blank slotted adapter bracket if you add an ESP32 separately (pending board measurement).
2. **400 mm vs 500 mm Pressure Hull:** `110 mm (PCB-01/02) + 100 mm (Jetson) + 185 mm (4S10P) = 395 mm` leaves only `5 mm` inside a `400 mm` hull. This **464 mm 4-ring modular kit** fits the recommended **Option B (`500 mm` clear internal length / `544 mm` tube)** with `36 mm` wire-bend clearance.
3. **Materials:** Print rings/trays in **PETG** and rails/brackets/ESCs in **PETG-CF** (hardened steel nozzle). Do **NOT** use PLA in the sealed hull.
4. **Native FreeCAD note:** FreeCAD is not installed on this Mac; `.scad` and `.step` files open directly in FreeCAD.
