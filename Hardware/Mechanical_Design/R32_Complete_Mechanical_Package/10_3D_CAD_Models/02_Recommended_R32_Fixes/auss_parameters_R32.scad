// =========================================================================
// AUSS — Master Parametric Configuration (Revision R3.2 Recommended Fixes)
// Units: millimetres (mm) | Frame: +X Stbd, +Y Dorsal (Up), +Z Aft
// Fixes vs R3.1:
//   1. True SUB_FRAME_VECTORED X-pattern orientations (M1||M4, M2||M3)
//   2. Tie-rod length upgraded 470 -> 495 mm (~15.5 mm/end nut engagement)
//   3. O-ring upgraded AS568-246 -> AS568-245 (ID 110.72 mm, 3.18% stretch)
//   4. Non-colliding Bay 1-3 spacing + Option B 500 mm extended hull toggle
// =========================================================================

USE_OPTION_B_HULL = false;  // Set true for 500 mm clear hull (fits VBE + BMS)

// Outer Flooded Fairing (Non-pressure-bearing ASA)
TOTAL_VEHICLE_LENGTH = 900.0;
FAIRING_OD           = 160.0;
FAIRING_WALL         = 4.0;
FAIRING_ID           = FAIRING_OD - 2.0 * FAIRING_WALL;  // 152.0 mm

LEN_NOSE     = 140.0;
LEN_FWD_BODY = 205.0;
LEN_MID_BODY = 205.0;
LEN_AFT_BODY = 205.0;
LEN_TAIL     = 145.0;

// Internal CNC Pressure Hull (Al 6061-T6, Type III Hard Anodised)
PRESS_HULL_OD      = 130.0;
PRESS_HULL_ID      = 120.00;
PRESS_HULL_WALL    = 5.0;
PRESS_HULL_INT_LEN = USE_OPTION_B_HULL ? 500.0 : 400.0;
ENDCAP_FLANGE_OD   = 150.0;
ENDCAP_FLANGE_THK  = 10.0;
ENDCAP_PLUG_OD     = 119.92;   // R3.2 tightened H7/f6-like extrusion gap
ENDCAP_PLUG_LEN    = 22.0;
PRESS_HULL_TUBE_L  = PRESS_HULL_INT_LEN + 2.0 * ENDCAP_PLUG_LEN; // 444 or 544 mm

// Dual Radial O-Ring Gland (AS568-245 NBR 80-90A — 3.18% stretch!)
ORING_AS568_CODE   = "AS568-245";
ORING_ID           = 110.72;
ORING_CS           = 3.53;
ORING_GROOVE_W     = 4.75;
ORING_GROOVE_D     = 2.83;
ORING_ROOT_DIA     = ENDCAP_PLUG_OD - 2.0 * ORING_GROOVE_D;

// Longitudinal Tie-Rods (4 x M6 316L SS A4-70)
TIEROD_PCD    = 140.0;
TIEROD_DIA    = 6.0;
TIEROD_HOLE_D = 6.6;
TIEROD_LENGTH = PRESS_HULL_TUBE_L + 2.0 * ENDCAP_FLANGE_THK + 31.0; // 495 or 595 mm

// Six-Thruster Configuration (6 x Blue Robotics T200, 3 CW + 3 CCW)
T200_DUCT_OD    = 100.0;
T200_DUCT_ID    = 82.0;
T200_LENGTH     = 113.0;
T200_M3_PITCH   = 19.05;
R_THR_HORIZ     = 172.0;  // M1-M4 @ 45 deg -> 16.69 mm true 3D water gap
R_THR_VERT      = 145.0;  // M5-M6 vertical -> 15.00 mm water gap
Z_THR_FWD       = 235.0;  // Note: bolt pad overlaps cap flg; blind inserts req!
Z_THR_MID       = 447.5;
Z_THR_AFT       = 660.0;

// True SUB_FRAME_VECTORED X-pattern yaw angles (M1||M4, M2||M3)
ANG_M1_FWD_STBD =  45.0;  // CCW*
ANG_M2_FWD_PORT = -45.0;  // CW*
ANG_M3_AFT_STBD = -45.0;  // CW*  (FIXED vs R3.1!)
ANG_M4_AFT_PORT =  45.0;  // CCW* (FIXED vs R3.1!)

// SATCOM Mast & Resized GRP Radome (Topology B)
MAST_TUBE_OD = 25.0;
MAST_TUBE_L  = 320.0;
RADOME_ID    = 70.0;
RADOME_WALL  = 7.0;
RADOME_OD    = RADOME_ID + 2.0 * RADOME_WALL; // 84.0 mm
RADOME_H     = 85.0;
Z_MAST       = 630.0;
