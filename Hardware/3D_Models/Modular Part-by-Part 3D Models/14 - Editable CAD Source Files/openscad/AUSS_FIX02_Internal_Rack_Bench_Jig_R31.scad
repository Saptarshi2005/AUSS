// AUSS_FIX02_Internal_Rack_Bench_Jig_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 10 - Assembly Fixtures and Accessories | Qty Req: 2 | Material: PLA / PETG
// Dimensions (mm): 136.0 x 68.0 x 22.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "FIX02";
part_qty = 2;
bbox_x = 136.0;
bbox_y = 68.0;
bbox_z = 22.0;

module fix02_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_FIX02_Internal_Rack_Bench_Jig_R31.stl", convexity=10);
}

fix02_solid();
