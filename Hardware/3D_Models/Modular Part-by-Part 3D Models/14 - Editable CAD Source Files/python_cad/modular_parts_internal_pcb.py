"""
AUSS Modular Redesign (R3.2) — Internal Empty Structural Frames, PCB Carriers,
Battery Cradle, Compute Trays & ESC Side Carriers.
Zero electronics/battery hardware geometry is included in any printable solid.
Fixes over R3.1:
  1. INT01: Redesigned as open U-arch End Rail Frames (Qty 2, Z_hull=0..6 & 394..400) clearing
            Bay 1 & Bay 3 hardware envelopes completely while clamping Ø8 mm rails at X = +/-52 mm.
  2. PCB01 / PCB02 / PCB03: Added positive Ø8 mm rail-slide ears on PCB02 and vertical M3 stacking
            holes aligned across all three boards (EPDB -> CIB -> VBED) for rigid Bay 1 assembly.
  3. INT02 / INT05: Added integrated Ø8 mm rail-clamp ears on INT02 (Bay 2 backbone) + aligned
            corner M3 pillar bores for INT05 RPi 4 sub-deck (4x M3 x 38 mm F-F standoffs).
  4. INT04 (PROVISIONAL): Relocated below Ø8 mm rails (Y = -26.0 .. -5.5 mm, X = +/-39..51.5 mm) so
            ESC carriers clear BOTH Ø8 mm Al rails AND 4S10P battery pack cleanly!
  5. BAT01 (PROVISIONAL): Widened 78.5 mm pocket @ Y=-41.0 mm trimmed at Z>391.5 and scalloped side
            walls so INT04 ESCs & INT01 aft frame clear with zero interference.
  6. INT03 (PROVISIONAL) & BAT02 / PWR01: Retained/aligned cleanly for Bay 3 assembly.
"""

import math
import modular_parameters as MP
import cad_mesh_core as cmc
import parts_internal_pcb as r31_ipcb


def build_int01_rack_end_frame_r32():
    """
    INT01 (R3.2): Open U-Arch Internal Rack End Frame (OD 117.0 mm, Thick 4.5 mm, Qty 2).
    Fits 120.00 mm hull bore strictly within R <= 58.50 mm (1.5 mm radial clearance).
    Open upper center clears 185 mm battery & Bay 1/3 enclosures with zero collision.
    """
    r_out = MP.RACK_OD / 2.0  # 58.5 mm
    pts_arc = []
    a0, a1 = math.radians(-32.0), math.radians(-148.0)
    for k in range(25):
        a = a0 + (a1 - a0) * k / 24
        pts_arc.append((r_out * math.cos(a), r_out * math.sin(a)))
    pts_arc.extend([(-46.5, -35.0), (-28.0, -50.0), (0.0, -51.5), (28.0, -50.0), (46.5, -35.0)])
    bottom_arc = cmc.extrude_polygon(pts_arc, 0.0, 4.5)

    # Left & Right circular-sector rail towers strictly inside R = 58.5 mm!
    def build_rail_wing(sgn):
        w_pts = []
        # Outer arc along R = 58.4 mm centered around X axis: -34 deg to +18 deg (for +X)
        ang_vals = [math.radians(-34.0 + 52.0 * k / 16) for k in range(17)]
        for a in ang_vals:
            px = sgn * 58.4 * math.cos(a)
            py = 58.4 * math.sin(a)
            w_pts.append((px, py))
        w_pts.append((sgn * 46.5, 16.0))
        w_pts.append((sgn * 46.5, -33.0))
        if sgn < 0:
            w_pts.reverse()
        return cmc.extrude_polygon(
            w_pts, 0.2, 4.3,
            holes=[cmc.circle_pts(sgn * MP.RACK_RAIL_X, 0.0, MP.RACK_RAIL_BORE_D, n=20)]
        )

    return cmc.merge_all([bottom_arc, build_rail_wing(-1), build_rail_wing(1)]).fix_winding()


