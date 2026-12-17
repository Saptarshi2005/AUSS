// AUSS_BAT02_Battery_Top_Retainer_Saddle_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: PROVISIONAL / ON HOLD
// Category: 05 - Battery and Power Mounts | Qty Req: 1 | Material: PETG
// Dimensions (mm): 82.0 x 186.0 x 10.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "BAT02";
part_qty = 1;
bbox_x = 82.0;
bbox_y = 186.0;
bbox_z = 10.0;

module bat02_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_BAT02_Battery_Top_Retainer_Saddle_R31.stl", convexity=10);
}

bat02_solid();
