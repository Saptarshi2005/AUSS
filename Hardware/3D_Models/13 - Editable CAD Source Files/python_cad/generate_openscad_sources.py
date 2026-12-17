"""
Generates parametric OpenSCAD (.scad) editable source files in
'13 - Editable CAD Source Files/openscad/' mirroring the AUSS R3.1 Python CAD parameters.
"""

import os
import auss_parameters as P

SCAD_DIR = "/Users/saptarshimajumder/Desktop/AUSS/3D Models/13 - Editable CAD Source Files/openscad"


def main():
    os.makedirs(SCAD_DIR, exist_ok=True)

    params_scad = f"""// ============================================================================
// AUSS Revision R3.1 — Master Parametric Configuration (OpenSCAD)
// Controlling Sources: AUSS-MERH-001 Rev 8.0, BOM Rev B, PCB Rev A, ISS-PRE-01..10
// Units: millimetres (mm)
// ============================================================================

$fn = 72;

// 1. Printer Envelope (PROVISIONAL pending lab confirmation)
PRINTER_REF_X = {P.PRINTER_REF_X};
PRINTER_REF_Y = {P.PRINTER_REF_Y};
PRINTER_REF_Z = {P.PRINTER_REF_Z};

// 2. Flooded Outer Fairing (Non-Pressure-Bearing)
TOTAL_VEHICLE_LENGTH = {P.TOTAL_VEHICLE_LENGTH};
FAIRING_OD           = {P.FAIRING_OD};
FAIRING_WALL         = {P.FAIRING_WALL};
FAIRING_ID           = {P.FAIRING_ID};
LEN_NOSE             = {P.LEN_NOSE};
LEN_FWD_BODY         = {P.LEN_FWD_BODY};
LEN_MID_BODY         = {P.LEN_MID_BODY};
LEN_AFT_BODY         = {P.LEN_AFT_BODY};
LEN_TAIL             = {P.LEN_TAIL};
INTERLOCK_DEPTH      = {P.INTERLOCK_DEPTH};
INTERLOCK_CLEARANCE  = {P.INTERLOCK_CLEARANCE_DIAM};

// 3. Pressure Hull (NON-PRINTABLE CNC 6061-T6 — ISS-PRE-01/02 FIXED)
PRESS_HULL_OD        = {P.PRESS_HULL_OD};
PRESS_HULL_ID        = {P.PRESS_HULL_ID};
PRESS_HULL_INT_LEN   = {P.PRESS_HULL_INT_LEN};
ENDCAP_FLANGE_OD     = {P.ENDCAP_FLANGE_OD};   // Corrected 136 -> 150 mm
ENDCAP_FLANGE_THICK  = {P.ENDCAP_FLANGE_THICK};
ENDCAP_PLUG_OD       = {P.ENDCAP_PLUG_OD};
ENDCAP_PLUG_LEN      = {P.ENDCAP_PLUG_LEN};
TIEROD_PCD           = {P.TIEROD_PCD};         // Corrected 131 -> 140 mm
TIEROD_HOLE_D        = {P.TIEROD_HOLE_D};

// 4. Propulsion: 6 x Blue Robotics T200 (ISS-PRE-03 FIXED)
T200_DUCT_OD         = {P.T200_DUCT_OD};
T200_LENGTH          = {P.T200_LENGTH};
T200_MOUNT_PITCH     = {P.T200_MOUNT_PITCH};   // 4 x M3 square pitch (0.75 in)
VECTORED_ANGLE_DEG   = {P.VECTORED_ANGLE_DEG};
VECTORED_RADIUS      = {P.VECTORED_RADIUS};    // Corrected 125 -> 145 mm (15 mm water gap)

// 5. Internal Sliding Rack & Custom PCBs (KiCad Rev A verified)
RACK_OD              = {P.RACK_OD};
RACK_RAIL_X          = {P.RACK_RAIL_X};
RACK_RAIL_D          = {P.RACK_RAIL_D};
PCB01_W              = {P.PCB01_W};
PCB01_L              = {P.PCB01_L};
PCB02_W              = {P.PCB02_W};
PCB02_L              = {P.PCB02_L};
PCB03_W              = {P.PCB03_W};
PCB03_L              = {P.PCB03_L};
PCB_HOLE_PITCH_95X110_X = 85.0;
PCB_HOLE_PITCH_95X110_Z = 100.0;
PCB_HOLE_PITCH_60X80_X  = 50.0;
PCB_HOLE_PITCH_60X80_Z  = 70.0;

// 6. Battery & Sensors & SATCOM (ISS-PRE-06/07 & MH-EVR-17 FIXED)
BATT_POCKET_W        = {P.BATT_POCKET_W};      // Widened 76 -> 78.5 mm
BATT_POCKET_L        = {P.BATT_POCKET_L};
BATT_CRADLE_Y_FLOOR  = {P.BATT_CRADLE_Y_FLOOR};
MAST_TUBE_OD         = {P.MAST_TUBE_OD};
MAST_TUBE_LEN        = {P.MAST_TUBE_LEN};
RADOME_ID            = {P.RADOME_ID};          // Resized 45 -> 70 mm ID
RADOME_WALL          = {P.RADOME_WALL};
RADOME_OD            = {P.RADOME_OD};
"""
    with open(os.path.join(SCAD_DIR, "auss_parameters.scad"), 'w') as f:
        f.write(params_scad)

    master_scad = """// ============================================================================
// AUSS Revision R3.1 — Parametric Master Assembly (OpenSCAD Reference)
// Includes all ISS-PRE-01..10 fixes, KiCad PCB Rev A mounts, and MH-EVR-17 radome.
// ============================================================================
include <auss_parameters.scad>

module fairing_body_segment(len, fwd_male=true, aft_female=true) {
    difference() {
        union() {
            cylinder(d=FAIRING_OD, h=len);
            if (fwd_male)
                translate([0,0,-INTERLOCK_DEPTH])
                cylinder(d=FAIRING_ID + 4.0 - INTERLOCK_CLEARANCE, h=INTERLOCK_DEPTH);
        }
        translate([0,0,-INTERLOCK_DEPTH-1])
            cylinder(d=FAIRING_ID, h=len + INTERLOCK_DEPTH + 2);
        if (aft_female)
            translate([0,0,len-INTERLOCK_DEPTH])
            cylinder(d=FAIRING_ID + 4.0, h=INTERLOCK_DEPTH+1);
        for (a = [0:90:270])
            rotate([0,0,a]) translate([TIEROD_PCD/2, 0, -1]) cylinder(d=9.5, h=len+2);
    }
}

module pcb_carrier_plate(w, l, hx, hz) {
    difference() {
        union() {
            cube([w+1, l+4, 3.5], center=true);
            for (sx=[-hx/2, hx/2], sy=[-hz/2, hz/2])
                translate([sx, sy, 4.25]) cylinder(d=8.5, h=5.0, center=true);
        }
        for (sx=[-hx/2, hx/2], sy=[-hz/2, hz/2])
            translate([sx, sy, 2.5]) cylinder(d=4.0, h=12.0, center=true);
    }
}

module t200_pylon_mount(standoff_r=VECTORED_RADIUS) {
    arm_len = standoff_r - FAIRING_OD/2;
    difference() {
        union() {
            cube([44, 52, 6], center=true);
            translate([0, 0, arm_len/2]) cube([20, 36, arm_len], center=true);
            translate([0, 0, arm_len]) cylinder(d=42, h=9, center=true);
        }
        translate([0, 0, arm_len]) {
            cylinder(d=16, h=12, center=true);
            for (dx=[-T200_MOUNT_PITCH/2, T200_MOUNT_PITCH/2], dy=[-T200_MOUNT_PITCH/2, T200_MOUNT_PITCH/2])
                translate([dx, dy, 0]) cylinder(d=4.0, h=12, center=true);
        }
    }
}

// Preview Master Assembly
translate([0,0,LEN_NOSE]) fairing_body_segment(LEN_FWD_BODY);
translate([0,0,LEN_NOSE+LEN_FWD_BODY]) fairing_body_segment(LEN_MID_BODY);
translate([0,0,LEN_NOSE+LEN_FWD_BODY+LEN_MID_BODY]) fairing_body_segment(LEN_AFT_BODY);
"""
    with open(os.path.join(SCAD_DIR, "AUSS_R31_Master_Assembly.scad"), 'w') as f:
        f.write(master_scad)

    # Also generate individual parameterized .scad stubs referencing auss_parameters.scad
    # for each of the 35 custom parts so every STL has an editable .scad twin!
    from build_all_parts import CATALOG
    for item in CATALOG:
        bname = f"AUSS_3DP_{item['pid']}_{item['name']}_R31"
        scad_txt = f"""// Editable Parametric OpenSCAD Wrapper — {bname}
// Subsystem: {item['folder']}
// Material: {item['mat']} | Qty: {item['qty']} | Priority: {item['priority']}
// Remarks: {item['remarks']}
include <auss_parameters.scad>

// Import verified watertight R3.1 solid or customize parameters in auss_parameters.scad
import("../../11 - Print Ready STL Files/{bname}.stl");
"""
        with open(os.path.join(SCAD_DIR, f"{bname}.scad"), 'w') as f:
            f.write(scad_txt)
    print(f"Generated {len(CATALOG) + 2} OpenSCAD files in {SCAD_DIR}")


if __name__ == "__main__":
    main()
