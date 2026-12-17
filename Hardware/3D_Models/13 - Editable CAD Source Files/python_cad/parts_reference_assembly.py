"""
AUSS Revision R3.1 — Non-Printable Reference Hardware Models (Digital Assembly Context Only)
These models represent CNC-machined 6061-T6 pressure vessels, 316L tie-rods,
Blue Robotics COTS thrusters/sensors, KiCad custom PCBs, and commercial avionics.
THEY ARE NOT FOR 3D PRINTING and are never placed in '11 - Print Ready STL Files/'.
"""

import math
import auss_parameters as P
import cad_mesh_core as cmc


def build_ref_pressure_hull_tube():
    """Al 6061-T6 Pressure Hull Tube (OD 130.0, ID 120.0, L=444.0 total -> 400.0 clear internal)."""
    # Total tube length = 400.0 internal clear + 2 * 22.0 plug engagement = 444.0 mm
    L_tube = P.PRESS_HULL_INT_LEN + 2.0 * P.ENDCAP_PLUG_LEN
    rz = [
        (60.0, 3.0),
        (61.5, 0.0),
        (65.0, 0.0),
        (65.0, L_tube),
        (61.5, L_tube),
        (60.0, L_tube - 3.0),
    ]
    return cmc.revolve_profile(rz, n_seg=72)


def build_ref_endcap_r31(is_aft=False):
    """
    Corrected R3.1 Al 6061-T6 End-Cap (ISS-PRE-01 & ISS-PRE-02 FIXED):
      - Flange OD = 150.0 mm (enlarged from 136.0 mm)
      - Tie-Rod PCD = 140.0 mm (enlarged from 131.0 mm)
      - Plug OD = 119.90 mm, Dual AS568-246 O-ring grooves (4.75 W x 2.83 D)
    """
    # Build flange with 4 x M6 tie-rod holes + M10 penetrator ports
    holes = []
    for a in (0.0, 90.0, 180.0, 270.0):
        rad = math.radians(a)
        holes.append(cmc.circle_pts(70.0 * math.cos(rad), 70.0 * math.sin(rad), P.TIEROD_HOLE_D, 16))
    if not is_aft:
        for px, py in ((-24.0, 14.0), (24.0, 14.0), (-24.0, -18.0), (24.0, -18.0)):
            holes.append(cmc.circle_pts(px, py, 10.2, 16))
    else:
        for k in range(8):
            ang = math.radians(k * 45.0)
            holes.append(cmc.circle_pts(40.0 * math.cos(ang), 40.0 * math.sin(ang), 10.2, 16))
        holes.append(cmc.circle_pts(0.0, 0.0, 10.2, 16))

    flange = cmc.extrude_polygon(
        cmc.circle_pts(0.0, 0.0, P.ENDCAP_FLANGE_OD, 72), 0.0, P.ENDCAP_FLANGE_THICK, holes=holes
    )
    # Plug body with dual O-ring grooves (revolved Z: 10.0 .. 32.0 mm)
    r_p = P.ENDCAP_PLUG_OD / 2.0
    r_g = r_p - P.ORING_GROOVE_D
    z0 = P.ENDCAP_FLANGE_THICK
    rz_plug = [
        (0.0, z0),
        (r_p, z0),
        (r_p, z0 + 4.0),
        (r_g, z0 + 4.0),
        (r_g, z0 + 4.0 + P.ORING_GROOVE_W),
        (r_p, z0 + 4.0 + P.ORING_GROOVE_W),
        (r_p, z0 + 4.0 + P.ORING_GROOVE_W + 4.0),
        (r_g, z0 + 4.0 + P.ORING_GROOVE_W + 4.0),
        (r_g, z0 + 4.0 + 2 * P.ORING_GROOVE_W + 4.0),
        (r_p, z0 + 4.0 + 2 * P.ORING_GROOVE_W + 4.0),
        (r_p, z0 + P.ENDCAP_PLUG_LEN),
        (0.0, z0 + P.ENDCAP_PLUG_LEN),
    ]
    plug = cmc.revolve_profile(rz_plug, n_seg=64)
    return cmc.merge_all([flange, plug]).fix_winding()


def build_ref_tierod():
    """Single 316L M6 x 468 mm Threaded Tie-Rod."""
    return cmc.make_cylinder(0.0, 0.0, 0.0, 470.0, 6.0, n=12)


def build_ref_rack_rail():
    """Single Ø8 x 396 mm 6061-T6 Sliding Rack Guide Rail (B-17)."""
    return cmc.make_cylinder(0.0, 0.0, 0.0, 396.0, P.RACK_RAIL_D, n=16)


def build_ref_t200_thruster():
    """Reference Blue Robotics T200 Thruster (Duct OD 100, ID 82, Length 113 mm)."""
    duct = cmc.make_tube(0.0, 0.0, -P.T200_LENGTH / 2.0, P.T200_LENGTH / 2.0,
                         P.T200_DUCT_OD, P.T200_DUCT_ID, n=40)
    core = cmc.make_cylinder(0.0, 0.0, -45.0, 45.0, 34.0, n=24)
    return cmc.merge_all([duct, core]).fix_winding()


def build_ref_mast_tube():
    """Reference Hard-Anodised Al 6061 Mast Tube (OD 25 mm, L=320 mm)."""
    return cmc.make_tube(0.0, 0.0, 0.0, P.MAST_TUBE_LEN, P.MAST_TUBE_OD, 19.0, n=28)


def build_ref_box(w, h, l):
    """Centered in X, base at Y=0..h (or Z=0..l)."""
    return cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, w, l, r=1.5), 0.0, h)