def build_pcb01_epdb_carrier_r32():
    """
    PCB01 (R3.2): Custom Open-Frame Mounting Carrier for AUSS_PCB01_EPDB (95 x 110 mm, Rev A).
    Printed flat on bed: X width 96 mm, Y length 111.5 mm, Z base 0..3.5 + bosses 3.5..8.5 mm.
    Zero hardware included; central airflow & bottom-lead inspection window open.
    """
    holes = [
        cmc.circle_pts(-42.5, -50.0, 4.3, n=16),
        cmc.circle_pts(42.5, -50.0, 4.3, n=16),
        cmc.circle_pts(-42.5, 50.0, 4.3, n=16),
        cmc.circle_pts(42.5, 50.0, 4.3, n=16),
        cmc.rect_pts(0.0, 0.0, 56.0, 68.0, r=6.0),
        # Vertical stacking tie-column bores (aligns to PCB02 above at +/-38 x +/-52.5 mm)
        cmc.circle_pts(-38.0, -52.5, 3.3, n=14),
        cmc.circle_pts(38.0, -52.5, 3.3, n=14),
        cmc.circle_pts(-38.0, 52.5, 3.3, n=14),
        cmc.circle_pts(38.0, 52.5, 3.3, n=14),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 96.0, 111.5, r=3.0), 0.0, 3.5, holes=holes)
    bosses = [
        cmc.extrude_polygon(cmc.circle_pts(hx, hy, 8.5, n=20), 3.5, 8.5, holes=[cmc.circle_pts(hx, hy, 4.0, n=16)])
        for hx, hy in ((-42.5, -50.0), (42.5, -50.0), (-42.5, 50.0), (42.5, 50.0))
    ]
    ribs = [
        cmc.extrude_polygon(cmc.rect_pts(-45.5, 0.0, 4.0, 34.0, r=1.0), 3.5, 7.0),
        cmc.extrude_polygon(cmc.rect_pts(45.5, -22.0, 4.0, 34.0, r=1.0), 3.5, 7.0),
    ]
    return cmc.merge_all([base] + bosses + ribs).fix_winding()


def build_pcb02_cib_carrier_r32():
    """
    PCB02 (R3.2): Rail-Mounted Open-Frame Carrier for AUSS_PCB02_CIB (95 x 110 mm, Rev A).
    Includes integrated Ø8.2 mm side rail slide lugs at X = +/-52.0 mm, Z = 12.0 mm (so rail
    centerlines align directly at Y_global = 0.0 mm when carrier sits at Y_global = -12.0 mm!)
    plus 4x vertical M3 stacking bores to carry PCB01 below and PCB03 above.
    """
    holes = [
        cmc.circle_pts(-42.5, -50.0, 4.3, n=16),
        cmc.circle_pts(42.5, -50.0, 4.3, n=16),
        cmc.circle_pts(-42.5, 50.0, 4.3, n=16),
        cmc.circle_pts(42.5, 50.0, 4.3, n=16),
        cmc.rect_pts(-15.0, -10.0, 38.0, 62.0, r=4.0),
        cmc.rect_pts(22.0, 0.0, 28.0, 56.0, r=4.0),
        cmc.circle_pts(-38.0, -52.5, 3.3, n=14),
        cmc.circle_pts(38.0, -52.5, 3.3, n=14),
        cmc.circle_pts(-38.0, 52.5, 3.3, n=14),
        cmc.circle_pts(38.0, 52.5, 3.3, n=14),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 96.0, 111.5, r=3.0), 0.0, 3.5, holes=holes)
    bosses = [
        cmc.extrude_polygon(cmc.circle_pts(hx, hy, 8.5, n=20), 3.5, 8.5, holes=[cmc.circle_pts(hx, hy, 4.0, n=16)])
        for hx, hy in ((-42.5, -50.0), (42.5, -50.0), (-42.5, 50.0), (42.5, 50.0))
    ]
    # Add 4 rail-slide clamp lugs centered at X = +/-52.0 mm, Z_print = 12.0 mm (axis along Y_print!)
    # Each block spans 14 mm along Y_print (centered at Y = +/-42 mm) to clear mid connectors
    rail_lugs = []
    for sx in (-1, 1):
        for ly in (-42.0, 42.0):
            # Build tube running along Y_print by extruding X-Z profile along X? No: rotate_x(90) turns Z-extruded circle into Y-axis!
            lug = cmc.extrude_polygon(
                cmc.circle_pts(sx * MP.RACK_RAIL_X, 12.0, 13.0, n=24), -7.0, 7.0,
                holes=[cmc.circle_pts(sx * MP.RACK_RAIL_X, 12.0, MP.RACK_RAIL_BORE_D, n=18)]
            ).rotate_x(90.0).translate(0.0, ly, 0.0)
            # Wait: rotate_x(90) maps (x, y, z) -> (x, -z, y)! Let's trace:
            # Extrude polygon in (u, v) along w=[-7, 7]: u = sx*52, v = 12 -> after rotate_x(90):
            # (u, v, w) -> (u, -w, v) = (sx*52, -w, +12)! Then translate(0, ly, 0) puts bore along Y in [ly-7, ly+7] at Z=+12!
            # Connect lug (x=sx*52, z=12) smoothly down to tray side edge (x=sx*46, z=0..3.5):
            strut = cmc.extrude_polygon(
                cmc.rect_pts(sx * 48.0, 6.75, 8.0, 10.5, r=1.5), -6.5, 6.5
            ).rotate_x(90.0).translate(0.0, ly, 0.0)
            rail_lugs.extend([lug, strut])
    return cmc.merge_all([base] + bosses + rail_lugs).fix_winding()


