// AUSS_INT01_Rack_End_U_Frame_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: APPROVED PROTO
// Category: 04 - Internal Mechanical Structures | Qty Req: 2 | Material: PETG
// Dimensions (mm): 116.76 x 76.55 x 4.5 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "INT01";
part_qty = 2;
bbox_x = 116.76;
bbox_y = 76.55;
bbox_z = 4.5;

module int01_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_INT01_Rack_End_U_Frame_R32.stl", convexity=10);
}

int01_solid();
