// AUSS_EXT08B_Buoyancy_Pod_Top_Cover_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: New Subdivision | Approval: PROVISIONAL / ON HOLD
// Category: 03 - External Body Sections | Qty Req: 2 | Material: ASA
// Dimensions (mm): 56.0 x 188.0 x 17.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "EXT08B";
part_qty = 2;
bbox_x = 56.0;
bbox_y = 188.0;
bbox_z = 17.0;

module ext08b_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_EXT08B_Buoyancy_Pod_Top_Cover_R32.stl", convexity=10);
}

ext08b_solid();
