// AUSS_INT02_Compute_Bay_Tray_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: PROVISIONAL / ON HOLD
// Category: 04 - Internal Mechanical Structures | Qty Req: 1 | Material: PETG
// Dimensions (mm): 117.0 x 102.0 x 28.5 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "INT02";
part_qty = 1;
bbox_x = 117.0;
bbox_y = 102.0;
bbox_z = 28.5;

module int02_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_INT02_Compute_Bay_Tray_R32.stl", convexity=10);
}

int02_solid();
