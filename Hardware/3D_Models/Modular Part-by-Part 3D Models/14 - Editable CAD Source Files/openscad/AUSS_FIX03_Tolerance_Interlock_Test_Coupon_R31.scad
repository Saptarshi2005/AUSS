// AUSS_FIX03_Tolerance_Interlock_Test_Coupon_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 10 - Assembly Fixtures and Accessories | Qty Req: 1 | Material: ASA / PETG
// Dimensions (mm): 95.0 x 50.0 x 10.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "FIX03";
part_qty = 1;
bbox_x = 95.0;
bbox_y = 50.0;
bbox_z = 10.0;

module fix03_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_FIX03_Tolerance_Interlock_Test_Coupon_R31.stl", convexity=10);
}

fix03_solid();
