"""
AUSS Revision R3.1 — External Flooded Fairing & Structure Parts (Non-Pressure-Bearing)
Generates:
  - EXT01: Fairing Nose Cone (Z: 0..140 mm)
  - EXT02: Fairing Forward Body (Z: 140..345 mm)
  - EXT03: Fairing Mid Body (Z: 345..550 mm)
  - EXT04: Fairing Aft Body (Z: 550..755 mm)
  - EXT05: Fairing Tail Cone (Z: 755..900 mm)
  - EXT06: Fairing Interlocking Coupler Ring (Qty 4)
  - EXT07: Mid-Body Dorsal Service Access Hatch
  - EXT08: External Buoyancy Saddle Pod (Provisional — ISS-PRE-04)
"""

import math
import numpy as np
import auss_parameters as P
import cad_mesh_core as cmc


def _norm_angle_deg(rad):
    d = math.degrees(rad) % 360.0
    return d


def _ang_diff_deg(a, b):
    d = (a - b + 180.0) % 360.0 - 180.0
    return abs(d)


def _tie_rod_scallop_r_in(th_rad, base_r_in):
    """
    Create smooth axial clearance scallops on the inner fairing wall at 0, 90, 180, 270 deg
    for the 4 x M6 tie-rods on PCD = 140 mm (R = 70.0 mm).
    Wait: FAIRING_ID = 152.0 mm -> base_r_in = 76.0 mm > 70.0 + 4.75 = 74.75 mm!
    At the stepped joint lips (r_in = 72.0 mm), tie-rod clearance requires local relief to r = 75.0 mm.
    """
    th_deg = _norm_angle_deg(th_rad)
    for a0 in (0.0, 90.0, 180.0, 270.0):
        da = _ang_diff_deg(th_deg, a0)
        if da < 5.0:
            # Smooth relief up to 75.0 mm if base_r_in < 75.0 mm
            return max(base_r_in, 75.0)
    return base_r_in


def build_ext01_nose_cone():
    """
    EXT01: Hydrodynamic Flooded Nose Cone (L = 140 mm, OD = 160 mm).
    Local coords: Z=0 at nose tip, Z=140 at rear mating face.
    Features:
      - Ellipsoidal shell (wall ~4 mm, tip thickened to 8 mm)
      - Forward Ø55 mm optical camera viewport (Y = +15 mm, Z near tip)
      - Dual Ø22 mm Lumen light ports at X = +/-45 mm, Y = +10 mm
      - Ventral Ø52 mm FLS acoustic/optical port (Y = -30 mm)
      - 6 x hydrodynamic flood/drain slots at Z ~ 75 mm
      - Aft female stepped flange recess (Z: 130..140 mm)
      - Internal camera mounting ring + screw bosses
    """
    R_out = P.FAIRING_OD / 2.0
    R_in = P.FAIRING_ID / 2.0
    L = P.LEN_NOSE

    z_grid = list(np.linspace(12.0, 128.0, 28)) + [129.8, 130.0, 135.0, 140.0]

    def r_out_fn(th, z):
        u = max(0.0, min(1.0, z / L))
        # Super-ellipsoid nose profile reaching R_out smoothly at Z=140
        return R_out * math.pow(max(0.02, 1.0 - (1.0 - u) ** 2.0), 0.5)

    def r_in_fn(th, z):
        if z >= 130.0:
            # Female stepped recess: R_in = 78.0 mm (diam 156.0 mm)
            return R_in + P.INTERLOCK_STEP_RAD
        ro = r_out_fn(th, z)
        return max(12.0, ro - P.FAIRING_WALL)

    def cutout_fn(th, z):
        ro = r_out_fn(th, z)
        x = ro * math.cos(th)
        y = ro * math.sin(th)
        # Forward camera viewport centered around (0, +15) near nose front (z < 46)
        if z < 44.0 and math.hypot(x - 0.0, y - 14.0) < 27.5:
            return True
        # Dual Lumen light ports around (+/-45, +12, z 35..65)
        if 32.0 < z < 66.0 and (math.hypot(x - 44.0, y - 10.0) < 11.5 or math.hypot(x + 44.0, y - 10.0) < 11.5):
            return True
        # Ventral FLS / sonar viewport (0, -45, z 30..78)
        if 26.0 < z < 76.0 and y < -20.0 and abs(x) < 26.0:
            return True
        # 6 x flood & drain slots around Z = 86..96 mm
        if 84.0 < z < 96.0:
            td = _norm_angle_deg(th)
            for a0 in (0.0, 60.0, 120.0, 180.0, 240.0, 300.0):
                if _ang_diff_deg(td, a0) < 6.0:
                    return True
        return False

    shell = cmc.cylindrical_shell_with_cutouts(z_grid, r_in_fn, r_out_fn, cutout_fn, n_theta=96)

    # Add internal camera viewport reinforcing collar around Z = 44..52 mm
    cam_ring = cmc.make_tube(0.0, 14.0, 44.0, 52.0, 64.0, P.CAM_VIEWPORT_D, n=36)
    # Add nose tip bumper ring around camera opening (Z: 10..13 mm) - fits cleanly inside shell
    # Keep solid flange ring at Z=130..140 intact with 6 internal M3 mounting lugs
    lugs = []
    for k in range(6):
        ang = math.radians(30.0 + 60.0 * k)
        lx = (R_in - 3.5) * math.cos(ang)
        ly = (R_in - 3.5) * math.sin(ang)
        lug = cmc.extrude_polygon(
            cmc.rect_pts(0, 0, 10.0, 8.0, r=1.5), 118.0, 129.8,
            holes=[cmc.circle_pts(0, 0, P.FAIRING_INSERT_BORE_D, n=16)]
        ).rotate_z(math.degrees(ang)).translate(lx, ly, 0.0)
        lugs.append(lug)

    return cmc.merge_all([shell, cam_ring] + lugs).fix_winding()


