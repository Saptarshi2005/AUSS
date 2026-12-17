// AUSS_SNS02_Ventral_Ping2_Bar30_Shoe_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 07 - External Hardware Mounts | Qty Req: 1 | Material: PETG
// Dimensions (mm): 60.0 x 96.0 x 24.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "SNS02";
part_qty = 1;
bbox_x = 60.0;
bbox_y = 96.0;
bbox_z = 24.0;

module sns02_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_SNS02_Ventral_Ping2_Bar30_Shoe_R31.stl", convexity=10);
}

sns02_solid();
