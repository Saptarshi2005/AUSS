// AUSS_EXT06_Fairing_Coupler_Ring_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 08 - Joining and Assembly Components | Qty Req: 4 | Material: PETG-CF
// Dimensions (mm): 151.6 x 151.6 x 20.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "EXT06";
part_qty = 4;
bbox_x = 151.6;
bbox_y = 151.6;
bbox_z = 20.0;

module ext06_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_EXT06_Fairing_Coupler_Ring_R31.stl", convexity=10);
}

ext06_solid();
