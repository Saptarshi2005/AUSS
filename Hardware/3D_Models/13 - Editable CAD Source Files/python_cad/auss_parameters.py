"""
AUSS — Master Parametric Engineering Configuration (Revision R3.1)
Controlling Sources:
  - AUSS-MERH-001 Rev 8.0 (01 Nov 2026)
  - AUSS-BOM-002 Rev B (02 Nov 2026)
  - AUSS-PCB-PKG-001 Rev A (17 Nov 2026)
  - Pre-Fabrication Audit Register (ISS-PRE-01 to ISS-PRE-10, 30 Nov 2026)

All linear dimensions in millimetres (mm); angles in degrees.
Vehicle Body Frame Convention:
  - X: Lateral (+Starboard / Right, -Port / Left)
  - Y: Vertical (+Up / Dorsal, -Down / Ventral)
  - Z: Longitudinal (+Aft from Nose Apex Z=0 to Tail Z=900 mm)
"""

# ---------------------------------------------------------------------------
# 1. 3D PRINTER BUILD ENVELOPE CONSTRAINTS
# ---------------------------------------------------------------------------
# Reference Progress Report P19 / R3 docs: 300 x 300 x 300 mm
# Local QIDI Print definitions: X-MAX (300 x 250 x 300 mm), X-MAX 3 (325 x 325 x 315 mm)
# March 2026 .3mf project profile: 250 x 220 mm bed
# Engineering Target: Design every printable part <= 215 mm max dimension where feasible
# so all parts fit 250x220, 300x250 (X-MAX), and 300x300x300 mm envelopes!
PRINTER_REF_X = 300.0
PRINTER_REF_Y = 300.0
PRINTER_REF_Z = 300.0
PRINTER_CONSERVATIVE_X = 250.0
PRINTER_CONSERVATIVE_Y = 220.0
PRINTER_CONSERVATIVE_Z = 250.0
PRINTER_STATUS = "PROVISIONAL — Exact AICTE IDEA Lab JISCE printer model/nozzle to be confirmed"

# ---------------------------------------------------------------------------
# 2. EXTERNAL FLOODED FAIRING BASELINE (NON-PRESSURE-BEARING)
# ---------------------------------------------------------------------------
TOTAL_VEHICLE_LENGTH = 900.0
FAIRING_OD = 160.0
FAIRING_WALL = 4.0
FAIRING_ID = FAIRING_OD - 2.0 * FAIRING_WALL  # 152.0 mm

# Modular longitudinal segments (Sum = 900.0 mm)
LEN_NOSE = 140.0       # Z: 0 .. 140
LEN_FWD_BODY = 205.0   # Z: 140 .. 345
LEN_MID_BODY = 205.0   # Z: 345 .. 550
LEN_AFT_BODY = 205.0   # Z: 550 .. 755
LEN_TAIL = 145.0       # Z: 755 .. 900
assert abs((LEN_NOSE + LEN_FWD_BODY + LEN_MID_BODY + LEN_AFT_BODY + LEN_TAIL) - TOTAL_VEHICLE_LENGTH) < 1e-6

# Fairing axial start positions
Z_NOSE_START = 0.0
Z_FWD_START = LEN_NOSE                               # 140.0
Z_MID_START = Z_FWD_START + LEN_FWD_BODY             # 345.0
Z_AFT_START = Z_MID_START + LEN_MID_BODY             # 550.0
Z_TAIL_START = Z_AFT_START + LEN_AFT_BODY            # 755.0

# Stepped interlocking flange parameters
INTERLOCK_DEPTH = 10.0
INTERLOCK_CLEARANCE_DIAM = 0.20   # 0.10 mm radial clearance
INTERLOCK_STEP_RAD = 2.0          # Half wall thickness step
FAIRING_SCREW_HOLE_D = 3.2        # M3 button head clearance
FAIRING_INSERT_BORE_D = 4.0       # M3 x 5.7 brass heat-set insert pilot hole

