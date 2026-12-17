"""
AUSS Modular Redesign (R3.2) — External Hollow Fairing & Buoyancy Pod Modules
Fixes found during R3.1 CAD audit:
  1. EXT01: Aligns 8x M3 internal lugs (22.5 + 45*k @ R=71.5) directly to EXT06 coupler rings,
            closes nose dome cleanly down to Z=4 mm around Ø55 mm camera bore, and opens forward bay.
  2. EXT02 / EXT03 / EXT04: Makes pylon mounting seats flush at X = +/-80.0 mm (fixing 8 mm overlap
            with THR01/THR02), adds 8x M3 seam bores aligning to EXT06, & adds dorsal hatch M3 bosses on EXT03.
  3. EXT05: Adds 8x M3 seam holes @ Z=5 mm matching EXT06.
  4. EXT06: Retained unchanged from R3.1 (already hollow, manifold, aligned).
  5. EXT07: Refines dorsal hatch tabs to align with EXT03 M3 insert bosses.
  6. EXT08: REDESIGNED from closed solid into 2 modular hollow pieces:
            - EXT08A_Buoyancy_Pod_Base (hollow open-top foam pocket + mounting flange)
            - EXT08B_Buoyancy_Pod_Cover (bolt-on aerodynamic top lid)
"""

import math
import numpy as np
import modular_parameters as MP
import cad_mesh_core as cmc
import parts_external as r31_ext


def _norm_deg(rad):
    return math.degrees(rad) % 360.0


def _ang_diff(a, b):
    return abs((a - b + 180.0) % 360.0 - 180.0)


def build_ext01_nose_cone_r32():
    """EXT01 (R3.2): Hollow Flooded Nose Cone with 8x EXT06-aligned M3 lugs & Z=4..140 dome."""
    R_out = MP.FAIRING_OD / 2.0
    R_in = MP.FAIRING_ID / 2.0
    L = MP.LEN_NOSE

    z_grid = [4.0, 8.0] + list(np.linspace(12.0, 128.0, 28)) + [129.8, 130.0, 135.0, 140.0]

    def r_out_fn(th, z):
        u = max(0.0, min(1.0, z / L))
        return max(30.5, R_out * math.pow(max(0.02, 1.0 - (1.0 - u) ** 2.0), 0.5))

    def r_in_fn(th, z):
        if z >= 130.0:
            return R_in + MP.INTERLOCK_STEP_RAD
        ro = r_out_fn(th, z)
        return max(27.5, ro - MP.FAIRING_WALL)

    def cutout_fn(th, z):
        ro = r_out_fn(th, z)
        x = ro * math.cos(th)
        y = ro * math.sin(th)
        if z < 40.0 and math.hypot(x, y - 10.0) < 27.5:
            return True
        if 48.0 < z < 78.0 and (math.hypot(x - MP.SNS01_LUMEN_X, y - 10.0) < 11.5 or math.hypot(x + MP.SNS01_LUMEN_X, y - 10.0) < 11.5):
            return True
        if 30.0 < z < 76.0 and y < -22.0 and abs(x) < 24.0:
            return True
        if 86.0 < z < 98.0:
            td = _norm_deg(th)
            for a0 in (0.0, 60.0, 120.0, 180.0, 240.0, 300.0):
                if _ang_diff(td, a0) < 6.0:
                    return True
        return False

    shell = cmc.cylindrical_shell_with_cutouts(z_grid, r_in_fn, r_out_fn, cutout_fn, n_theta=96)
    cam_ring = cmc.make_tube(0.0, 10.0, 40.0, 48.0, 63.0, MP.CAM_VIEWPORT_D, n=36)

    # 8 x Internal M3 insert lugs at 22.5 + 45*k deg @ R = 71.5 mm matching EXT06 Coupler Ring!
    lugs = []
    for k in range(MP.SEAM_BOLT_COUNT):
        ang = math.radians(MP.SEAM_BOLT_ANG0_DEG + (360.0 / MP.SEAM_BOLT_COUNT) * k)
        lx = MP.SEAM_BOLT_R * math.cos(ang)
        ly = MP.SEAM_BOLT_R * math.sin(ang)
        lug = cmc.extrude_polygon(
            cmc.rect_pts(0, 0, 9.5, 9.5, r=2.0), 118.0, 129.8,
            holes=[cmc.circle_pts(0, 0, MP.FAIRING_INSERT_BORE_D, n=16)]
        ).rotate_z(math.degrees(ang)).translate(lx, ly, 0.0)
        lugs.append(lug)

    return cmc.merge_all([shell, cam_ring] + lugs).fix_winding()


