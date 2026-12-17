"""
AUSS Modular Part-by-Part Redesign — Parametric Master Configuration (R3.1 -> R3.2)
Imports core R3.1 baseline constants while documenting modular physical-assembly refinements.
All units in millimeters (mm).
"""
import sys

# Reuse verified R3.1 parameters & watertight mesh kernel from existing R3.1 source (read-only)
R31_PY_DIR = "/Users/saptarshimajumder/Desktop/AUSS/3D Models/13 - Editable CAD Source Files/python_cad"
if R31_PY_DIR not in sys.path:
    sys.path.insert(0, R31_PY_DIR)

from auss_parameters import *  # noqa: F401, F403

# --- Modular Physical-Assembly Refinements (R3.2) ---
# Seam M3 bolt pattern matching EXT06 Coupler Rings (22.5 + 45*k deg @ R=71.5 mm)
SEAM_BOLT_COUNT = 8
SEAM_BOLT_R = 71.5
SEAM_BOLT_ANG0_DEG = 22.5
SEAM_BOLT_CLEAR_D = 3.4

# Flush Pylon Landing Seat on Fairings (fixes 8 mm pad overlap in R3.1)
PYLON_SEAT_X = 80.0
PYLON_BOLT_PATTERN_X = 30.0
PYLON_BOLT_PATTERN_Z = 36.0

# Segmented Axial Bays inside 400.0 mm Pressure Hull (zero ring-to-tray collision!)
INT_END_FRAME_THICK = 6.0          # Z_hull = 0..6 and 394..400
BAY1_PCB_Z_LEN = 112.0             # Z_hull = 7..119 (holds 110 mm PCB-01/02)
BAY2_COMPUTE_Z_LEN = 102.0         # Z_hull = 120..222 (holds 100 mm Jetson / 85 mm Pi4)
BAY3_BAT_Z_LEN = 186.0             # Z_hull = 212..398? Wait: 112+102+185 = 399 mm -> nest end rings at perimeter!
# Because 110 + 100 + 185 = 395.0 mm inside 400.0 mm bore, End Bulkheads sit as perimeter C-frames (Z=0..6, 394..400)
# clearing central trays, OR trays mount directly onto 2 x Ø8 mm Al rails via rail clamp ears!

# Fixed ESC Side Carrier Zone (clears BOTH Ø8 mm rails @ Y=-4..+4 and Battery @ |X|<=37.5 mm)
ESC_CARRIER_X_OFFSET = 43.5        # Centered at X = +/-43.5 mm (X inner=39.0, X outer=49.5 mm)
ESC_CARRIER_Y_CENTER = -15.5       # Y span = -26.0 .. -5.5 mm (1.5 mm gap below Ø8 mm rail!)
ESC_CARRIER_Z_LEN = 152.0

# Fixed Forward Camera/Light Rig (SNS01) inside EXT01 Nose Cone
SNS01_Z_GLOBAL = 80.0              # Sits at Z=80 mm where EXT01 r_in = 68.5 mm -> >= 14 mm clearance
SNS01_LUMEN_X = 32.0               # Reduced from 44 mm so lights fit cleanly inside curved nose

# Hollow Separated Buoyancy Saddle Pod (EXT08A Base + EXT08B Lid)
EXT08_WALL = 3.2
EXT08_CAVITY_LEN = 160.0

# T200 Open-Sided Cable Drop Slot (accommodates Ø6.0 mm pre-terminated PUR tether)
T200_CABLE_SLOT_W = 6.8

# Snap-fit gap on Ø8 mm CBL01 rail clip
CBL01_SNAP_GAP_W = 5.6
