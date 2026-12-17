// AUSS_PRV01_VBE_Reservoir_Pump_Bracket_R31 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Retained | Approval: PROVISIONAL / ON HOLD
// Category: 21 - Provisional Parts - DO NOT PRINT | Qty Req: 1 | Material: PETG-CF
// Dimensions (mm): 88.0 x 96.0 x 26.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "PRV01";
part_qty = 1;
bbox_x = 88.0;
bbox_y = 96.0;
bbox_z = 26.0;

module prv01_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_PRV01_VBE_Reservoir_Pump_Bracket_R31.stl", convexity=10);
}

prv01_solid();