# ---------------------------------------------------------------------------
# 3. INTERNAL PRESSURE HULL (NON-PRINTABLE CNC 6061-T6, ISS-PRE-01/02 FIXED)
# ---------------------------------------------------------------------------
PRESS_HULL_OD = 130.0
PRESS_HULL_ID = 120.00
PRESS_HULL_WALL = 5.0
PRESS_HULL_INT_LEN = 400.0        # Clear internal length between end-cap plug inner faces
# Corrected End-Caps (ISS-PRE-01 & ISS-PRE-02):
ENDCAP_FLANGE_OD = 150.0          # Corrected from 136.0 mm -> 150.0 mm (fits 152.0 mm fairing ID)
ENDCAP_FLANGE_THICK = 10.0
ENDCAP_PLUG_OD = 119.90           # 0.10 mm diametral clearance inside 120.00 mm bore
ENDCAP_PLUG_LEN = 22.0
ORING_GROOVE_W = 4.75             # AS568-246 (CS 3.53 mm)
ORING_GROOVE_D = 2.83             # Groove root = 114.24 mm
TIEROD_PCD = 140.0                # Corrected from 131.0 mm -> 140.0 mm (R=70.0 clears OD=130 R=65.0)
TIEROD_HOLE_D = 6.6               # M6 316L rod + clearance
TIEROD_CHANNEL_D = 9.5            # Clearance channel inside fairing bore wall
PRESS_HULL_Z_INT_START = 250.0    # Centered around Z=450 mm (250..650 mm inside Mid/Fwd/Aft body)
PRESS_HULL_Z_INT_END = PRESS_HULL_Z_INT_START + PRESS_HULL_INT_LEN  # 650.0 mm

# ---------------------------------------------------------------------------
# 4. PROPULSION: 6 x BLUE ROBOTICS T200 (ISS-PRE-03 FIXED)
# ---------------------------------------------------------------------------
T200_DUCT_OD = 100.0
T200_DUCT_ID = 82.0
T200_LENGTH = 113.0
T200_MOUNT_PITCH = 19.05          # 4 x M3 square bolt pattern (0.75 in)
T200_MOUNT_HOLE_D = 3.3           # M3 clearance
T200_INSERT_BORE_D = 4.0          # M3 brass heat-set insert pilot
T200_SHAFT_RELIEF_D = 16.0
VECTORED_ANGLE_DEG = 45.0
# Corrected radial standoff (ISS-PRE-03 + 45-deg T200 axial overhang fix):
# For a 113 mm long, 100 mm OD T200 tilted 45 deg, inner corner reaches R_center - 75.31 mm.
# To guarantee >= 15.0 mm inflow clearance off R=80.0 mm fairing: R_horiz >= 80 + 15 + 75.31 = 170.31 mm -> 172.0 mm!
# Vertical thrusters (M5/M6) are un-canted radially -> R_vert = 145.0 mm (145 - 50 = 95 mm -> 15.0 mm gap).
VECTORED_RADIUS = 172.0           # Horizontal M1-M4 standoff (16.7 mm water gap)
VECTORED_RADIUS_VERT = 145.0      # Vertical M5-M6 standoff (15.0 mm water gap)
T200_FWD_Z_LOCAL = 95.0           # Axial center on Forward Body (global Z = 235 mm)
T200_MID_Z_LOCAL = 102.5          # Axial center on Mid Body (global Z = 447.5 mm)
T200_AFT_Z_LOCAL = 110.0          # Axial center on Aft Body (global Z = 660 mm)

# ---------------------------------------------------------------------------
# 5. INTERNAL SLIDING RACK & CUSTOM PCBs (VERIFIED FROM KICAD REV A)
# ---------------------------------------------------------------------------
RACK_OD = 117.0                   # 1.5 mm radial clearance inside 120.00 mm bore
RACK_CLEAR_RADIUS = 58.5
RACK_RAIL_X = 52.0                # 2 x 8 mm Al rack rails at X = +/-52.0 mm, Y = 0.0 mm
RACK_RAIL_D = 8.0
RACK_RAIL_BORE_D = 8.2

# PCB-01 EPDB (Board_01_EPDB/Native_CAD/AUSS_PCB01_EPDB.kicad_pcb)
PCB01_W = 95.0
PCB01_L = 110.0
PCB01_THICK = 1.6
PCB01_CORNER_R = 2.0
PCB01_HOLES = [(5.0, 5.0), (90.0, 5.0), (5.0, 105.0), (90.0, 105.0)]  # 85 x 100 mm pitch
PCB01_MAX_COMP_H = 10.5           # XAL1010 / C101 / XT60PW-M

# PCB-02 CIB (Board_02_CIB/Native_CAD/AUSS_PCB02_CIB.kicad_pcb)
PCB02_W = 95.0
PCB02_L = 110.0
PCB02_THICK = 1.6
PCB02_CORNER_R = 2.0
PCB02_HOLES = [(5.0, 5.0), (90.0, 5.0), (5.0, 105.0), (90.0, 105.0)]  # 85 x 100 mm pitch
PCB02_MAX_COMP_H = 15.0           # Teensy 4.1 on socket (~8.5 mm socket + module)

# PCB-03 VBED (Board_03_VBED/Native_CAD/AUSS_PCB03_VBED.kicad_pcb)
PCB03_W = 60.0
PCB03_L = 80.0
PCB03_THICK = 1.6
PCB03_CORNER_R = 2.0
PCB03_HOLES = [(5.0, 5.0), (55.0, 5.0), (5.0, 75.0), (55.0, 75.0)]   # 50 x 70 mm pitch
PCB03_MAX_COMP_H = 10.5