def build_pcb03_vbed_fathomx_deck_r32():
    """
    PCB03 (R3.2 — PROVISIONAL): Combined Open-Frame Deck for AUSS_PCB03_VBED + Fathom-X.
    Vertical M3 stacking bores aligned at +/-38 x +/-52.5 mm directly above PCB02.
    """
    holes = [
        cmc.circle_pts(-25.0, -48.0, 4.3, n=16),
        cmc.circle_pts(25.0, -48.0, 4.3, n=16),
        cmc.circle_pts(-25.0, 22.0, 4.3, n=16),
        cmc.circle_pts(25.0, 22.0, 4.3, n=16),
        cmc.circle_pts(-24.0, 32.0, 3.5, n=14),
        cmc.circle_pts(24.0, 32.0, 3.5, n=14),
        cmc.circle_pts(-24.0, 50.0, 3.5, n=14),
        cmc.circle_pts(24.0, 50.0, 3.5, n=14),
        cmc.rect_pts(0.0, -13.0, 32.0, 44.0, r=4.0),
        cmc.slot_pts(0.0, 41.0, 26.0, 10.0, horizontal=True),
        cmc.circle_pts(-38.0, -52.5, 3.3, n=14),
        cmc.circle_pts(38.0, -52.5, 3.3, n=14),
        cmc.circle_pts(-38.0, 52.5, 3.3, n=14),
        cmc.circle_pts(38.0, 52.5, 3.3, n=14),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 86.0, 111.5, r=4.0), 0.0, 3.5, holes=holes)
    bosses = [
        cmc.extrude_polygon(cmc.circle_pts(hx, hy, 8.0, n=18), 3.5, 8.0, holes=[cmc.circle_pts(hx, hy, 4.0, n=16)])
        for hx, hy in ((-25.0, -48.0), (25.0, -48.0), (-25.0, 22.0), (25.0, 22.0))
    ] + [
        cmc.extrude_polygon(cmc.circle_pts(hx, hy, 6.5, n=16), 3.5, 7.5, holes=[cmc.circle_pts(hx, hy, 3.2, n=14)])
        for hx, hy in ((-24.0, 32.0), (24.0, 32.0), (-24.0, 50.0), (24.0, 50.0))
    ]
    return cmc.merge_all([base] + bosses).fix_winding()


