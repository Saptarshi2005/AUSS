// AUSS_INT03_Autopilot_Upper_Deck_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: PROVISIONAL / ON HOLD
// Category: 04 - Internal Mechanical Structures | Qty Req: 1 | Material: PETG
// Dimensions (mm): 92.0 x 174.0 x 10.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "INT03";
part_qty = 1;
bbox_x = 92.0;
bbox_y = 174.0;
bbox_z = 10.0;

module int03_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_INT03_Autopilot_Upper_Deck_R32.stl", convexity=10);
}

int03_solid();
