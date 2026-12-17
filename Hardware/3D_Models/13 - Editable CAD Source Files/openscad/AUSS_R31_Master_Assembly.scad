// ============================================================================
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
