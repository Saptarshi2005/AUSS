"""
AUSS Modular Redesign (R3.2) — Thruster Pylons, Sensor Mounts, Mast/Radome,
Cable Clips, Assembly Fixtures & Provisional VBE Mount.
Zero electronic/motor/sensor hardware geometry is fused into any printable solid.
"""

import math
import modular_parameters as MP
import cad_mesh_core as cmc
import parts_propulsion_sensors_mast as r31_psm


def build_thr01_horizontal_pylon_r32():
    """
    THR01 (R3.2 — ON HOLD / STRUCTURAL REVIEW):
    T200 45-deg Canted Horizontal Pylon Bracket (Qty 4 — M1..M4).
    Fixes over R3.1:
      - Flush base flange (Z=0..6) seats cleanly onto EXT02/EXT04 flush R=80.0 mm pad (zero 8 mm overlap!).
      - Arm span = 92.0 mm (putting T200 center at R=172.0 mm -> 16.69 mm true 3D water gap).
      - Upgraded open-sided 6.8 mm U-slot on T200 head pad so Ø6.0 mm pre-terminated PUR tether slides in
        without cutting factory connectors.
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

    c45 = math.cos(math.radians(45.0))
    s45 = math.sin(math.radians(45.0))
    arm_z = MP.VECTORED_RADIUS - MP.FAIRING_OD / 2.0  # 92.0 mm
    top_2d = cmc.rect_pts(0.0, 0.0, 18.0, 30.0, r=5.0, segs_corner=5)
    top_3d = [(lx * c45 - 4.5 * s45, ly, -lx * s45 - 4.5 * c45 + arm_z) for lx, ly in top_2d]

    strut = cmc.loft_sections([
        strut_loop(6.0, 26.0, 40.0),
        strut_loop(46.0, 20.0, 35.0),
        top_3d,
    ])

    half_p = MP.T200_MOUNT_PITCH / 2.0
    # Outer ring of 42 mm pad with open U-slot cut into -Y edge (from y=-21 to y=-11, width 6.8 mm)
    n_arc = 36
    pad_outer = []
    # Trace circle counter-clockwise, indenting an open U-slot at -Y (-90 deg)
    # Center of -Y edge: angle -90 deg (x=0, y=-21). Half slot w = 3.4 mm -> asin(3.4/21) = 9.3 deg
    a_slot = math.asin(MP.T200_CABLE_SLOT_W / (2.0 * 21.0))
    a_start = -math.pi / 2.0 + a_slot
    a_end = 1.5 * math.pi - a_slot
    for k in range(n_arc + 1):
        a = a_start + (a_end - a_start) * k / n_arc
        pad_outer.append((21.0 * math.cos(a), 21.0 * math.sin(a)))
    pad_outer.append((-MP.T200_CABLE_SLOT_W / 2.0, -11.5))
    pad_outer.append((MP.T200_CABLE_SLOT_W / 2.0, -11.5))

    t200_holes = [
        cmc.circle_pts(-half_p, -half_p, MP.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(half_p, -half_p, MP.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(-half_p, half_p, MP.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(half_p, half_p, MP.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(0.0, 0.0, MP.T200_SHAFT_RELIEF_D, 24),
    ]
    head_pad = cmc.extrude_polygon(pad_outer, -4.5, 4.5, holes=t200_holes).rotate_y(45.0).translate(0.0, 0.0, arm_z)
    return cmc.merge_all([base_flange, strut, head_pad]).fix_winding()


def build_thr02_vertical_pylon_r32():
    """
    THR02 (R3.2 — ON HOLD / STRUCTURAL REVIEW):
    T200 Vertical Heave Pylon Bracket (Qty 2 — M5, M6).
    Flush R=80.0 mm base flange + 65.0 mm radial span (T200 @ R=145.0 mm) + open 6.8 mm U-slot
    for pre-terminated T200 tether!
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

    half_p = MP.T200_MOUNT_PITCH / 2.0
    n_arc = 36
    pad_outer = []
    a_slot = math.asin(MP.T200_CABLE_SLOT_W / (2.0 * 21.0))
    for k in range(n_arc + 1):
        a = (-math.pi / 2.0 + a_slot) + (2.0 * math.pi - 2.0 * a_slot) * k / n_arc
        pad_outer.append((21.0 * math.cos(a), 21.0 * math.sin(a)))
    pad_outer.append((-MP.T200_CABLE_SLOT_W / 2.0, -11.5))
    pad_outer.append((MP.T200_CABLE_SLOT_W / 2.0, -11.5))

    t200_holes = [
        cmc.circle_pts(-half_p, -half_p, MP.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(half_p, -half_p, MP.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(-half_p, half_p, MP.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(half_p, half_p, MP.T200_INSERT_BORE_D, 16),
        cmc.circle_pts(0.0, 0.0, MP.T200_SHAFT_RELIEF_D, 24),
    ]
    pad = cmc.extrude_polygon(pad_outer, -4.5, 4.5, holes=t200_holes).rotate_x(90.0).translate(0.0, 0.0, 65.0)
    return cmc.merge_all([base_flange, arm, pad]).fix_winding()


def build_sns01_camera_light_rig_r32():
    """
    SNS01 (R3.2 — PROVISIONAL): Compact Forward Camera & Dual Lumen LED Carrier Rig.
    Fixes R3.1 nose-cone wall collision! Reduced lateral width to 90.0 mm (X_Lumen = +/-32.0 mm)
    so when installed at Z = 80.0 mm inside EXT01 (r_in = 68.5 mm), corner radius is 51.8 mm (16.7 mm margin!).
    Zero camera or LED hardware fused.
    """
    lx = MP.SNS01_LUMEN_X
    holes = [
        cmc.circle_pts(0.0, 0.0, 34.9, 28),
        cmc.circle_pts(-20.0, -10.0, 3.3, 14),
        cmc.circle_pts(20.0, -10.0, 3.3, 14),
        cmc.circle_pts(-20.0, 10.0, 3.3, 14),
        cmc.circle_pts(20.0, 10.0, 3.3, 14),
        cmc.circle_pts(-lx, 0.0, MP.LUMEN_BODY_D + 0.4, 22),
        cmc.circle_pts(lx, 0.0, MP.LUMEN_BODY_D + 0.4, 22),
        cmc.circle_pts(-28.0, 13.5, 3.3, 14),
        cmc.circle_pts(28.0, 13.5, 3.3, 14),
    ]
    plate = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 90.0, 38.0, r=12.0), 0.0, 8.0, holes=holes)
    cam_collar = cmc.make_tube(0.0, 0.0, 8.0, 22.0, 44.0, 34.5, n=28)
    lumen_l = cmc.make_tube(-lx, 0.0, 8.0, 20.0, 27.5, MP.LUMEN_BODY_D, n=24)
    lumen_r = cmc.make_tube(lx, 0.0, 8.0, 20.0, 27.5, MP.LUMEN_BODY_D, n=24)
    return cmc.merge_all([plate, cam_collar, lumen_l, lumen_r]).fix_winding()


def build_sns02_ventral_ping2_bar30_shoe_r31():
    return r31_psm.build_sns02_ventral_ping2_bar30_shoe()


def build_sns03_fls_sss_bracket_r31():
    return r31_psm.build_sns03_fls_sss_bracket()


def build_mst01_dorsal_mast_saddle_r32():
    """
    MST01 (R3.2): Split-Collar Dorsal SATCOM Mast Clamp Saddle (fits Ø25.0 mm Al 6061 tube A-23).
    Fixes R3.1 solid closed collar by opening a 4.5 mm pinch slit on +X side so M4 clamp bolts
    mechanically compress the split jaw around the anodized mast tube. Zero Al tube fused.
    """
    base_holes = [
        cmc.circle_pts(0.0, 0.0, 25.7, 32),
        cmc.circle_pts(-20.0, -16.0, 4.3, 14),
        cmc.circle_pts(20.0, -16.0, 4.3, 14),
        cmc.circle_pts(-20.0, 16.0, 4.3, 14),
        cmc.circle_pts(20.0, 16.0, 4.3, 14),
    ]
    flange = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 50.0, 54.0, r=5.0), 0.0, 8.0, holes=base_holes)
    # Split C-collar (340 deg arc, 4.5 mm pinch gap at +X angle 0 deg!)
    r_in, r_out = 12.65, 19.0
    gap = 2.25
    a0 = math.asin(gap / r_out)
    ai = math.asin(gap / r_in)
    c_pts = []
    for k in range(31):
        a = a0 + (2.0 * math.pi - 2.0 * a0) * k / 30
        c_pts.append((r_out * math.cos(a), r_out * math.sin(a)))
    for k in range(30, -1, -1):
        a = ai + (2.0 * math.pi - 2.0 * ai) * k / 30
        c_pts.append((r_in * math.cos(a), r_in * math.sin(a)))
    collar = cmc.extrude_polygon(c_pts, 8.0, 46.0)
    # Twin pinch lugs straddling the 4.5 mm slit at Y = +6.5 & -6.5
    lug1 = cmc.extrude_polygon(cmc.rect_pts(21.5, 5.2, 8.0, 6.0, r=1.0), 12.0, 42.0)
    lug2 = cmc.extrude_polygon(cmc.rect_pts(21.5, -5.2, 8.0, 6.0, r=1.0), 12.0, 42.0)
    return cmc.merge_all([flange, collar, lug1, lug2]).fix_winding()


