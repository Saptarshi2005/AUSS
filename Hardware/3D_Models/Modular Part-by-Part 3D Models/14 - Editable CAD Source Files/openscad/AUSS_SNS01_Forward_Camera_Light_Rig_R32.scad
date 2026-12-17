// AUSS_SNS01_Forward_Camera_Light_Rig_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: PROVISIONAL / ON HOLD
// Category: 07 - External Hardware Mounts | Qty Req: 1 | Material: PETG-CF
// Dimensions (mm): 91.5 x 44.0 x 22.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "SNS01";
part_qty = 1;
bbox_x = 91.5;
bbox_y = 44.0;
bbox_z = 22.0;

module sns01_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_SNS01_Forward_Camera_Light_Rig_R32.stl", convexity=10);
}

sns01_solid();
