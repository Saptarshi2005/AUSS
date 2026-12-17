// AUSS_PCB02_PCB02_CIB_Carrier_R32 — AUSS Modular Parametric OpenSCAD Wrapper (Empty Hollow Structure)
// Revision Status: Modified | Approval: APPROVED PROTO
// Category: 06 - PCB and Electronics Mounts | Qty Req: 1 | Material: PETG
// Dimensions (mm): 117.0 x 111.5 x 18.5 | Zero hardware geometry included inside!
include <auss_modular_parameters.scad>;

part_id = "PCB02";
part_qty = 1;
bbox_x = 117.0;
bbox_y = 111.5;
bbox_z = 18.5;

module pcb02_solid() {
    import("../../11 - Individual Print Ready STL Files/AUSS_PCB02_PCB02_CIB_Carrier_R32.stl", convexity=10);
}

pcb02_solid();
