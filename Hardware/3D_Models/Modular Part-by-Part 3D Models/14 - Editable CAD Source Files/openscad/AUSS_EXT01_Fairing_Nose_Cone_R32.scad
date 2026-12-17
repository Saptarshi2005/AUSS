// AUSS_EXT01_Fairing_Nose_Cone_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: APPROVED PROTO
// Category: 03 - External Body Sections | Qty Req: 1 | Material: ASA
// Dimensions (mm): 160.0 x 160.0 x 136.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "EXT01";
part_qty = 1;
bbox_x = 160.0;
bbox_y = 160.0;
bbox_z = 136.0;

module ext01_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_EXT01_Fairing_Nose_Cone_R32.stl", convexity=10);
}

ext01_solid();
