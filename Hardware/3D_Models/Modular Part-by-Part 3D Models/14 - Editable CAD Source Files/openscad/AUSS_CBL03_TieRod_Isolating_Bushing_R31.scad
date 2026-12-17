// AUSS_CBL03_TieRod_Isolating_Bushing_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 08 - Joining and Assembly Components | Qty Req: 8 | Material: PETG / PA6
// Dimensions (mm): 14.0 x 14.0 x 8.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "CBL03";
part_qty = 8;
bbox_x = 14.0;
bbox_y = 14.0;
bbox_z = 8.0;

module cbl03_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_CBL03_TieRod_Isolating_Bushing_R31.stl", convexity=10);
}

cbl03_solid();
