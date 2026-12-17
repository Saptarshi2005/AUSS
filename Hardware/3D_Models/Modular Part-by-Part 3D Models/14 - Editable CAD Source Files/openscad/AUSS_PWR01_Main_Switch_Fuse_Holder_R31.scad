// AUSS_PWR01_Main_Switch_Fuse_Holder_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: PROVISIONAL / ON HOLD
// Category: 05 - Battery and Power Mounts | Qty Req: 1 | Material: PETG
// Dimensions (mm): 62.0 x 46.0 x 16.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "PWR01";
part_qty = 1;
bbox_x = 62.0;
bbox_y = 46.0;
bbox_z = 16.0;

module pwr01_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_PWR01_Main_Switch_Fuse_Holder_R31.stl", convexity=10);
}

pwr01_solid();