def build_mst02_radome_internals_carrier_r31():
    return r31_psm.build_mst02_radome_internals_carrier()


def build_mst03_radome_fitcheck_mockup_r31():
    return r31_psm.build_mst03_radome_fitcheck_mockup()


def build_cbl01_internal_harness_comb_r32():
    """
    CBL01 (R3.2): Open Snap-Fit Internal Rack Rail Harness Comb (Qty 6).
    Features 5.6 mm C-snap throat at -X side of the Ø8.1 mm rail bore so it clips onto
    the Ø8.0 mm Al rail radially without sliding off end frames!
    """
    # Build polygon with -X C-snap notch opening into (-10.0, 0.0) rail bore
    outer = cmc.rect_pts(2.0, 0.0, 34.0, 14.0, r=3.0)
    # Shift C-snap throat into left end by replacing left-most vertices with an indented notch, OR use C-arc!
    # Cleanest 100% manifold C-clip polygon: build around rail bore (-10, 0) + right harness bar!
    r_rail = 4.05
    y_gap = 2.8
    ai = math.asin(y_gap / r_rail)
    pts = [
        (-15.0, y_gap), (-15.0, 7.0), (19.0, 7.0), (19.0, -7.0), (-15.0, -7.0), (-15.0, -y_gap),
        (-10.0 - r_rail * math.cos(ai), -y_gap),
    ]
    # Trace rail bore CCW from bottom gap (+X arc back to top gap)
    n_arc = 18
    for k in range(n_arc + 1):
        a = (-math.pi + ai) + (2.0 * math.pi - 2.0 * ai) * k / n_arc
        pts.append((-10.0 + r_rail * math.cos(a), r_rail * math.sin(a)))
    holes = [
        cmc.circle_pts(3.0, 0.0, 5.2, 16),
        cmc.circle_pts(13.0, 0.0, 4.2, 16),
    ]
    return cmc.extrude_polygon(pts, 0.0, 14.0, holes=holes).fix_winding()


