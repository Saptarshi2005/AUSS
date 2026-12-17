// AUSS_SNS03_FLS_SSS_Modular_Bracket_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: PROVISIONAL / ON HOLD
// Category: 07 - External Hardware Mounts | Qty Req: 1 | Material: PETG-CF
// Dimensions (mm): 72.0 x 52.0 x 34.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "SNS03";
part_qty = 1;
bbox_x = 72.0;
bbox_y = 52.0;
bbox_z = 34.0;

module sns03_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_SNS03_FLS_SSS_Modular_Bracket_R31.stl", convexity=10);
}

sns03_solid();