def _build_body_r32(length, has_fwd_male=True, has_aft_female=True,
                    pylon_z=100.0, mid_features=False, aft_mast=False):
    """Modular hollow body shell with flush R=80.0 mm pylon seats, EXT06 seam holes, & open ports."""
    R_out = MP.FAIRING_OD / 2.0
    R_in = MP.FAIRING_ID / 2.0

    z_pts = sorted(list(set(
        list(np.linspace(0.0, length, 38))
        + ([0.0, 9.8, 10.0] if has_fwd_male else [])
        + ([length - 10.0, length - 9.8, length] if has_aft_female else [])
        + [pylon_z - 28.0, pylon_z + 28.0]
        + ([45.0, 160.0] if mid_features else [])
        + ([50.0, 110.0] if aft_mast else [])
    )))

    def r_out_fn(th, z):
        if has_fwd_male and z < 10.0:
            return R_in + MP.INTERLOCK_STEP_RAD - MP.INTERLOCK_CLEARANCE_DIAM / 2.0
        return R_out

    def r_in_fn(th, z):
        ri = R_in
        if has_aft_female and z > length - 10.0:
            ri = R_in + MP.INTERLOCK_STEP_RAD
        return r31_ext._tie_rod_scallop_r_in(th, ri)

    def cutout_fn(th, z):
        td = _norm_deg(th)
        for z_slot in (38.0, 102.5, 167.0):
            if abs(z - z_slot) < 4.5:
                if _ang_diff(td, 90.0) < 9.0 and not mid_features and not aft_mast:
                    return True
                if _ang_diff(td, 270.0) < 9.0 and not mid_features:
                    return True
        if not mid_features and abs(z - 165.0) < 4.5 and (_ang_diff(td, 0.0) < 7.0 or _ang_diff(td, 180.0) < 7.0):
            return True
        if mid_features:
            if 48.0 < z < 156.0 and 68.0 < td < 112.0:
                return True
            if 72.0 < z < 132.0 and 252.0 < td < 288.0:
                return True
            if 148.0 < z < 180.0 and 258.0 < td < 282.0:
                return True
        if aft_mast:
            x = R_out * math.cos(th)
            y = R_out * math.sin(th)
            if y > 0 and math.hypot(x, z - 80.0) < 13.0:
                return True
        return False

    shell = cmc.cylindrical_shell_with_cutouts(z_pts, r_in_fn, r_out_fn, cutout_fn, n_theta=96)
    parts = [shell]

    # Flush Pylon Mounting Seats (flat outer chord X = +/-80.0 mm, NO protruding overlap!)
    # Inner fillet spans R=76.5 .. 80.0 mm so pad merges into cylinder chord without protruding beyond R=80.0
    for ang_deg in (0.0, 180.0):
        pad = cmc.extrude_polygon(
            cmc.rect_pts(0, 0, 44.0, 52.0, r=4.0), R_out - 3.8, R_out,
            holes=[
                cmc.circle_pts(-15.0, -18.0, MP.FAIRING_INSERT_BORE_D, 16),
                cmc.circle_pts(15.0, -18.0, MP.FAIRING_INSERT_BORE_D, 16),
                cmc.circle_pts(-15.0, 18.0, MP.FAIRING_INSERT_BORE_D, 16),
                cmc.circle_pts(15.0, 18.0, MP.FAIRING_INSERT_BORE_D, 16),
            ]
        ).rotate_y(90.0).rotate_z(ang_deg).translate(0, 0, pylon_z)
        parts.append(pad)

    # Seam Fastening Lugs (8x M3 @ R=71.5 mm matching EXT06 Coupler Rings at Z=10..22 & length-22..length-10)
    for z0, z1 in ((10.2, 22.0), (length - 22.0, length - 10.2)):
        for k in range(MP.SEAM_BOLT_COUNT):
            ang = math.radians(MP.SEAM_BOLT_ANG0_DEG + (360.0 / MP.SEAM_BOLT_COUNT) * k)
            lx = MP.SEAM_BOLT_R * math.cos(ang)
            ly = MP.SEAM_BOLT_R * math.sin(ang)
            parts.append(
                cmc.extrude_polygon(
                    cmc.rect_pts(0, 0, 8.5, 8.5, r=1.5), z0, z1,
                    holes=[cmc.circle_pts(0, 0, MP.SEAM_BOLT_CLEAR_D, 14)]
                ).rotate_z(math.degrees(ang)).translate(lx, ly, 0.0)
            )

    if mid_features:
        # Flush buoyancy pod mounting rails at 48 & 132 deg (outer face R=80.0 mm -> no overlap w/ EXT08A)
        for side_deg in (48.0, 132.0):
            rail = cmc.extrude_polygon(
                cmc.rect_pts(0, 0, 150.0, 18.0, r=2.0), R_out - 3.5, R_out,
                holes=[
                    cmc.circle_pts(-55.0, 0.0, MP.FAIRING_INSERT_BORE_D, 16),
                    cmc.circle_pts(0.0, 0.0, MP.FAIRING_INSERT_BORE_D, 16),
                    cmc.circle_pts(55.0, 0.0, MP.FAIRING_INSERT_BORE_D, 16),
                ]
            ).rotate_y(90.0).rotate_z(side_deg).translate(0, 0, length / 2.0)
            parts.append(rail)

        # 4 x Dorsal Hatch M3 insert bosses on Mid Body (68/112 deg, Z=53 & 151 mm)
        for ang_deg in (68.0, 112.0):
            for hz in (53.0, 151.0):
                ang = math.radians(ang_deg)
                boss = cmc.extrude_polygon(
                    cmc.rect_pts(0, 0, 10.0, 10.0, r=2.0), R_in - 3.0, R_in + 0.5,
                    holes=[cmc.circle_pts(0, 0, MP.FAIRING_INSERT_BORE_D, 14)]
                ).rotate_y(90.0).rotate_z(ang_deg).translate(0, 0, hz)
                parts.append(boss)

    if aft_mast:
        # Flush dorsal mast landing pad (outer face at R=80.0 mm matching MST01 base)
        mast_pad = cmc.extrude_polygon(
            cmc.rect_pts(0, 0, 50.0, 54.0, r=5.0), R_out - 4.0, R_out,
            holes=[
                cmc.circle_pts(0.0, 0.0, 26.0, 28),
                cmc.circle_pts(-20.0, -16.0, 4.3, 14),
                cmc.circle_pts(20.0, -16.0, 4.3, 14),
                cmc.circle_pts(-20.0, 16.0, 4.3, 14),
                cmc.circle_pts(20.0, 16.0, 4.3, 14),
            ]
        ).rotate_y(90.0).rotate_z(90.0).translate(0, 0, 80.0)
        parts.append(mast_pad)

    return cmc.merge_all(parts).fix_winding()


