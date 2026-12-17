// AUSS_MST03_Radome_FitCheck_Mockup_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: PROVISIONAL / ON HOLD
// Category: 21 - Provisional Parts - DO NOT PRINT | Qty Req: 1 | Material: ASA
// Dimensions (mm): 84.0 x 84.0 x 85.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "MST03";
part_qty = 1;
bbox_x = 84.0;
bbox_y = 84.0;
bbox_z = 85.0;

module mst03_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_MST03_Radome_FitCheck_Mockup_R31.stl", convexity=10);
}

mst03_solid();
