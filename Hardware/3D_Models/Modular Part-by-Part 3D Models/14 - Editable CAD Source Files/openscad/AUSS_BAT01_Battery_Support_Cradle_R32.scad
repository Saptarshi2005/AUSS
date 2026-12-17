// AUSS_BAT01_Battery_Support_Cradle_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: PROVISIONAL / ON HOLD
// Category: 05 - Battery and Power Mounts | Qty Req: 1 | Material: PETG
// Dimensions (mm): 117.0 x 184.0 x 47.43 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "BAT01";
part_qty = 1;
bbox_x = 117.0;
bbox_y = 184.0;
bbox_z = 47.43;

module bat01_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_BAT01_Battery_Support_Cradle_R32.stl", convexity=10);
}

bat01_solid();
