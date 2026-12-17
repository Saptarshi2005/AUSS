// AUSS_MST01_Dorsal_Mast_Saddle_Clamp_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: APPROVED PROTO
// Category: 07 - External Hardware Mounts | Qty Req: 1 | Material: PETG-CF
// Dimensions (mm): 50.5 x 54.0 x 46.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "MST01";
part_qty = 1;
bbox_x = 50.5;
bbox_y = 54.0;
bbox_z = 46.0;

module mst01_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_MST01_Dorsal_Mast_Saddle_Clamp_R32.stl", convexity=10);
}

mst01_solid();