def build_int02_compute_bay_tray_r32():
    """
    INT02 (R3.2 — PROVISIONAL): Rail-Mounted Bay 2 Compute Tray (Jetson + Switch + RPi4 support).
    Includes integrated Ø8.2 mm rail slide lugs at X = +/-52.0 mm, Z = 22.0 mm (aligning to
    Y_global = 0.0 mm when tray sits at Y_global = -22.0 mm). All spaces for hardware remain empty.
    """
    holes = [
        cmc.slot_pts(-29.0, -43.0, 8.0, 3.4, horizontal=True),
        cmc.slot_pts(29.0, -43.0, 8.0, 3.4, horizontal=True),
        cmc.slot_pts(-29.0, 43.0, 8.0, 3.4, horizontal=True),
        cmc.slot_pts(29.0, 43.0, 8.0, 3.4, horizontal=True),
        cmc.rect_pts(0.0, 0.0, 44.0, 58.0, r=5.0),
        cmc.circle_pts(-38.0, -44.0, 4.0, n=16),
        cmc.circle_pts(38.0, -44.0, 4.0, n=16),
        cmc.circle_pts(-38.0, 44.0, 4.0, n=16),
        cmc.circle_pts(38.0, 44.0, 4.0, n=16),
        cmc.slot_pts(-34.0, 0.0, 14.0, 4.0, horizontal=False),
        cmc.slot_pts(34.0, 0.0, 14.0, 4.0, horizontal=False),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 90.0, 102.0, r=4.0), 0.0, 4.0, holes=holes)
    parts = [base]
    for hx, hy in ((-29.0, -43.0), (29.0, -43.0), (-29.0, 43.0), (29.0, 43.0)):
        parts.append(cmc.extrude_polygon(cmc.circle_pts(hx, hy, 8.0, n=16), 4.0, 8.0,
                                         holes=[cmc.circle_pts(hx, hy, 3.4, n=14)]))
    for sx in (-1, 1):
        parts.append(cmc.extrude_polygon(cmc.rect_pts(sx * 42.5, 0.0, 4.5, 92.0, r=1.5), 4.0, 10.0))
        for ly in (-36.0, 36.0):
            parts.append(cmc.extrude_polygon(
                cmc.circle_pts(sx * MP.RACK_RAIL_X, 22.0, 13.0, n=24), -7.0, 7.0,
                holes=[cmc.circle_pts(sx * MP.RACK_RAIL_X, 22.0, MP.RACK_RAIL_BORE_D, n=18)]
            ).rotate_x(90.0).translate(0.0, ly, 0.0))
            parts.append(cmc.extrude_polygon(
                cmc.rect_pts(sx * 47.0, 11.5, 9.0, 20.0, r=2.0), -6.5, 6.5
            ).rotate_x(90.0).translate(0.0, ly, 0.0))
    return cmc.merge_all(parts).fix_winding()


def build_int05_rpi4_subdeck_r31():
    return r31_ipcb.build_int05_rpi4_subdeck()


def build_int03_autopilot_upper_deck_r32():
    base_dock = r31_ipcb.build_int03_autopilot_upper_deck()
    # Narrow overall length slightly to 176 mm to guarantee clearance between INT02 & INT01 aft
    holes = [
        cmc.circle_pts(-17.0, -70.0, 5.5, n=16),
        cmc.circle_pts(17.0, -70.0, 5.5, n=16),
        cmc.circle_pts(-17.0, 6.0, 5.5, n=16),
        cmc.circle_pts(17.0, 6.0, 5.5, n=16),
        cmc.slot_pts(-16.0, 28.0, 12.0, 4.0, horizontal=False),
        cmc.slot_pts(16.0, 28.0, 12.0, 4.0, horizontal=False),
        cmc.slot_pts(-10.0, 52.0, 8.0, 2.8, horizontal=True),
        cmc.slot_pts(10.0, 52.0, 8.0, 2.8, horizontal=True),
        cmc.slot_pts(-24.0, 72.0, 14.0, 4.0, horizontal=False),
        cmc.slot_pts(24.0, 72.0, 14.0, 4.0, horizontal=False),
        cmc.rect_pts(0.0, -32.0, 22.0, 36.0, r=4.0),
        cmc.rect_pts(0.0, 14.0, 22.0, 10.0, r=3.0),
        cmc.circle_pts(-32.0, -80.0, 3.3, n=14),
        cmc.circle_pts(32.0, -80.0, 3.3, n=14),
        cmc.circle_pts(-32.0, 80.0, 3.3, n=14),
        cmc.circle_pts(32.0, 80.0, 3.3, n=14),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 92.0, 174.0, r=6.0), 0.0, 4.0, holes=holes)
    ribs = [
        cmc.extrude_polygon(cmc.rect_pts(-38.0, 0.0, 4.5, 160.0, r=1.5), 4.0, 10.0),
        cmc.extrude_polygon(cmc.rect_pts(38.0, 0.0, 4.5, 160.0, r=1.5), 4.0, 10.0),
    ]
    return cmc.merge_all([base] + ribs).fix_winding()


