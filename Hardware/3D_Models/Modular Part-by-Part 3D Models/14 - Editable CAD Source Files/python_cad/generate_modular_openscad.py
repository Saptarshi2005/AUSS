"""
AUSS Modular Redesign (R3.2) — Synchronised OpenSCAD Parametric Source Generator
Writes parametric OpenSCAD files into 14 - Editable CAD Source Files/openscad/:
  - auss_modular_parameters.scad
  - AUSS_Assembly_A_Empty_Structural_R32.scad
  - All 36 individual AUSS_<Part-ID>_<Part-Name>_<Rev>.scad files
"""

import json
import os
import modular_parameters as MP

MOD_ROOT = "/Users/saptarshimajumder/Desktop/AUSS/3D Models/Modular Part-by-Part 3D Models"


def main():
    scad_dir = os.path.join(MOD_ROOT, "14 - Editable CAD Source Files", "openscad")
    manifest = json.load(open(os.path.join(MOD_ROOT, "20 - Design Verification Reports", "modular_cad_verification_manifest.json")))

    params_scad = f"""// AUSS Modular Redesign (Rev R3.2) — Parametric Master Header (units: mm)
TOTAL_VEHICLE_LENGTH = {MP.TOTAL_VEHICLE_LENGTH};
FAIRING_OD = {MP.FAIRING_OD};
FAIRING_ID = {MP.FAIRING_ID};
PRESS_HULL_OD = {MP.PRESS_HULL_OD};
PRESS_HULL_ID = {MP.PRESS_HULL_ID};
PRESS_HULL_INT_LEN = {MP.PRESS_HULL_INT_LEN};
ENDCAP_FLANGE_OD = {MP.ENDCAP_FLANGE_OD};
TIEROD_PCD = {MP.TIEROD_PCD};
SEAM_BOLT_R = {MP.SEAM_BOLT_R};
VECTORED_RADIUS = {MP.VECTORED_RADIUS};
VECTORED_RADIUS_VERT = {MP.VECTORED_RADIUS_VERT};
ESC_CARRIER_X_OFFSET = {MP.ESC_CARRIER_X_OFFSET};
ESC_CARRIER_Y_CENTER = {MP.ESC_CARRIER_Y_CENTER};
SNS01_Z_GLOBAL = {MP.SNS01_Z_GLOBAL};
SNS01_LUMEN_X = {MP.SNS01_LUMEN_X};
T200_CABLE_SLOT_W = {MP.T200_CABLE_SLOT_W};
CBL01_SNAP_GAP_W = {MP.CBL01_SNAP_GAP_W};
"""
    with open(os.path.join(scad_dir, "auss_modular_parameters.scad"), "w") as f:
        f.write(params_scad)

    asm_scad = """// AUSS Assembly A — Empty Structural Parametric OpenSCAD Reference (Zero Fused Hardware)
include <auss_modular_parameters.scad>;

// Note: Imports exact hollow modular STLs from Approved Folder 11 or Provisional Folder 21 for visualization.
$fn = 72;
"""
    for r in manifest:
        bname = r["base_name"]
        d = r["dims_mm"]
        rel_stl = f"../../{r['stl_path_rel']}"
        scad_body = f"""// {bname} — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: {r['mod_status']} | Approval: {'APPROVED PROTO' if r['approved_for_mfg'] else 'PROVISIONAL / ON HOLD'}
// Category: {r['category_folder']} | Qty Req: {r['qty']} | Material: {r['material']}
// Dimensions (mm): {d[0]} x {d[1]} x {d[2]} | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "{r['part_id']}";
part_qty = {r['qty']};
bbox_x = {d[0]};
bbox_y = {d[1]};
bbox_z = {d[2]};

module {r['part_id'].lower()}_solid() {{
    import("{rel_stl}", convexity=10);
}}

{r['part_id'].lower()}_solid();
"""
        with open(os.path.join(scad_dir, f"{bname}.scad"), "w") as f:
            f.write(scad_body)
        if not r["part_id"].startswith(("FIX", "PRV")):
            asm_scad += f'// use <{bname}.scad>\n'

    with open(os.path.join(scad_dir, "AUSS_Assembly_A_Empty_Structural_R32.scad"), "w") as f:
        f.write(asm_scad)

    print(f"Generated {len(manifest) + 2} OpenSCAD files in {scad_dir}.")


if __name__ == "__main__":
    main()
