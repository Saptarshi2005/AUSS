// AUSS_PCB03_PCB03_VBED_FathomX_Deck_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: PROVISIONAL / ON HOLD
// Category: 06 - PCB and Electronics Mounts | Qty Req: 1 | Material: PETG
// Dimensions (mm): 86.0 x 111.5 x 8.0 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "PCB03";
part_qty = 1;
bbox_x = 86.0;
bbox_y = 111.5;
bbox_z = 8.0;

module pcb03_solid() {
    import("../../21 - Provisional Parts - DO NOT PRINT/STL/AUSS_PCB03_PCB03_VBED_FathomX_Deck_R32.stl", convexity=10);
}

pcb03_solid();