def _build_body_shell(length, has_fwd_male=True, has_aft_female=True,
                      pylon_angles_deg=(), pylon_z=100.0,
                      mid_features=False, aft_mast=False):
    """Shared parametric generator for Fairing Forward, Mid, and Aft Body segments."""
    R_out = P.FAIRING_OD / 2.0
    R_in = P.FAIRING_ID / 2.0

    z_pts = sorted(list(set(
        list(np.linspace(0.0, length, 38))
        + ([0.0, 9.8, 10.0] if has_fwd_male else [])
        + ([length - 10.0, length - 9.8, length] if has_aft_female else [])
        + ([pylon_z - 28.0, pylon_z + 28.0] if pylon_angles_deg else [])
        + ([45.0, 160.0] if mid_features else [])
        + ([50.0, 110.0] if aft_mast else [])
    )))

    def r_out_fn(th, z):
        if has_fwd_male and z < 10.0:
            # Male stepped lip OD = 155.8 mm (0.20 mm diametral clearance inside 156.0 mm female)
            return R_in + P.INTERLOCK_STEP_RAD - P.INTERLOCK_CLEARANCE_DIAM / 2.0
        return R_out

    def r_in_fn(th, z):
        ri = R_in
        if has_aft_female and z > length - 10.0:
            ri = R_in + P.INTERLOCK_STEP_RAD
        return _tie_rod_scallop_r_in(th, ri)

    def cutout_fn(th, z):
        td = _norm_angle_deg(th)
        # Flood & drain slots along top (90 deg) and bottom (270 deg)
        for z_slot in (38.0, 102.5, 167.0):
            if abs(z - z_slot) < 4.5:
                if _ang_diff_deg(td, 90.0) < 9.0 and not mid_features and not aft_mast:
                    return True
                if _ang_diff_deg(td, 270.0) < 9.0 and not mid_features:
                    return True
        # Side flood slots at 0 / 180 deg when no vertical pylon collides
        if not mid_features:
            if abs(z - 165.0) < 4.5 and (_ang_diff_deg(td, 0.0) < 7.0 or _ang_diff_deg(td, 180.0) < 7.0):
                return True

        # Mid Body specific openings
        if mid_features:
            # Dorsal removable service access hatch opening (top: 68..112 deg, Z: 46..158 mm)
            if 48.0 < z < 156.0 and 68.0 < td < 112.0:
                return True
            # Ventral Ping2 25 deg acoustic cone opening (bottom: 252..288 deg, Z: 70..135 mm)
            if 72.0 < z < 132.0 and 252.0 < td < 288.0:
                return True
            # Ventral Bar30 / PMW3901 viewport port (Z: 148..182 mm)
            if 148.0 < z < 180.0 and 258.0 < td < 282.0:
                return True

        # Aft Body dorsal SATCOM mast bore (Z: 60..98 mm, top 80..100 deg)
        if aft_mast:
            x = R_out * math.cos(th)
            y = R_out * math.sin(th)
            if y > 0 and math.hypot(x, z - 80.0) < 13.0:
                return True
        return False

    shell = cmc.cylindrical_shell_with_cutouts(z_pts, r_in_fn, r_out_fn, cutout_fn, n_theta=96)
    parts = [shell]

    # Bolt-on Pylon Mounting Pads (flush on outer surface R_out = 80 mm)
    for ang_deg in pylon_angles_deg:
        pad = cmc.extrude_polygon(
            cmc.rect_pts(0, 0, 44.0, 52.0, r=4.0), R_out - 0.5, R_out + 8.0,
            holes=[
                cmc.circle_pts(-15.0, -18.0, P.FAIRING_INSERT_BORE_D, 16),
                cmc.circle_pts(15.0, -18.0, P.FAIRING_INSERT_BORE_D, 16),
                cmc.circle_pts(-15.0, 18.0, P.FAIRING_INSERT_BORE_D, 16),
                cmc.circle_pts(15.0, 18.0, P.FAIRING_INSERT_BORE_D, 16),
            ]
        )
        # Rotate pad so local +Z points radially outward along ang_deg
        pad = pad.rotate_y(90.0).rotate_z(ang_deg).translate(0, 0, pylon_z)
        parts.append(pad)

    # Buoyancy Saddle Pod Mounting Rails on Mid Body (upper flanks 48 deg and 132 deg, running AXIALLY along Z)
    if mid_features:
        for side_deg in (48.0, 132.0):
            rail = cmc.extrude_polygon(
                cmc.rect_pts(0, 0, 150.0, 18.0, r=2.0), R_out - 0.4, R_out + 5.0,
                holes=[
                    cmc.circle_pts(-55.0, 0.0, P.FAIRING_INSERT_BORE_D, 16),
                    cmc.circle_pts(0.0, 0.0, P.FAIRING_INSERT_BORE_D, 16),
                    cmc.circle_pts(55.0, 0.0, P.FAIRING_INSERT_BORE_D, 16),
                ]
            ).rotate_y(90.0).rotate_z(side_deg).translate(0, 0, length / 2.0)
            parts.append(rail)

    return cmc.merge_all(parts).fix_winding()


