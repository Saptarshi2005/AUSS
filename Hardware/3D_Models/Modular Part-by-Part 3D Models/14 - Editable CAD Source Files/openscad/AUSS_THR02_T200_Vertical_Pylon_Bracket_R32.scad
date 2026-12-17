// AUSS_THR02_T200_Vertical_Pylon_Bracket_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: PROVISIONAL / ON HOLD
// Category: 07 - External Hardware Mounts | Qty Req: 2 | Material: PETG-CF
// Dimensions (mm): 44.0 x 52.0 x 86.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "THR02";
part_qty = 2;
bbox_x = 44.0;
bbox_y = 52.0;
bbox_z = 86.0;

module thr02_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_THR02_T200_Vertical_Pylon_Bracket_R32.stl", convexity=10);
}

thr02_solid();
