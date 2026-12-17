// AUSS_MST02_Radome_Internals_Carrier_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 07 - External Hardware Mounts | Qty Req: 1 | Material: PETG
// Dimensions (mm): 66.0 x 66.0 x 36.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "MST02";
part_qty = 1;
bbox_x = 66.0;
bbox_y = 66.0;
bbox_z = 36.0;

module mst02_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_MST02_Radome_Internals_Carrier_R31.stl", convexity=10);
}

mst02_solid();