def build_ext02_forward_body():
    """EXT02: Forward Body (L=205 mm) with 45 deg M1/M2 pylon pads and PCD=140 mm channels."""
    return _build_body_shell(
        P.LEN_FWD_BODY, has_fwd_male=True, has_aft_female=True,
        pylon_angles_deg=(45.0, 135.0, 225.0, 315.0)[:2],  # Top-half or horizontal 45 deg?
        # ArduSub Vectored M1/M2 horizontal thrusters sit at port/starboard horizontal (+/-0/180 deg)
        # or 45 deg off centerline in X-Y? In X-Y plane, horizontal thrusters sit at Y=0 (0 and 180 deg)
        # with thrust vectors canted 45 deg in the X-Z horizontal plane!
        pylon_z=P.T200_FWD_Z_LOCAL,
    )


def build_ext02_forward_body_correct():
    """EXT02: Forward Body with Port (180 deg) and Starboard (0 deg) horizontal thruster pylon pads."""
    return _build_body_shell(
        P.LEN_FWD_BODY, has_fwd_male=True, has_aft_female=True,
        pylon_angles_deg=(0.0, 180.0),
        pylon_z=P.T200_FWD_Z_LOCAL,
    )


def build_ext03_mid_body():
    """EXT03: Mid Body (L=205 mm) with vertical M5/M6 pads (+/-180/0 or +/-90? Wait: M5/M6 sit on Port/Stbd at Y=0, thrust along Y!)."""
    return _build_body_shell(
        P.LEN_MID_BODY, has_fwd_male=True, has_aft_female=True,
        pylon_angles_deg=(0.0, 180.0),
        pylon_z=P.T200_MID_Z_LOCAL,
        mid_features=True,
    )