def build_ext02_forward_body_r32():
    return _build_body_r32(MP.LEN_FWD_BODY, pylon_z=MP.T200_FWD_Z_LOCAL)


def build_ext03_mid_body_r32():
    return _build_body_r32(MP.LEN_MID_BODY, pylon_z=MP.T200_MID_Z_LOCAL, mid_features=True)


def build_ext04_aft_body_r32():
    return _build_body_r32(MP.LEN_AFT_BODY, pylon_z=MP.T200_AFT_Z_LOCAL, aft_mast=True)


def build_ext05_tail_cone_r32():
    base = r31_ext.build_ext05_tail_cone()
    lugs = []
    for k in range(MP.SEAM_BOLT_COUNT):
        ang = math.radians(MP.SEAM_BOLT_ANG0_DEG + (360.0 / MP.SEAM_BOLT_COUNT) * k)
        lx = MP.SEAM_BOLT_R * math.cos(ang)
        ly = MP.SEAM_BOLT_R * math.sin(ang)
        lugs.append(
            cmc.extrude_polygon(
                cmc.rect_pts(0, 0, 8.5, 8.5, r=1.5), 10.2, 22.0,
                holes=[cmc.circle_pts(0, 0, MP.SEAM_BOLT_CLEAR_D, 14)]
            ).rotate_z(math.degrees(ang)).translate(lx, ly, 0.0)
        )
    return cmc.merge_all([base] + lugs).fix_winding()


def build_ext06_coupler_ring_r31():
    return r31_ext.build_ext06_coupler_ring()