# Commercial Boards inside Pressure Hull (from Handbook Rev 8.0 & BOM Rev B)
JETSON_W = 79.0                   # Rotated 79 mm across X, 100 mm along Z
JETSON_L = 100.0
JETSON_H = 32.0
JETSON_HOLE_X = 58.0              # Provisional slotted mounting pitch (verify on P3768 carrier)
JETSON_HOLE_Z = 86.0

RPI4_W = 56.0
RPI4_L = 85.0
RPI4_H = 20.0
RPI4_HOLE_X = 49.0                # Official Raspberry Pi 4 M2.5 pattern: 58 x 49 mm
RPI4_HOLE_Z = 58.0

PIXHAWK_W = 44.0
PIXHAWK_L = 85.0
PIXHAWK_H = 19.0
PIXHAWK_MOUNT_X = 34.0            # Anti-vibration damper grommet spacing (provisional)
PIXHAWK_MOUNT_Z = 76.0

FATHOMX_W = 36.0
FATHOMX_L = 58.0
FATHOMX_H = 14.0

GBE_SWITCH_W = 75.0               # B-30 de-cased <= 100 mm (provisional)
GBE_SWITCH_L = 85.0
GBE_SWITCH_H = 16.0

BNO085_W = 25.0                   # MH-EVR-27 breakout TBD (provisional)
BNO085_L = 20.0
BNO085_H = 6.0

ESC_BASIC_W = 20.0
ESC_BASIC_L = 40.0
ESC_BASIC_H = 10.0

# ---------------------------------------------------------------------------
# 6. BATTERY PACK (PROVISIONAL — ISS-PRE-07 & MH-EVR-07)
# ---------------------------------------------------------------------------
BATT_PACK_L = 185.0               # Candidate 4S10P Samsung INR18650-35E
BATT_PACK_W = 75.0
BATT_PACK_H = 68.0
BATT_POCKET_W = 78.5              # Corrected from 76.0 -> 78.5 mm (ISS-PRE-07 + 1 mm EVA liner)
BATT_POCKET_L = 188.0
BATT_CRADLE_Y_FLOOR = -41.0       # Corrected so corners stay inside R=58.5 mm bore!

# ---------------------------------------------------------------------------
# 7. SENSORS & SATCOM MAST / RADOME (MH-EVR-17 & ISS-PRE-06 FIXED)
# ---------------------------------------------------------------------------
CAM_VIEWPORT_D = 55.0             # Forward optical dome / exploreHD 3.0 ring (provisional ISS-PRE-08)
LUMEN_BODY_D = 20.5               # Blue Robotics Lumen R2 (OD ~20 mm, 45 mm L)
PING2_BODY_D = 44.5               # Blue Robotics Ping2 (OD 44 mm, 55 mm L, 25 deg cone)
BAR30_THREAD_D = 10.5             # M10 x 1.5 port clearance
PMW3901_PORT_SIZE = 32.0          # Flat acrylic viewport pocket (B-24 experimental)

MAST_TUBE_OD = 25.0               # A-23 Al 6061 tube (~25 mm OD x 320 mm, ISS-PRE-06)
MAST_TUBE_LEN = 320.0
# Resized GRP Radome per MH-EVR-17 (RockBLOCK 9603 = 45x45x15.5 mm, diag 63.6 mm):
RADOME_ID = 70.0                  # Resized from 45 mm -> 70 mm ID
RADOME_WALL = 7.0                 # >= 6.0 mm GRP buckling wall
RADOME_OD = RADOME_ID + 2.0 * RADOME_WALL  # 84.0 mm
RADOME_H = 85.0
ROCKBLOCK_W = 45.0
ROCKBLOCK_L = 45.0
ROCKBLOCK_H = 15.5
GNSS_PATCH_SIZE = 25.0

# ---------------------------------------------------------------------------
# 8. PRINTABLE TOLERANCES & MATERIAL DENSITIES
# ---------------------------------------------------------------------------
TOL_SLIDING_FIT = 0.20            # Radial / diametral clearance for modular joints
TOL_CLEARANCE_HOLE = 0.25         # Fastener clearance addition
DENSITY_ASA = 1.07e-3             # g / mm^3
DENSITY_PETG = 1.27e-3            # g / mm^3
DENSITY_PETG_CF = 1.30e-3         # g / mm^3
DENSITY_PA_CF = 1.15e-3           # g / mm^3
DENSITY_PLA = 1.24e-3             # g / mm^3 (mockups/coupons only)
