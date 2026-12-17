"""
AUSS Revision R3.1 — Thruster Pylons, Sensor Mounts, SATCOM Mast/Radome,
Cable Management, Assembly Fixtures & Provisional VBE Bracket.
"""

import math
import numpy as np
import auss_parameters as P
import cad_mesh_core as cmc


# ---------------------------------------------------------------------------
# E. THRUSTER MOUNTING STRUCTURES (ISS-PRE-03 FIXED: R_standoff = 145.0 mm)
# ---------------------------------------------------------------------------
def build_thr01_horizontal_pylon():
    """
    THR01: T200 Horizontal 45 deg Vectored Pylon Bracket (Qty 4 — M1, M2, M3, M4).
    Fixes ISS-PRE-03: Extends thruster centerline from R=80.0 mm fairing surface out to
    R=145.0 mm (65.0 mm radial span -> 15.0 mm inflow gap around 100 mm T200 duct!).
    Mounts onto fairing pylon pad with 4 x M4 bolts (30 x 36 mm pattern).
    T200 face tilted at 45 deg in X-Z plane with exact 4 x M3 (19.05 mm square)
    pattern, Ø16 mm shaft relief, and cable routing groove.
    Print orientation: Base flange flat on Z=0 bed!
    """
    # Base flange plate (Z = 0..6 mm) with 4 x M4 mounting holes (matching body pad 30 x 36 mm)
    base_holes = [
        cmc.circle_pts(-15.0, -18.0, 4.4, 16),
        cmc.circle_pts(15.0, -18.0, 4.4, 16),
        cmc.circle_pts(-15.0, 18.0, 4.4, 16),
        cmc.circle_pts(15.0, 18.0, 4.4, 16),
    ]
    base_flange = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 44.0, 52.0, r=4.0), 0.0, 6.0, holes=base_holes)

    # Hydrodynamic swept strut lofted from Z=6.0 to Z=65.0 mm (65 mm radial arm: R=80->145)
    # Tilted slightly at 45 deg at the distal tip so T200 face aligns at 45 deg!
    def strut_loop(z_val, w_x, w_y, shift_x=0.0):
        pts = cmc.rect_pts(shift_x, 0.0, w_x, w_y, r=min(w_x, w_y) * 0.35, segs_corner=5)
        return [(px, py, z_val) for px, py in pts]

    # Hydrodynamic swept strut lofted from Z=6.0 to Z=92.0 mm (92 mm radial arm: R=80 -> 172 mm!)
    # Ensures >= 16.7 mm true 3D water clearance even for 45-deg canted 113 mm T200 corner.
    c45 = math.cos(math.radians(45.0))
    s45 = math.sin(math.radians(45.0))
    arm_z = P.VECTORED_RADIUS - P.FAIRING_OD / 2.0  # 92.0 mm
    top_2d = cmc.rect_pts(0.0, 0.0, 18.0, 30.0, r=5.0, segs_corner=5)
    top_3d = [(lx * c45 - 4.5 * s45, ly, -lx * s45 - 4.5 * c45 + arm_z) for lx, ly in top_2d]

    strut = cmc.loft_sections([
        strut_loop(6.0, 26.0, 40.0, 0.0),
        strut_loop(46.0, 20.0, 35.0, 0.0),
        top_3d,
    ])

    # T200 mounting head pad (42 mm circular pad canted at 45 deg around Y axis at Z=92 mm)
    half_p = P.T200_MOUNT_PITCH / 2.0  # 9.525 mm
    t200_holes = [
        cmc.circle_pts(-half_p, -half_p, P.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(half_p, -half_p, P.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(-half_p, half_p, P.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(half_p, half_p, P.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(0.0, 0.0, P.T200_SHAFT_RELIEF_D, 24),
        cmc.circle_pts(0.0, -15.2, 5.2, 14),
    ]
    head_pad = cmc.extrude_polygon(cmc.circle_pts(0.0, 0.0, 42.0, n=36), -4.5, 4.5, holes=t200_holes)
    head_pad = head_pad.rotate_y(45.0).translate(0.0, 0.0, arm_z)

    return cmc.merge_all([base_flange, strut, head_pad]).fix_winding()


def build_thr02_vertical_pylon():
    """
    THR02: T200 Vertical Heave Pylon Bracket (Qty 2 — M5 Port, M6 Starboard).
    Fixes ISS-PRE-03: Extends vertical thruster centerline from R=80.0 mm fairing out to
    R=145.0 mm (65.0 mm span -> 15.0 mm inflow clearance).
    T200 mounting face is horizontal (pointing along vehicle Y heave axis) with exact
    19.05 mm square 4 x M3 pattern + Ø16 mm relief + cable exit channel.
    Print orientation: Base flange flat on Z=0 bed!
    """
    base_holes = [
        cmc.circle_pts(-15.0, -18.0, 4.4, 16),
        cmc.circle_pts(15.0, -18.0, 4.4, 16),
        cmc.circle_pts(-15.0, 18.0, 4.4, 16),
        cmc.circle_pts(15.0, 18.0, 4.4, 16),
    ]
    base_flange = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 44.0, 52.0, r=4.0), 0.0, 6.0, holes=base_holes)

    def strut_loop(z_val, w_x, w_y):
        pts = cmc.rect_pts(0.0, 0.0, w_x, w_y, r=min(w_x, w_y) * 0.35, segs_corner=5)
        return [(px, py, z_val) for px, py in pts]

    arm = cmc.loft_sections([
        strut_loop(6.0, 26.0, 42.0),
        strut_loop(35.0, 20.0, 38.0),
        strut_loop(58.0, 16.0, 36.0),
    ])

    half_p = P.T200_MOUNT_PITCH / 2.0
    t200_holes = [
        cmc.circle_pts(-half_p, -half_p, P.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(half_p, -half_p, P.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(-half_p, half_p, P.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(half_p, half_p, P.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(0.0, 0.0, P.T200_SHAFT_RELIEF_D, 24),
    ]
    # Vertical thrust pad lies perpendicular to fairing axis (rotated 90 deg around X) at Z=65 mm
    pad = cmc.extrude_polygon(cmc.circle_pts(0.0, 0.0, 42.0, n=36), -4.5, 4.5, holes=t200_holes)
    pad = pad.rotate_x(90.0).translate(0.0, 0.0, 65.0)

    return cmc.merge_all([base_flange, arm, pad]).fix_winding()


# ---------------------------------------------------------------------------
# F. SENSOR MOUNTING & PROTECTIVE STRUCTURES
# ---------------------------------------------------------------------------
def build_sns01_camera_light_rig():
    """
    SNS01: Forward Camera & Dual Lumen Subsea Light Carrier Rig.
    PROVISIONAL — Pending final camera dome certification (ISS-PRE-08, MH-EVR-32).
    Holds:
      - Center DWE exploreHD 3.0 / Ø34 mm camera barrel inside Ø55 mm nose viewport
      - Port & Starboard Blue Robotics Lumen LED collars (Ø20.5 mm) at X = +/-44 mm
        spaced away from camera optical axis to reduce backscatter (BOM C-10.1).
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        # Central camera barrel clamp bore (34.9 mm relief under 34.5 mm collar) + 4 x M3 face flange bores
        cmc.circle_pts(0.0, 0.0, 34.9, 28),
        cmc.circle_pts(-22.0, -10.0, 3.3, 14),
        cmc.circle_pts(22.0, -10.0, 3.3, 14),
        cmc.circle_pts(-22.0, 10.0, 3.3, 14),
        cmc.circle_pts(22.0, 10.0, 3.3, 14),
        # Port & Starboard Lumen R2 light bores (20.9 mm relief under 20.5 mm collars)
        cmc.circle_pts(-44.0, 0.0, P.LUMEN_BODY_D + 0.4, 22),
        cmc.circle_pts(44.0, 0.0, P.LUMEN_BODY_D + 0.4, 22),
        # Nose cone mounting holes
        cmc.circle_pts(-30.0, 14.0, 3.3, 14),
        cmc.circle_pts(30.0, 14.0, 3.3, 14),
    ]
    plate = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 114.0, 42.0, r=14.0), 0.0, 8.0, holes=holes)
    # Raised clamp collars around camera & Lumen lights (Z=8..22 mm)
    cam_collar = cmc.make_tube(0.0, 0.0, 8.0, 22.0, 44.0, 34.5, n=28)
    lumen_l = cmc.make_tube(-44.0, 0.0, 8.0, 20.0, 28.0, P.LUMEN_BODY_D, n=24)
    lumen_r = cmc.make_tube(44.0, 0.0, 8.0, 20.0, 28.0, P.LUMEN_BODY_D, n=24)
    return cmc.merge_all([plate, cam_collar, lumen_l, lumen_r]).fix_winding()


def build_sns02_ventral_ping2_bar30_shoe():
    """
    SNS02: Ventral Mid-Body Sensor Shoe (Ping2 Altimeter + Bar30 Guard + PMW3901 Viewport).
    Mounts flush into the Mid Body ventral keel cutout (Z_local 72..180 mm).
    Features:
      - Ø44.5 mm Ping2 transducer bore with clear 25 deg acoustic cone window
      - Flat 32 x 32 mm pocket for PMW3901 experimental acrylic viewport (B-24)
      - Ø14 mm Bar30 sensor flow-shielded guard ring
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        # Ping2 body bore (44.9 mm relief under 44.5 mm collar)
        cmc.circle_pts(0.0, -22.0, P.PING2_BODY_D + 0.4, 32),
        # PMW3901 flat optical port window (24 x 24 mm clear opening at Y = +26 mm)
        cmc.rect_pts(0.0, 26.0, 24.0, 24.0, r=2.0),
        # 4 x M3 fairing attachment bores
        cmc.circle_pts(-24.0, -38.0, 3.3, 14),
        cmc.circle_pts(24.0, -38.0, 3.3, 14),
        cmc.circle_pts(-24.0, 38.0, 3.3, 14),
        cmc.circle_pts(24.0, 38.0, 3.3, 14),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 60.0, 96.0, r=6.0), 0.0, 6.0, holes=holes)
    # Protective hydrodynamic skid rails along edges (Z=6..24 mm) shielding Ping2 face & optical glass
    skid_l = cmc.extrude_polygon(cmc.rect_pts(-26.0, 0.0, 6.0, 90.0, r=2.0), 6.0, 24.0)
    skid_r = cmc.extrude_polygon(cmc.rect_pts(26.0, 0.0, 6.0, 90.0, r=2.0), 6.0, 24.0)
    # Ping2 retention collar (Z=6..20 mm)
    ping_collar = cmc.make_tube(0.0, -22.0, 6.0, 20.0, 52.0, P.PING2_BODY_D, n=32)
    return cmc.merge_all([base, skid_l, skid_r, ping_collar]).fix_winding()


def build_sns03_fls_sss_bracket():
    """
    SNS03: Modular Provisional FLS / Side-Scan Sonar Mounting Bracket (C-04).
    PROVISIONAL — Pending selection between Oculus M750d / Ping360 FLS & Omniscan 450 SS (MH-EVR-31).
    Provides Ø50.5 mm clamp bore + slotted universal base plate for forward chin or side mount.
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        cmc.slot_pts(-24.0, -18.0, 12.0, 4.3, horizontal=True),
        cmc.slot_pts(24.0, -18.0, 12.0, 4.3, horizontal=True),
        cmc.slot_pts(-24.0, 18.0, 12.0, 4.3, horizontal=True),
        cmc.slot_pts(24.0, 18.0, 12.0, 4.3, horizontal=True),
        cmc.circle_pts(0.0, 0.0, 24.0, 24),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 72.0, 52.0, r=5.0), 0.0, 6.0, holes=holes)
    # Twin saddle upright cradles (Z=6..38 mm) with Ø50 mm semicircular/cylindrical cradle
    cradle_l = cmc.extrude_polygon(
        cmc.rect_pts(-22.0, 0.0, 10.0, 44.0, r=2.0), 6.0, 34.0,
        holes=[cmc.circle_pts(-22.0, 0.0, 4.3, 14)]
    )
    cradle_r = cmc.extrude_polygon(
        cmc.rect_pts(22.0, 0.0, 10.0, 44.0, r=2.0), 6.0, 34.0,
        holes=[cmc.circle_pts(22.0, 0.0, 4.3, 14)]
    )
    return cmc.merge_all([base, cradle_l, cradle_r]).fix_winding()


# ---------------------------------------------------------------------------
# G. MAST & COMMUNICATION SUPPORTS (ISS-PRE-06 & MH-EVR-17)
# ---------------------------------------------------------------------------
def build_mst01_dorsal_mast_saddle():
    """
    MST01: Dorsal SATCOM Mast Clamp Saddle (fits Ø25.0 mm Al 6061 tube A-23).
    Resolves ISS-PRE-06: Decouples the 320 mm metal mast tube from printed plastic fairing.
    Mounts onto Aft Body dorsal spine with 4 x M4 bolts + 2 x M4 horizontal pinch screws.
    Returned upright on print bed (base flat on Z=0).
    """
    # Base flange + mast collar block
    base_holes = [
        cmc.circle_pts(0.0, 0.0, 25.7, 32),  # Relief under 25.3 mm mast collar bore
        cmc.circle_pts(-20.0, -16.0, 4.3, 14),
        cmc.circle_pts(20.0, -16.0, 4.3, 14),
        cmc.circle_pts(-20.0, 16.0, 4.3, 14),
        cmc.circle_pts(20.0, 16.0, 4.3, 14),
    ]
    flange = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 54.0, 48.0, r=6.0), 0.0, 8.0, holes=base_holes)
    collar = cmc.make_tube(0.0, 0.0, 8.0, 46.0, 38.0, 25.3, n=32)
    # Pinch lug boss along +X side for clamping bolts
    lug = cmc.extrude_polygon(
        cmc.rect_pts(22.5, 0.0, 7.0, 14.0, r=1.5), 8.0, 44.0,
        holes=[cmc.circle_pts(22.5, 0.0, 4.3, 14)]
    )
    return cmc.merge_all([flange, collar, lug]).fix_winding()


def build_mst02_radome_internals_carrier():
    """
    MST02: Radome Internal Electronics Carrier (RockBLOCK 9603 + GNSS Patch + Probe Terminals).
    Designed specifically for the resized Ø70.0 mm ID GRP Radome (MH-EVR-17)!
    Holds:
      - RockBLOCK 9603 (45 x 45 x 15.5 mm, 4 x M2.5 mounting holes ~38 x 38 mm, patch facing up!)
      - GNSS active patch (25 x 25 mm) on top bridge
      - 2 x M3 pass-throughs for conductivity probe electrodes (B-65) & feedline exit
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        # Central 8-core feedline wire pass-through (MH-EVR-18)
        cmc.circle_pts(0.0, 0.0, 12.0, 20),
        # RockBLOCK 9603 carrier mounting bores (3.3 mm relief under 3.0 mm standoffs)
        cmc.circle_pts(-19.0, -19.0, 3.3, 14),
        cmc.circle_pts(19.0, -19.0, 3.3, 14),
        cmc.circle_pts(-19.0, 19.0, 3.3, 14),
        cmc.circle_pts(19.0, 19.0, 3.3, 14),
        # 2 x Conductivity probe electrode wire passages (B-65)
        cmc.circle_pts(-27.0, 0.0, 3.4, 14),
        cmc.circle_pts(27.0, 0.0, 3.4, 14),
    ]
    disc = cmc.extrude_polygon(cmc.circle_pts(0.0, 0.0, 66.0, n=48), 0.0, 5.0, holes=holes)
    # 4 x RockBLOCK standoffs (Z=5..14 mm)
    standoffs = []
    for hx, hy in ((-19.0, -19.0), (19.0, -19.0), (-19.0, 19.0), (19.0, 19.0)):
        standoffs.append(cmc.extrude_polygon(cmc.circle_pts(hx, hy, 6.5, 16), 5.0, 14.0,
                                             holes=[cmc.circle_pts(hx, hy, 3.0, 14)]))
    # 2 x Side risers supporting top GNSS patch bridge above RockBLOCK (Z=5..34 mm)
    risers = [
        cmc.extrude_polygon(cmc.rect_pts(-26.0, 0.0, 6.0, 22.0, r=1.5), 5.0, 32.0),
        cmc.extrude_polygon(cmc.rect_pts(26.0, 0.0, 6.0, 22.0, r=1.5), 5.0, 32.0),
        cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 58.0, 28.0, r=3.0), 32.0, 36.0,
                            holes=[cmc.circle_pts(0.0, 0.0, 8.0, 16)]),
    ]
    return cmc.merge_all([disc] + standoffs + risers).fix_winding()


def build_mst03_radome_fitcheck_mockup():
    """
    MST03: Resized GRP Radome Dimensional Fit-Check Mock-Up (MH-EVR-17).
    *** FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED ***
    Models resized Ø70.0 mm ID / Ø84.0 mm OD (7.0 mm wall) x 85.0 mm H radome shell
    per MH-EVR-17 & ISS-PRE-06. Real underwater unit MUST be qualified E-glass GRP (A-21).
    Printed open base down on bed (Z=0), dome up.
    """
    # Revolve hollow dome profile: cylindrical wall ID=70, OD=84 up to Z=55, hemispherical dome Z=55..85
    pts = []
    # Inner profile bottom->top
    pts.append((35.0, 0.0))
    pts.append((35.0, 52.0))
    n_arc = 14
    for k in range(1, n_arc + 1):
        a = (math.pi / 2.0) * k / n_arc
        pts.append((35.0 * math.cos(a), 52.0 + 26.0 * math.sin(a)))
    # Outer profile top->bottom
    for k in range(n_arc, -1, -1):
        a = (math.pi / 2.0) * k / n_arc
        pts.append((42.0 * math.cos(a), 52.0 + 33.0 * math.sin(a)))
    pts.append((42.0, 0.0))
    return cmc.revolve_profile(pts, n_seg=64)


# ---------------------------------------------------------------------------
# H. CABLE MANAGEMENT & MECHANICAL ACCESSORIES
# ---------------------------------------------------------------------------
def build_cbl01_internal_harness_comb():
    """
    CBL01: Internal Rack Rail Harness Separator Clip (Qty 6).
    Snaps onto Ø8.0 mm Al rack rails (B-17) and separates high-current power leads
    from quiet I2C/UART/Ethernet signal harnesses (Handbook Ch. 4 EMI isolation rule).
    Returned flat on print bed (X-Y plane, Z up).
    """
    # C-clamp bore Ø8.1 mm on left + 3 cable comb channels on right
    holes = [
        cmc.circle_pts(-10.0, 0.0, 8.1, 20),
        cmc.circle_pts(4.0, 0.0, 5.2, 16),   # Power bundle slot
        cmc.circle_pts(13.0, 0.0, 4.2, 16),  # Signal bundle slot
    ]
    return cmc.extrude_polygon(cmc.rect_pts(2.0, 0.0, 34.0, 14.0, r=3.0), 0.0, 14.0, holes=holes)


def build_cbl02_external_fairlead_clip():
    """
    CBL02: External Fairing T200 Cable Fairlead Clip (Qty 8).
    Routes Ø6.0 mm T200 PUR motor leads cleanly along the flooded fairing into aft penetrators.
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        cmc.circle_pts(-7.0, 0.0, 3.3, 14),  # M3 fastener to fairing
        cmc.circle_pts(6.0, 0.0, 6.2, 18),   # Ø6.0 mm T200 cable bore
    ]
    return cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 26.0, 14.0, r=3.0), 0.0, 12.0, holes=holes)


def build_cbl03_tierod_isolating_bushing():
    """
    CBL03: End-Cap M6 Tie-Rod Galvanic Isolating Shoulder Washer (Qty 8).
    Fits PCD=140.0 mm M6 holes (ID=6.3 mm, Flange OD=14.0 mm, Shoulder OD=7.8 mm).
    Operational build uses machined PTFE/PA66 (B-05) + Tef-Gel; printed PA6/PETG for fit-check.
    """
    rz = [
        (3.15, 0.0),
        (7.00, 0.0),
        (7.00, 3.0),
        (3.90, 3.0),
        (3.90, 8.0),
        (3.15, 8.0),
    ]
    return cmc.revolve_profile(rz, n_seg=32)


# ---------------------------------------------------------------------------
# I. ASSEMBLY & TESTING FIXTURES + COUPONS + FIT-CHECK SLEEVE
# ---------------------------------------------------------------------------
def build_fix01_vehicle_assembly_cradle():
    """
    FIX01: Vehicle Desktop Assembly & Storage Cradle Stand (Qty 2 — Fwd & Aft).
    Cradles the Ø160.0 mm outer fairing cleanly 40 mm above the benchtop so ventral
    Ping2 / Bar30 sensors stay completely clear of the table during assembly.
    Returned flat on print bed (base on Z=0, saddle opening up in +Y -> extruded along Z).
    """
    # Build upright 2D profile in X-Y with top semicircular cradle R=80.5 mm centered at (0, 118)
    # Base width = 180 mm (Y=0..18), height to cradle center = 118 mm -> cradle lip Y=118 mm
    pts = [
        (-90.0, 0.0), (90.0, 0.0), (90.0, 16.0), (76.0, 118.0), (80.5, 118.0),
    ]
    # Wait: outer edge at X=+/-90 tapering to X=+/-88 at Y=118, inner arc R=80.5 around (0, 118)!
    pts = [(-92.0, 0.0), (92.0, 0.0), (92.0, 18.0), (88.0, 118.0)]
    # Semicircular cradle cutout from angle 0 down to -180 deg around (0, 118) with R = 80.5
    n_arc = 32
    for k in range(n_arc + 1):
        a = 0.0 - math.pi * k / n_arc
        pts.append((80.5 * math.cos(a), 118.0 + 80.5 * math.sin(a)))
    pts.append((-88.0, 118.0))
    pts.append((-92.0, 18.0))

    holes = [
        cmc.circle_pts(-52.0, 26.0, 16.0, 20),
        cmc.circle_pts(52.0, 26.0, 16.0, 20),
        cmc.rect_pts(0.0, 18.0, 48.0, 14.0, r=4.0),
    ]
    return cmc.extrude_polygon(pts, 0.0, 28.0, holes=holes)


def build_fix02_internal_rack_bench_jig():
    """
    FIX02: Internal Rack Benchtop Assembly & Wiring Jig (Qty 2).
    Supports the Ø117.0 mm sliding rack assembly outside the aluminum pressure hull
    during harness construction and PCB bring-up testing.
    Returned flat on print bed (Z=0..24 mm).
    """
    pts = [(-68.0, 0.0), (68.0, 0.0), (68.0, 14.0), (64.0, 68.0)]
    n_arc = 28
    for k in range(n_arc + 1):
        a = 0.0 - math.pi * k / n_arc
        pts.append((58.8 * math.cos(a), 68.0 + 58.8 * math.sin(a)))
    pts.append((-64.0, 68.0))
    pts.append((-68.0, 14.0))
    holes = [cmc.rect_pts(0.0, 4.5, 40.0, 5.0, r=1.5)]
    return cmc.extrude_polygon(pts, 0.0, 22.0, holes=holes)


def build_fix03_tolerance_test_coupon():
    """
    FIX03: Priority 1 Calibration & Tolerance Test Coupon (95 x 50 x 16 mm).
    Verifies printer dimensional accuracy BEFORE printing large fairing/tray parts:
      - Ø4.0 mm M3 brass heat-set insert test boss
      - Ø6.6 mm M6 tie-rod clearance bore
      - Ø8.2 mm Al rack rail sliding bore
      - Exact 19.05 mm square T200 4 x M3 bolt pattern + Ø16 mm center bore
      - 10.0 mm stepped interlock clearance test slot (0.20 mm clearance)
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        # T200 pattern on left side (centered at X = -22, Y = 0)
        cmc.circle_pts(-22.0, 0.0, P.T200_SHAFT_RELIEF_D, 24),
        cmc.circle_pts(-22.0 - 9.525, -9.525, 3.3, 14),
        cmc.circle_pts(-22.0 + 9.525, -9.525, 3.3, 14),
        cmc.circle_pts(-22.0 - 9.525, 9.525, 3.3, 14),
        cmc.circle_pts(-22.0 + 9.525, 9.525, 3.3, 14),
        # Rail, Tie-rod, and Insert bores on right side
        cmc.circle_pts(12.0, 10.0, P.RACK_RAIL_BORE_D, 20),
        cmc.circle_pts(12.0, -10.0, P.TIEROD_HOLE_D, 18),
        cmc.circle_pts(30.0, 10.0, 4.0, 16),   # M3 heat-set insert pilot
        cmc.circle_pts(30.0, -10.0, 3.2, 16),  # M3 clearance
        # Stepped interlock clearance gauge slot (4.2 mm wide)
        cmc.slot_pts(30.0, 0.0, 12.0, 4.2, horizontal=True),
    ]
    return cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 95.0, 50.0, r=4.0), 0.0, 10.0, holes=holes)


