// AUSS_PCB01_PCB01_EPDB_Carrier_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: APPROVED PROTO
// Category: 06 - PCB and Electronics Mounts | Qty Req: 1 | Material: PETG
// Dimensions (mm): 96.0 x 111.5 x 8.5 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "PCB01";
part_qty = 1;
bbox_x = 96.0;
bbox_y = 111.5;
bbox_z = 8.5;

module pcb01_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_PCB01_PCB01_EPDB_Carrier_R32.stl", convexity=10);
}

pcb01_solid();
