// AUSS_EXT07_Mid_Service_Access_Hatch_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: APPROVED PROTO
// Category: 03 - External Body Sections | Qty Req: 1 | Material: ASA
// Dimensions (mm): 71.21 x 11.6 x 114.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "EXT07";
part_qty = 1;
bbox_x = 71.21;
bbox_y = 11.6;
bbox_z = 114.0;

module ext07_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_EXT07_Mid_Service_Access_Hatch_R32.stl", convexity=10);
}

ext07_solid();