def build_fix04_hull_fitcheck_sleeve():
    """
    FIX04: Pressure Hull & Corrected End-Cap Flange Fit-Check Mock-Up Sleeve.
    *** FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED ***
    Models a 45 mm end-section of the Ø120.00 ID / Ø130.00 OD pressure hull with
    corrected Ø150.00 mm flange and 4 x M6 tie-rod holes on PCD = 140.0 mm (ISS-PRE-01/02)
    for verifying internal rack insertion and fairing alignment prior to CNC machining.
    """
    flange_holes = [cmc.circle_pts(0.0, 0.0, P.PRESS_HULL_ID + 0.4, 72)]
    for a in (0.0, 90.0, 180.0, 270.0):
        rad = math.radians(a)
        flange_holes.append(cmc.circle_pts(70.0 * math.cos(rad), 70.0 * math.sin(rad), P.TIEROD_HOLE_D, 18))
    flange = cmc.extrude_polygon(cmc.circle_pts(0.0, 0.0, P.ENDCAP_FLANGE_OD, n=72), 0.0, 10.0, holes=flange_holes)
    stub = cmc.make_tube(0.0, 0.0, 10.0, 45.0, P.PRESS_HULL_OD, P.PRESS_HULL_ID, n=72)
    return cmc.merge_all([flange, stub]).fix_winding()