def build_ext07_service_access_hatch_r32():
    rz_loop = [(76.4, 0.0), (80.0, 0.0), (80.0, 114.0), (76.4, 114.0)]
    cover = cmc.revolve_sector(rz_loop, 65.0, 115.0, n_seg=24)
    tabs = []
    for ang_deg in (68.0, 112.0):
        for z_pos in (8.0, 106.0):
            tab = cmc.extrude_polygon(
                cmc.rect_pts(0, 0, 12.0, 12.0, r=2.0), 76.2, 80.2,
                holes=[cmc.circle_pts(0, 0, 3.4, 14)]
            ).rotate_y(90.0).rotate_z(ang_deg).translate(0, 0, z_pos)
            tabs.append(tab)
    return cmc.merge_all([cover] + tabs).fix_winding()


def build_ext08a_buoyancy_pod_base():
    """
    EXT08A (R3.2 — PROVISIONAL): Hollow Syntactic-Foam Saddle Pod Base Tray.
    Subdivided from R3.1 solid EXT08 so physical B-21 syntactic foam can actually be inserted!
    Print flat on bed: saddle mounting back at Z=0, open foam pocket rising to Z=34.0 mm.
    """
    holes = [
        # Central OPEN syntactic foam cavity (44 mm wide x 154 mm long) + bottom bolt slots
        cmc.rect_pts(0.0, 0.0, 44.0, 154.0, r=10.0),
    ]
    # Wait: keep bottom saddle plate closed (Z=0..4.0) with 3 x M4 mounting bores & drainage holes!
    base_holes = [
        cmc.circle_pts(0.0, -55.0, 4.4, 16),
        cmc.circle_pts(0.0, 0.0, 4.4, 16),
        cmc.circle_pts(0.0, 55.0, 4.4, 16),
        cmc.circle_pts(-14.0, -32.0, 6.0, 16),
        cmc.circle_pts(14.0, -32.0, 6.0, 16),
        cmc.circle_pts(-14.0, 32.0, 6.0, 16),
        cmc.circle_pts(14.0, 32.0, 6.0, 16),
    ]
    floor = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 56.0, 188.0, r=24.0), 0.0, 4.0, holes=base_holes)
    # Inset perimeter walls slightly (55.4 x 187.4) so Z=4.0 seam does NOT share duplicate outer edges!
    wall_ring = cmc.extrude_polygon(
        cmc.rect_pts(0.0, 0.0, 55.4, 187.4, r=23.6), 4.0, 32.0,
        holes=[cmc.rect_pts(0.0, 0.0, 48.0, 176.0, r=19.8)]
    )
    # 6 x M3 cover mounting bosses cleanly inside pocket walls (zero boundary edge overlap!)
    bosses = []
    for bx in (-19.8, 19.8):
        for by in (-52.0, 0.0, 52.0):
            bosses.append(cmc.extrude_polygon(
                cmc.circle_pts(bx, by, 7.0, 16), 4.0, 32.0,
                holes=[cmc.circle_pts(bx, by, 3.8, 14)]
            ))
    return cmc.merge_all([floor, wall_ring] + bosses).fix_winding()


def build_ext08b_buoyancy_pod_cover():
    """
    EXT08B (R3.2 — PROVISIONAL): Bolt-On Aerodynamic Cover Lid for EXT08A Foam Pod.
    Encloses the B-21 syntactic foam block cleanly with 6 x M3 fasteners & flood vents.
    """
    holes = []
    for bx in (-19.8, 19.8):
        for by in (-52.0, 0.0, 52.0):
            holes.append(cmc.circle_pts(bx, by, 3.4, 14))
    # Hydrodynamic free-flood vents
    for by in (-30.0, 30.0):
        holes.append(cmc.slot_pts(0.0, by, 26.0, 6.0, horizontal=True))

    rim = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 56.0, 188.0, r=24.0), 0.0, 4.0, holes=holes)
    # Streamlined tapered cap ridge (hollow underneath by tapering only above Z=4)
    def cap_loop(scale_xy, z_val):
        pts = cmc.rect_pts(0.0, 0.0, 54.0 * scale_xy, 184.0 * scale_xy, r=22.0 * scale_xy, segs_corner=6)
        return [(x, y, z_val) for x, y in pts]

    dome = cmc.loft_sections([
        cap_loop(1.0, 4.0),
        cap_loop(0.84, 11.0),
        cap_loop(0.55, 17.0),
    ])
    return cmc.merge_all([rim, dome]).fix_winding()
