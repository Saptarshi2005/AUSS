// ============================================================================
// AUSS Revision R3.1 — Master Parametric Configuration (OpenSCAD)
// Controlling Sources: AUSS-MERH-001 Rev 8.0, BOM Rev B, PCB Rev A, ISS-PRE-01..10
// Units: millimetres (mm)
// ============================================================================

$fn = 72;

// 1. Printer Envelope (PROVISIONAL pending lab confirmation)
PRINTER_REF_X = 300.0;
PRINTER_REF_Y = 300.0;
PRINTER_REF_Z = 300.0;

// 2. Flooded Outer Fairing (Non-Pressure-Bearing)
TOTAL_VEHICLE_LENGTH = 900.0;
FAIRING_OD           = 160.0;
FAIRING_WALL         = 4.0;
FAIRING_ID           = 152.0;
LEN_NOSE             = 140.0;
LEN_FWD_BODY         = 205.0;
LEN_MID_BODY         = 205.0;
LEN_AFT_BODY         = 205.0;
LEN_TAIL             = 145.0;
INTERLOCK_DEPTH      = 10.0;
INTERLOCK_CLEARANCE  = 0.2;

// 3. Pressure Hull (NON-PRINTABLE CNC 6061-T6 — ISS-PRE-01/02 FIXED)
PRESS_HULL_OD        = 130.0;
PRESS_HULL_ID        = 120.0;
PRESS_HULL_INT_LEN   = 400.0;
ENDCAP_FLANGE_OD     = 150.0;   // Corrected 136 -> 150 mm
ENDCAP_FLANGE_THICK  = 10.0;
ENDCAP_PLUG_OD       = 119.9;
ENDCAP_PLUG_LEN      = 22.0;
TIEROD_PCD           = 140.0;         // Corrected 131 -> 140 mm
TIEROD_HOLE_D        = 6.6;

// 4. Propulsion: 6 x Blue Robotics T200 (ISS-PRE-03 FIXED)
T200_DUCT_OD         = 100.0;
T200_LENGTH          = 113.0;
T200_MOUNT_PITCH     = 19.05;   // 4 x M3 square pitch (0.75 in)
VECTORED_ANGLE_DEG   = 45.0;
VECTORED_RADIUS      = 172.0;    // Corrected 125 -> 145 mm (15 mm water gap)

// 5. Internal Sliding Rack & Custom PCBs (KiCad Rev A verified)
RACK_OD              = 117.0;
RACK_RAIL_X          = 52.0;
RACK_RAIL_D          = 8.0;
PCB01_W              = 95.0;
PCB01_L              = 110.0;
PCB02_W              = 95.0;
PCB02_L              = 110.0;
PCB03_W              = 60.0;
PCB03_L              = 80.0;
PCB_HOLE_PITCH_95X110_X = 85.0;
PCB_HOLE_PITCH_95X110_Z = 100.0;
PCB_HOLE_PITCH_60X80_X  = 50.0;
PCB_HOLE_PITCH_60X80_Z  = 70.0;

// 6. Battery & Sensors & SATCOM (ISS-PRE-06/07 & MH-EVR-17 FIXED)
BATT_POCKET_W        = 78.5;      // Widened 76 -> 78.5 mm
BATT_POCKET_L        = 188.0;
BATT_CRADLE_Y_FLOOR  = -41.0;
MAST_TUBE_OD         = 25.0;
MAST_TUBE_LEN        = 320.0;
RADOME_ID            = 70.0;          // Resized 45 -> 70 mm ID
RADOME_WALL          = 7.0;
RADOME_OD            = 84.0;
