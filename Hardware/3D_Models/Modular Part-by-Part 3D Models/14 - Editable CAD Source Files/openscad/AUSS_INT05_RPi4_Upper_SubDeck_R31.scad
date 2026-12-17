// AUSS_INT05_RPi4_Upper_SubDeck_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: APPROVED PROTO
// Category: 04 - Internal Mechanical Structures | Qty Req: 1 | Material: PETG
// Dimensions (mm): 84.0 x 96.0 x 7.5 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "INT05";
part_qty = 1;
bbox_x = 84.0;
bbox_y = 96.0;
bbox_z = 7.5;

module int05_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_INT05_RPi4_Upper_SubDeck_R31.stl", convexity=10);
}

int05_solid();