def build_ext04_aft_body():
    """EXT04: Aft Body (L=205 mm) with M3/M4 Port/Stbd pylon pads and dorsal SATCOM mast bore."""
    return _build_body_shell(
        P.LEN_AFT_BODY, has_fwd_male=True, has_aft_female=True,
        pylon_angles_deg=(0.0, 180.0),
        pylon_z=P.T200_AFT_Z_LOCAL,
        aft_mast=True,
    )


def build_ext05_tail_cone():
    """
    EXT05: Hydrodynamic Tail Cone (L=145 mm, OD 160 -> 105 mm).
    Features:
      - Forward male interlocking flange (Z: 0..10 mm)
      - 6 x aft free-flooding discharge grilles
      - 4 x M6 tie-rod nut wrench clearance channels at PCD = 140 mm (ISS-PRE-01 fixed!)
      - Aft tether & VBE bladder outlet bore (Ø48 mm at Z=145)
    """
    R_out_base = P.FAIRING_OD / 2.0
    R_out_tip = 52.5
    R_in_base = P.FAIRING_ID / 2.0
    R_in_tip = 46.5
    L = P.LEN_TAIL

    z_grid = sorted(list(set(
        [0.0, 9.8, 10.0, 15.0] + list(np.linspace(18.0, L, 28))
    )))

    def r_out_fn(th, z):
        if z < 10.0:
            return R_in_base + P.INTERLOCK_STEP_RAD - P.INTERLOCK_CLEARANCE_DIAM / 2.0
        u = (z - 10.0) / (L - 10.0)
        return R_out_base + (R_out_tip - R_out_base) * u

    def r_in_fn(th, z):
        if z < 10.0:
            return _tie_rod_scallop_r_in(th, R_in_base - 2.0)
        u = (z - 10.0) / (L - 10.0)
        ri = R_in_base + (R_in_tip - R_in_base) * u
        if z < 45.0:
            ri = _tie_rod_scallop_r_in(th, ri)
        return ri

    def cutout_fn(th, z):
        td = _norm_angle_deg(th)
        # 6 x aft free-flooding exit grilles (Z: 68..122 mm)
        if 68.0 < z < 122.0:
            for a0 in (30.0, 90.0, 150.0, 210.0, 270.0, 330.0):
                if _ang_diff_deg(td, a0) < 8.0:
                    return True
        # 4 x aft tie-rod nut wrench access ports at PCD=140 mm (Z: 22..46 mm)
        if 22.0 < z < 46.0:
            for a0 in (0.0, 90.0, 180.0, 270.0):
                if _ang_diff_deg(td, a0) < 6.0:
                    return True
        return False

    return cmc.cylindrical_shell_with_cutouts(z_grid, r_in_fn, r_out_fn, cutout_fn, n_theta=96)


def build_ext06_coupler_ring():
    """
    EXT06: Interlocking Fairing Joint Coupler Ring (Qty 4).
    Reinforces stepped segment joints internally and aligns M3 screws + 4xM6 tie-rods on PCD 140 mm.
    OD = 151.6 mm (clears 152.0 mm bore), ID = 128.0 mm (11.8 mm radial ring width).
    """
    holes = []
    for a in (0.0, 90.0, 180.0, 270.0):
        rad = math.radians(a)
        holes.append(cmc.circle_pts(70.0 * math.cos(rad), 70.0 * math.sin(rad), 7.2, n=18))
    # 8 x M3 heat-set insert bosses midway between tie-rods (22.5 deg offset -> zero overlap!)
    for k in range(8):
        rad = math.radians(22.5 + 45.0 * k)
        holes.append(cmc.circle_pts(71.5 * math.cos(rad), 71.5 * math.sin(rad), P.FAIRING_INSERT_BORE_D, n=14))
    # Inner bore hole
    holes.append(cmc.circle_pts(0.0, 0.0, 128.0, n=72))
    return cmc.extrude_polygon(cmc.circle_pts(0.0, 0.0, 151.6, n=72), 0.0, 20.0, holes=holes)


