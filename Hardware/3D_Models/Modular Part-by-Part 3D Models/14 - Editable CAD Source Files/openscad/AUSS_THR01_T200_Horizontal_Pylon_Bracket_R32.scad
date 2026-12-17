// AUSS_THR01_T200_Horizontal_Pylon_Bracket_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: PROVISIONAL / ON HOLD
// Category: 07 - External Hardware Mounts | Qty Req: 4 | Material: PETG-CF
// Dimensions (mm): 44.0 x 52.0 x 109.98 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "THR01";
part_qty = 4;
bbox_x = 44.0;
bbox_y = 52.0;
bbox_z = 109.98;

module thr01_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_THR01_T200_Horizontal_Pylon_Bracket_R32.stl", convexity=10);
}

thr01_solid();
