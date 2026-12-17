// AUSS_INT04_ESC_Thermal_Side_Carrier_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: PROVISIONAL / ON HOLD
// Category: 04 - Internal Mechanical Structures | Qty Req: 2 | Material: PETG
// Dimensions (mm): 20.5 x 146.0 x 11.5 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "INT04";
part_qty = 2;
bbox_x = 20.5;
bbox_y = 146.0;
bbox_z = 11.5;

module int04_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_INT04_ESC_Thermal_Side_Carrier_R32.stl", convexity=10);
}

int04_solid();
