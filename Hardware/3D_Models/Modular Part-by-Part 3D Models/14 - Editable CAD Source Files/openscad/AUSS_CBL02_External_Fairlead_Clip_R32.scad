// AUSS_CBL02_External_Fairlead_Clip_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: APPROVED PROTO
// Category: 09 - Cable Management Components | Qty Req: 8 | Material: ASA
// Dimensions (mm): 26.0 x 12.0 x 13.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "CBL02";
part_qty = 8;
bbox_x = 26.0;
bbox_y = 12.0;
bbox_z = 13.0;

module cbl02_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_CBL02_External_Fairlead_Clip_R32.stl", convexity=10);
}

cbl02_solid();
