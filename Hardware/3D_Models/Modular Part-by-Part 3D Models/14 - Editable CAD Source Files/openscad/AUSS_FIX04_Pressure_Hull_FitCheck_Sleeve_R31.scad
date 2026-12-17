// AUSS_FIX04_Pressure_Hull_FitCheck_Sleeve_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 10 - Assembly Fixtures and Accessories | Qty Req: 1 | Material: PETG
// Dimensions (mm): 150.0 x 150.0 x 45.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "FIX04";
part_qty = 1;
bbox_x = 150.0;
bbox_y = 150.0;
bbox_z = 45.0;

module fix04_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_FIX04_Pressure_Hull_FitCheck_Sleeve_R31.stl", convexity=10);
}

fix04_solid();