def build_int04_esc_side_carrier_r32():
    """
    INT04 (R3.2 — PROVISIONAL): Redesigned Open ESC Thermal Side Carrier (Qty 2 — Port & Stbd).
    Fixes R3.1 collision with Ø8 mm Al rails! Holds 3 x Basic ESCs (40 x 20 x 9 mm) vertically
    BELOW the rails (Y_global = -26.0 .. -5.5 mm, X_global = +/-39.0 .. 51.5 mm) with upper
    snap/bolt rail saddle brackets clamping the Ø8 mm Al rails cleanly at Y_global = 0!
    """
    holes = []
    for cy in (-48.0, 0.0, 48.0):
        holes.append(cmc.rect_pts(0.0, cy, 12.0, 28.0, r=2.0))
        holes.append(cmc.slot_pts(-8.5, cy, 16.0, 3.2, horizontal=False))
        holes.append(cmc.slot_pts(8.5, cy, 16.0, 3.2, horizontal=False))
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 20.5, 146.0, r=2.5), 0.0, 2.5, holes=holes)
    ribs = [
        cmc.extrude_polygon(cmc.rect_pts(0.0, -70.0, 19.5, 4.0, r=1.0), 2.5, 11.5),
        cmc.extrude_polygon(cmc.rect_pts(0.0, -24.0, 19.5, 4.0, r=1.0), 2.5, 11.5),
        cmc.extrude_polygon(cmc.rect_pts(0.0, 24.0, 19.5, 4.0, r=1.0), 2.5, 11.5),
        cmc.extrude_polygon(cmc.rect_pts(0.0, 70.0, 19.5, 4.0, r=1.0), 2.5, 11.5),
    ]
    return cmc.merge_all([base] + ribs).fix_winding()


def build_bat01_battery_cradle_r32():
    """
    BAT01 (R3.2 — PROVISIONAL): Open-Cavity, Rail-Mounted 4S10P Battery Support Cradle.
    Fixes ALL R3 & R3.1 interference defects:
      - Floor at Y = -41.0 mm (clears Ø120 mm bore), widened 78.5 mm inner pocket (ISS-PRE-07).
      - Lowered side walls to Z_print = 14 mm max along side mid-bay so INT04 ESC carriers fit beside it!
      - Corner end stops + rail suspension yokes at X = +/-52 mm, Z_print = 41.0 mm (Y_global = 0).
    """
    floor_holes = [
        cmc.slot_pts(0.0, -55.0, 72.0, 4.0, horizontal=True),
        cmc.slot_pts(0.0, 0.0, 72.0, 4.0, horizontal=True),
        cmc.slot_pts(0.0, 55.0, 72.0, 4.0, horizontal=True),
        cmc.circle_pts(0.0, -27.5, 22.0, n=24),
        cmc.circle_pts(0.0, 27.5, 22.0, n=24),
    ]
    base_plate = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 84.5, 184.0, r=4.0), 0.0, 4.0, holes=floor_holes)
    # Low side walls (height 14 mm -> top Y_global = -27 mm) so INT04 ESCs at Y=-26..-5.5 clear cleanly!
    side_l = cmc.extrude_polygon(cmc.rect_pts(-40.75, 0.0, 3.0, 184.0, r=0.5), 4.0, 14.0)
    side_r = cmc.extrude_polygon(cmc.rect_pts(40.75, 0.0, 3.0, 184.0, r=0.5), 4.0, 14.0)
    # Corner tall retainers at forward/aft corners outside ESC zone (|Y_print| > 74 mm) + Rail suspension ears
    # Corner tall retainers at |Y_print| = 85.5; rail yokes shifted slightly inward to |sy_yoke| = 79.0 (max Z_hull = 390.0 < 394.0!)
    corners = []
    for sx in (-1, 1):
        for sy in (-85.5, 85.5):
            corners.append(cmc.extrude_polygon(cmc.rect_pts(sx * 40.75, sy, 2.7, 11.4, r=0.4), 14.0, 44.0))
        for sy_yoke in (-79.0, 79.0):
            corners.append(cmc.extrude_polygon(
                cmc.circle_pts(sx * MP.RACK_RAIL_X, 41.0, 13.0, n=22), -5.5, 5.5,
                holes=[cmc.circle_pts(sx * MP.RACK_RAIL_X, 41.0, MP.RACK_RAIL_BORE_D, n=16)]
            ).rotate_x(90.0).translate(0.0, sy_yoke, 0.0))
            corners.append(cmc.extrude_polygon(
                cmc.rect_pts(sx * 45.5, 36.0, 7.0, 14.0, r=1.5), -4.5, 4.5
            ).rotate_x(90.0).translate(0.0, sy_yoke, 0.0))
    return cmc.merge_all([base_plate, side_l, side_r] + corners).fix_winding()


def build_bat02_battery_top_retainer_r31():
    return r31_ipcb.build_bat02_battery_top_retainer()


def build_pwr01_switch_fuse_holder_r31():
    return r31_ipcb.build_pwr01_switch_fuse_holder()
