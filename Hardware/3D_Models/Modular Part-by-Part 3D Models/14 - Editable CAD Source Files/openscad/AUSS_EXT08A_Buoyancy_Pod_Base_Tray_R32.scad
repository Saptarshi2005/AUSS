// AUSS_EXT08A_Buoyancy_Pod_Base_Tray_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Subdivided & Modified | Approval: PROVISIONAL / ON HOLD
// Category: 03 - External Body Sections | Qty Req: 2 | Material: ASA
// Dimensions (mm): 56.0 x 188.0 x 32.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "EXT08A";
part_qty = 2;
bbox_x = 56.0;
bbox_y = 188.0;
bbox_z = 32.0;

module ext08a_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_EXT08A_Buoyancy_Pod_Base_Tray_R32.stl", convexity=10);
}

ext08a_solid();
