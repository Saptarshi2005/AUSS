// AUSS_CBL01_Internal_Harness_Comb_Clip_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: APPROVED PROTO
// Category: 09 - Cable Management Components | Qty Req: 6 | Material: PETG
// Dimensions (mm): 34.0 x 14.0 x 14.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "CBL01";
part_qty = 6;
bbox_x = 34.0;
bbox_y = 14.0;
bbox_z = 14.0;

module cbl01_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_CBL01_Internal_Harness_Comb_Clip_R32.stl", convexity=10);
}

cbl01_solid();