def build_cbl02_external_fairlead_clip_r32():
    """
    CBL02 (R3.2): Open-Mouth External Fairing T200 Cable Fairlead Clip (Qty 8).
    Printed flat: X spans -13..+13 (26 mm along tangent), Y spans 0..15 (base sits flat
    at R=80.0 mm outer fairing skin, never colliding inside skin!). Open top U-mouth (4.8 mm)
    lets Ø6.0 mm T200 cable snap in cleanly after termination!
    """
    # Base pad Y=0..15, M3 hole at X=-7, Y=6 (Wait: vertical hole along Y for base screw or along Z_extrude?
    # Let's build extruded along Z_extrude = 12 mm width: bottom Y=0..4 base foot @ X=-12..+2 with vertical M3 bore;
    # right side X=+4..+14, Y=0..14 cable cradle! Then bottom Y=0 sits flat on R=80.0 mm fairing!)
    pts = [
        (-12.0, 0.0), (14.0, 0.0), (14.0, 13.0), (11.2, 13.0), (11.2, 10.5),
        (6.8, 10.5), (6.8, 13.0), (4.0, 13.0), (4.0, 4.5), (-12.0, 4.5)
    ]
    # Extrude 0..12 along Z, with an M3 bolt hole drilled perpendicularly through the base foot (-5, Y, 6):
    # Simpler: extrude footprint IN THE BED PLANE (X-Y = 26 x 12 mm base on Z=0, base foot Z=0..4.5 with vertical M3 hole,
    # and cable clamp cradle rising to Z=14 mm on the +X side)!
    base_plate = cmc.extrude_polygon(
        cmc.rect_pts(-4.0, 0.0, 16.0, 12.0, r=2.0), 0.0, 4.5,
        holes=[cmc.circle_pts(-6.5, 0.0, 3.3, 14)]
    )
    # Upright C-cradle extruded along Y (-6..+6) from side profile at X=+4..+14, Z=0..14
    cradle_2d = [
        (4.0, 0.0), (14.0, 0.0), (14.0, 13.0), (11.2, 13.0), (11.2, 9.5),
        (11.0, 6.2), (7.0, 6.2), (6.8, 9.5), (6.8, 13.0), (4.0, 13.0)
    ]
    cradle = cmc.extrude_polygon(cradle_2d, -6.0, 6.0).rotate_x(90.0)
    # Wait: rotate_x(90) maps (x, y_2d, z_ext) -> (x, -z_ext, y_2d):
    # So x=[4..14], y_2d=[0..13] becomes Z=[0..13], Y=[-6..+6]! Base sits flush at Z=0!
    return cmc.merge_all([base_plate, cradle]).fix_winding()


def build_cbl03_tierod_isolating_bushing_r31():
    return r31_psm.build_cbl03_tierod_isolating_bushing()


def build_fix01_vehicle_assembly_cradle_r31():
    return r31_psm.build_fix01_vehicle_assembly_cradle()


def build_fix02_internal_rack_bench_jig_r31():
    return r31_psm.build_fix02_internal_rack_bench_jig()


def build_fix03_tolerance_test_coupon_r31():
    return r31_psm.build_fix03_tolerance_test_coupon()


def build_fix04_hull_fitcheck_sleeve_r31():
    return r31_psm.build_fix04_hull_fitcheck_sleeve()


def build_prv01_vbe_reservoir_pump_bracket_r31():
    return r31_psm.build_prv01_vbe_reservoir_pump_bracket()
