// =========================================================================
// AUSS — Modular Internal Pressure Hull Chassis (Editable Parametric CAD)
// Open in OpenSCAD or FreeCAD (OpenSCAD Workbench). Units: mm
// Verified bore: Ø120.00 ID (rack OD = 117.00 mm -> 1.50 mm radial gap)
// NOTE: Option B 500 mm clear hull hosts full 464 mm 4-ring modular kit.
// =========================================================================
BORE_ID     = 120.00;
RACK_OD     = 117.00;
RAIL_X      = 51.0;
KEEL_Y      = -51.0;
Z_RING_FWD  = 0.0;
Z_RING_MID1 = 126.0;
Z_RING_MID2 = 240.0;
Z_RING_REAR = 454.0;
$fn = 48;

module support_ring(t=10) {
    difference() {
        cylinder(h=t, d=RACK_OD);
        translate([-RAIL_X, 0, -1]) cylinder(h=t+2, d=8.4);
        translate([ RAIL_X, 0, -1]) cylinder(h=t+2, d=8.4);
        translate([0, KEEL_Y, -1])  cylinder(h=t+2, d=8.4);
        translate([0, 0, -1])       cube([72, 26, t+2], center=true);
        translate([0, 31, -1])      cube([52, 18, t+2], center=true);
        translate([0, -30, -1])     cube([48, 16, t+2], center=true);
    }
}

module rail(L=452, w=8) {
    cube([w, 8, L], center=false);
}

// Show complete kit with translucent pressure hull reference
color([0.06, 0.46, 0.43]) {
    translate([0,0,Z_RING_FWD])  support_ring(10);
    translate([0,0,Z_RING_MID1]) support_ring(8);
    translate([0,0,Z_RING_MID2]) support_ring(8);
    translate([0,0,Z_RING_REAR]) support_ring(10);
}
color([0.2, 0.25, 0.33]) {
    translate([-RAIL_X-4, -4, 6]) rail(452, 8);
    translate([ RAIL_X-4, -4, 6]) rail(452, 8);
    translate([-5.5, KEEL_Y-4, 6]) rail(452, 11);
}
// Bay 1 PCBs, Bay 2 Compute, Bay 3 Battery/Pixhawk/ESCs (schematic boxes)
color([0.10, 0.65, 0.40, 0.8]) translate([-47.5,-33.5,14])  cube([95, 11, 110]); // PCB-01 EPDB
color([0.15, 0.70, 0.35, 0.8]) translate([-47.5,-14.0,14])  cube([95, 14, 110]); // PCB-02 CIB (Teensy 4.1)
color([0.16, 0.50, 0.73, 0.8]) translate([-30.0, 16.0,28])  cube([60, 11,  80]); // PCB-03 VBED
color([0.15, 0.39, 0.92, 0.8]) translate([-39.5,-18.0,137]) cube([79, 30, 100]); // Jetson Orin Nano
color([0.08, 0.50, 0.24, 0.8]) translate([-28.0, 22.0,144]) cube([56, 19,  85]); // RPi 4
color([0.85, 0.47, 0.02, 0.85])translate([-37.5,-37.0,258]) cube([75, 64, 185]); // 4S10P Battery
color([0.12, 0.16, 0.23, 0.9]) translate([-22.0, 35.0,262]) cube([44, 18,  85]); // Pixhawk 6C
color([0.65, 0.70, 0.75, 0.18]) translate([0,0,-18]) difference() {
    cylinder(h=500, d=130); translate([0,0,-1]) cylinder(h=502, d=120);
}