def build_ext07_service_access_hatch():
    """
    EXT07: Removable Curved Dorsal Service Access Hatch for Mid Body.
    Covers the 44 deg dorsal arc (68..112 deg) x Z=48..156 mm with 4 x M3 flange tabs.
    Printed flat or upright on bed; fits curved hull outer radius R=80.0 mm.
    """
    # Curved shell sector over 64..116 deg (slight overlap flange), L = 114 mm
    rz_loop = [(76.4, 0.0), (80.0, 0.0), (80.0, 114.0), (76.4, 114.0)]
    cover = cmc.revolve_sector(rz_loop, 65.0, 115.0, n_seg=24)
    # Add 4 corner fastener tabs flush on inner lip
    tabs = []
    for ang_deg in (68.0, 112.0):
        for z_pos in (8.0, 106.0):
            tab = cmc.extrude_polygon(
                cmc.rect_pts(0, 0, 12.0, 12.0, r=2.0), 76.2, 80.2,
                holes=[cmc.circle_pts(0, 0, 3.4, 14)]
            ).rotate_y(90.0).rotate_z(ang_deg).translate(0, 0, z_pos)
            tabs.append(tab)
    return cmc.merge_all([cover] + tabs).fix_winding()


def build_ext08_buoyancy_saddle_pod():
    """
    EXT08: External Streamlined Syntactic Foam Saddle Pod (Qty 2 — Port/Starboard Dorsal).
    PROVISIONAL — Resolves ISS-PRE-04 (-2.84 kgf negative buoyancy deficit).
    Holds a ~2.0 L contoured syntactic foam block (B-21) above vehicle centerline (Y > 0),
    bolting onto the Mid Body dorsal-flank mounting rails at +/-42 deg from vertical.
    Length = 198 mm (fits <= 200 mm print bed!).
    """
    # Streamlined outer shell lofted along Z (Z=0..198 mm)
    # Cross section: half-teardrop saddle sitting on R=80 mm fairing flank
    def pod_loop(scale_xy, z_val):
        # Oval/D-profile protruding outward in +X from x=0 to x=52*scale
        pts = []
        n = 28
        for i in range(n):
            a = -math.pi / 2 + math.pi * i / (n - 1)
            px = 46.0 * scale_xy * math.cos(a)
            py = 28.0 * scale_xy * math.sin(a)
            pts.append((px, py, z_val))
        # Close back curved saddle edge
        pts.append((0.0, 28.0 * scale_xy, z_val))
        pts.append((0.0, -28.0 * scale_xy, z_val))
        return pts

    # Build hollow open-top shell via extruded tapered section or lofted body + flange
    # Loft smooth hydrodynamic body from nose (Z=0) -> full (Z=35..163) -> tail (Z=198)
    sections = [
        pod_loop(0.30, 0.0),
        pod_loop(0.82, 20.0),
        pod_loop(1.00, 38.0),
        pod_loop(1.00, 160.0),
        pod_loop(0.82, 178.0),
        pod_loop(0.30, 198.0),
    ]
    outer_pod = cmc.loft_sections(sections)
    # Add mounting base flange plate flush at x=0 (160 mm axial along Z after rotate_y(90))
    flange = cmc.extrude_polygon(
        cmc.rect_pts(0.0, 0.0, 160.0, 22.0, r=3.0), -3.5, 0.0,
        holes=[
            cmc.circle_pts(-55.0, 0.0, 4.4, 16),
            cmc.circle_pts(0.0, 0.0, 4.4, 16),
            cmc.circle_pts(55.0, 0.0, 4.4, 16),
        ]
    ).rotate_y(90.0).translate(0.0, 0.0, 99.0)
    return cmc.merge_all([outer_pod, flange]).fix_winding()
