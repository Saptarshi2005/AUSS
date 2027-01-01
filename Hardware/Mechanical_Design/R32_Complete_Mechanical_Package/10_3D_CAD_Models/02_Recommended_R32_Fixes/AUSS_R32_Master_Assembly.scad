// =========================================================================
// AUSS — Master Parametric Assembly (Revision R3.2 Recommended Fixes)
// Open directly in OpenSCAD or FreeCAD (OpenSCAD Workbench).
// Includes true SUB_FRAME_VECTORED X-pattern, L=495 mm tie-rods,
// non-pressure ASA fairing envelope, CNC 6061-T6 pressure hull & mast.
// =========================================================================

include <auss_parameters_R32.scad>
$fn = 48;

module fairing_envelope() {
    color([0.23, 0.43, 0.65, 0.30]) {
        // Cylindrical body (Z = 140..755)
        translate([0, 0, LEN_NOSE])
            difference() {
                cylinder(h = LEN_FWD_BODY + LEN_MID_BODY + LEN_AFT_BODY, d = FAIRING_OD);
                translate([0, 0, -1])
                    cylinder(h = LEN_FWD_BODY + LEN_MID_BODY + LEN_AFT_BODY + 2, d = FAIRING_ID);
            }
        // Nose cone (simplified shell)
        cylinder(h = LEN_NOSE, d1 = 55, d2 = FAIRING_OD);
        // Tail cone
        translate([0, 0, TOTAL_VEHICLE_LENGTH - LEN_TAIL])
            cylinder(h = LEN_TAIL, d1 = FAIRING_OD, d2 = 48);
    }
}

module pressure_hull() {
    z_start = 450.0 - PRESS_HULL_TUBE_L / 2.0;
    color([0.65, 0.67, 0.69]) {
        // Tube
        translate([0, 0, z_start])
            difference() {
                cylinder(h = PRESS_HULL_TUBE_L, d = PRESS_HULL_OD);
                translate([0, 0, -1]) cylinder(h = PRESS_HULL_TUBE_L + 2, d = PRESS_HULL_ID);
            }
        // Fwd & Aft Flanges (Ø150 x 10 mm)
        translate([0, 0, z_start - ENDCAP_FLANGE_THK])
            cylinder(h = ENDCAP_FLANGE_THK, d = ENDCAP_FLANGE_OD);
        translate([0, 0, z_start + PRESS_HULL_TUBE_L])
            cylinder(h = ENDCAP_FLANGE_THK, d = ENDCAP_FLANGE_OD);
    }
    // 4 x M6 Tie-Rods (L = 495 mm or 595 mm for Option B)
    color([0.85, 0.87, 0.89])
    for (a = [0, 90, 180, 270]) {
        translate([TIEROD_PCD/2 * cos(a), TIEROD_PCD/2 * sin(a), z_start - ENDCAP_FLANGE_THK - 15.5])
            cylinder(h = TIEROD_LENGTH, d = TIEROD_DIA);
    }
}

module t200_thruster() {
    color([0.12, 0.16, 0.20]) {
        difference() {
            cylinder(h = T200_LENGTH, d = T200_DUCT_OD, center = true);
            cylinder(h = T200_LENGTH + 2, d = T200_DUCT_ID, center = true);
        }
        cylinder(h = 90, d = 34, center = true);
    }
}

module propulsion_x_pattern() {
    // M1 Fwd Stbd (+45)
    translate([ R_THR_HORIZ, 0, Z_THR_FWD]) rotate([0, ANG_M1_FWD_STBD, 0]) t200_thruster();
    // M2 Fwd Port (-45)
    translate([-R_THR_HORIZ, 0, Z_THR_FWD]) rotate([0, ANG_M2_FWD_PORT, 0]) t200_thruster();
    // M3 Aft Stbd (-45) — FIXED vs R3.1!
    translate([ R_THR_HORIZ, 0, Z_THR_AFT]) rotate([0, ANG_M3_AFT_STBD, 0]) t200_thruster();
    // M4 Aft Port (+45) — FIXED vs R3.1!
    translate([-R_THR_HORIZ, 0, Z_THR_AFT]) rotate([0, ANG_M4_AFT_PORT, 0]) t200_thruster();
    // M5 Mid Port Vertical
    translate([-R_THR_VERT, 0, Z_THR_MID]) rotate([90, 0, 0]) t200_thruster();
    // M6 Mid Stbd Vertical
    translate([ R_THR_VERT, 0, Z_THR_MID]) rotate([90, 0, 0]) t200_thruster();
}

module satcom_mast() {
    color([0.70, 0.73, 0.75])
        translate([0, 75, Z_MAST]) rotate([-90, 0, 0]) cylinder(h = MAST_TUBE_L, d = MAST_TUBE_OD);
    color([0.95, 0.61, 0.07])
        translate([0, 395, Z_MAST]) rotate([-90, 0, 0]) cylinder(h = RADOME_H, d = RADOME_OD);
}

// Assemble full vehicle
pressure_hull();
propulsion_x_pattern();
satcom_mast();
fairing_envelope();
