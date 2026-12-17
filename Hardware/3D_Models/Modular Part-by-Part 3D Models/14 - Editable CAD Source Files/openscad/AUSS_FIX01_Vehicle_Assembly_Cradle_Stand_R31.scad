// AUSS_FIX01_Vehicle_Assembly_Cradle_Stand_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 10 - Assembly Fixtures and Accessories | Qty Req: 2 | Material: PLA / PETG
// Dimensions (mm): 184.0 x 118.0 x 28.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "FIX01";
part_qty = 2;
bbox_x = 184.0;
bbox_y = 118.0;
bbox_z = 28.0;

module fix01_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_FIX01_Vehicle_Assembly_Cradle_Stand_R31.stl", convexity=10);
}

fix01_solid();