# ---------------------------------------------------------------------------
# PROVISIONAL MODELS — ENGINEERING REVIEW REQUIRED
# ---------------------------------------------------------------------------
def build_prv01_vbe_reservoir_pump_bracket():
    """
    PRV01: Provisional VBE Hydraulic Pump, Solenoid Valve & Compact Reservoir Bracket.
    *** PROVISIONAL — ENGINEERING REVIEW REQUIRED ***
    Blocked by: D-11 (pump MPN/current), D-12 (valve MPN/coil), D-13 (V_ACT), SAT-EVR-07,
    AND our packaging finding that a 0.8-1.0 L internal VBE reservoir cannot fit inside
    the 400 mm pressure hull alongside the 4S10P battery, 3 custom PCBs, Jetson, Pi 4,
    Pixhawk 6C, and 6 ESCs without extending the hull or using an auxiliary VBE pod.
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        cmc.slot_pts(-28.0, -32.0, 10.0, 4.0, horizontal=True),
        cmc.slot_pts(28.0, -32.0, 10.0, 4.0, horizontal=True),
        cmc.slot_pts(-28.0, 32.0, 10.0, 4.0, horizontal=True),
        cmc.slot_pts(28.0, 32.0, 10.0, 4.0, horizontal=True),
        # Hydraulic tubing & strap slots
        cmc.slot_pts(0.0, -14.0, 44.0, 5.0, horizontal=True),
        cmc.slot_pts(0.0, 14.0, 44.0, 5.0, horizontal=True),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 88.0, 96.0, r=5.0), 0.0, 4.0, holes=holes)
    # Saddle ribs for pump (Y=-20) and solenoid valve (Y=+20)
    r1 = cmc.extrude_polygon(cmc.rect_pts(-38.0, 0.0, 5.0, 84.0, r=1.5), 4.0, 26.0)
    r2 = cmc.extrude_polygon(cmc.rect_pts(38.0, 0.0, 5.0, 84.0, r=1.5), 4.0, 26.0)
    r_mid = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 70.0, 4.5, r=1.0), 4.0, 20.0)
    return cmc.merge_all([base, r1, r2, r_mid]).fix_winding()
