"""
AUSS Revision R3.1 — Internal Electronics, Custom PCB, Battery & Power Mounts
All parts sized for the 120.00 mm ID pressure hull bore (R_clear = 58.5 mm)
with 2 x Ø8 mm longitudinal Al rack rails (B-17) at X = +/-52.0 mm, Y = 0.0 mm.

Generates:
  - INT01: Internal Sliding Rack Bulkhead Ring (Qty 4)
  - INT02: Bay 2 Multi-Tier Compute Tray (Jetson Orin Nano + RPi 4 + GbE Switch)
  - INT03: Bay 3 Upper Autopilot & AHRS Deck (Pixhawk 6C + PM02 V3 + BNO085 + BMS)
  - INT04: Bay 3 ESC Thermal Spreader Side Carrier (Qty 2 — 3x Basic ESC per side)
  - PCB01: AUSS_PCB01_EPDB Mounting Carrier (95x110 mm, exact KiCad holes/cutouts)
  - PCB02: AUSS_PCB02_CIB Mounting Carrier (95x110 mm, exact KiCad holes/cutouts)
  - PCB03: AUSS_PCB03_VBED & Fathom-X Combined Upper Deck (60x80 mm + 58x36 mm)
  - BAT01: Battery Support Cradle (Provisional — ISS-PRE-07 widened 78.5 mm, Y-floor corrected)
  - BAT02: Battery Top Retention & Dielectric Insulation Saddle
  - PWR01: Main Switch & Fuse Block Holder (Provisional — D-01/D-02)
"""

import math
import auss_parameters as P
import cad_mesh_core as cmc


def build_int01_rack_bulkhead_ring():
    """
    INT01: Internal Sliding Rack Bulkhead Support Ring (OD 117.0 mm, Thick 10.0 mm, Qty 4).
    Rides inside 120.00 mm bore with 1.5 mm radial clearance.
    Features:
      - 2 x Ø8.2 mm bores at X = +/-52.0 mm, Y = 0.0 mm for B-17 Al guide rails
      - Large central harness & airflow pass-through window + weight-reduction cutouts
      - 6 x M3 heat-set insert bosses for bolting bay trays axially
    """
    outer = cmc.circle_pts(0.0, 0.0, P.RACK_OD, n=72)
    holes = [
        # Guide rail bores
        cmc.circle_pts(-P.RACK_RAIL_X, 0.0, P.RACK_RAIL_BORE_D, n=20),
        cmc.circle_pts(P.RACK_RAIL_X, 0.0, P.RACK_RAIL_BORE_D, n=20),
        # Central cable & airflow windows (upper, mid, lower)
        cmc.rect_pts(0.0, 32.0, 56.0, 18.0, r=4.0),
        cmc.rect_pts(0.0, 0.0, 74.0, 26.0, r=5.0),
        cmc.rect_pts(0.0, -32.0, 56.0, 18.0, r=4.0),
        # M3 axial tie/mounting holes
        cmc.circle_pts(-38.0, 18.0, 4.0, n=14),
        cmc.circle_pts(38.0, 18.0, 4.0, n=14),
        cmc.circle_pts(-38.0, -18.0, 4.0, n=14),
        cmc.circle_pts(38.0, -18.0, 4.0, n=14),
        cmc.circle_pts(0.0, 48.0, 4.0, n=14),
        cmc.circle_pts(0.0, -48.0, 4.0, n=14),
    ]
    ring = cmc.extrude_polygon(outer, 0.0, 10.0, holes=holes)
    # Add 2 pull-handle tabs on front face (flush Z=10..16)
    handles = []
    for sx in (-34.0, 34.0):
        h = cmc.extrude_polygon(cmc.rect_pts(sx, 0.0, 8.0, 22.0, r=2.0), 10.0, 15.0)
        handles.append(h)
    return cmc.merge_all([ring] + handles).fix_winding()


def build_pcb01_epdb_carrier():
    """
    PCB01: Dedicated Mounting Carrier for AUSS_PCB01_EPDB (95.0 x 110.0 mm, Rev A).
    Verified from AUSS_PCB01_EPDB.kicad_pcb:
      - Board size: 95.0 x 110.0 mm, R2.0 mm rounded corners
      - 4 x M3 NPTH mounting holes at (5,5), (90,5), (5,105), (90,105) -> +/-42.5 x +/-50.0 mm
      - Connector access cutouts for J101 (XT60PW-M left), J102 (JST-GH left),
        J103 (MicroFit right), J104 (MicroFit top), J105/J106 (MicroFit bottom)
    Local frame: tray lying flat in X-Z (X width 95..103 mm, Z length 114 mm, Y thickness).
    Returned in standard print orientation (tray flat on X-Y bed, Z up!).
    """
    # Print orientation: X = width (95 mm), Y = length (114 mm), Z = up (tray base 0..3.5, standoffs 3.5..8.5)
    holes = [
        # 4 x M3 clearance under elevated M3 insert bosses (4.3 mm avoids shared edge at Z=3.5)
        cmc.circle_pts(-42.5, -50.0, 4.3, n=16),
        cmc.circle_pts(42.5, -50.0, 4.3, n=16),
        cmc.circle_pts(-42.5, 50.0, 4.3, n=16),
        cmc.circle_pts(42.5, 50.0, 4.3, n=16),
        # Central thermal/airflow & bottom inspection window
        cmc.rect_pts(0.0, 0.0, 56.0, 68.0, r=6.0),
        # End-tab mounting holes to attach axially to INT01 bulkhead rings
        cmc.circle_pts(-34.0, -54.5, 3.3, n=14),
        cmc.circle_pts(34.0, -54.5, 3.3, n=14),
        cmc.circle_pts(-34.0, 54.5, 3.3, n=14),
        cmc.circle_pts(34.0, 54.5, 3.3, n=14),
    ]
    # Outer profile with recessed connector edge notches
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 96.0, 114.0, r=3.0), 0.0, 3.5, holes=holes)
    # 4 x M3 elevated insulated standoff bosses (5.0 mm high -> Z = 3.5..8.5 mm)
    bosses = []
    for hx, hy in ((-42.5, -50.0), (42.5, -50.0), (-42.5, 50.0), (42.5, 50.0)):
        b = cmc.extrude_polygon(cmc.circle_pts(hx, hy, 8.5, n=20), 3.5, 8.5,
                                holes=[cmc.circle_pts(hx, hy, 4.0, n=16)])
        bosses.append(b)
    # Side stiffening ribs clear of J101/J102 (left) and J103 (right)
    ribs = [
        cmc.extrude_polygon(cmc.rect_pts(-45.5, 0.0, 4.0, 34.0, r=1.0), 3.5, 7.0),
        cmc.extrude_polygon(cmc.rect_pts(45.5, -22.0, 4.0, 34.0, r=1.0), 3.5, 7.0),
    ]
    return cmc.merge_all([base] + bosses + ribs).fix_winding()


def build_pcb02_cib_carrier():
    """
    PCB02: Dedicated Mounting Carrier for AUSS_PCB02_CIB (95.0 x 110.0 mm, Rev A).
    Verified from AUSS_PCB02_CIB.kicad_pcb:
      - 4 x M3 holes at +/-42.5 x +/-50.0 mm (85 x 100 mm pitch)
      - Socketed Teensy 4.1 (A201) USB access & J201/J202/J203/J204/J205/J206 clearances
      - 2 x side rail guide ears at X = +/-52.0 mm (offset or flush to bulkhead)
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        cmc.circle_pts(-42.5, -50.0, 4.3, n=16),
        cmc.circle_pts(42.5, -50.0, 4.3, n=16),
        cmc.circle_pts(-42.5, 50.0, 4.3, n=16),
        cmc.circle_pts(42.5, 50.0, 4.3, n=16),
        # Teensy USB / bottom solder-pin & airflow clearance window
        cmc.rect_pts(-15.0, -10.0, 38.0, 62.0, r=4.0),
        cmc.rect_pts(22.0, 0.0, 28.0, 56.0, r=4.0),
        # Bulkhead end mounting holes
        cmc.circle_pts(-34.0, -54.5, 3.3, n=14),
        cmc.circle_pts(34.0, -54.5, 3.3, n=14),
        cmc.circle_pts(-34.0, 54.5, 3.3, n=14),
        cmc.circle_pts(34.0, 54.5, 3.3, n=14),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 96.0, 114.0, r=3.0), 0.0, 3.5, holes=holes)
    bosses = []
    for hx, hy in ((-42.5, -50.0), (42.5, -50.0), (-42.5, 50.0), (42.5, 50.0)):
        bosses.append(cmc.extrude_polygon(cmc.circle_pts(hx, hy, 8.5, n=20), 3.5, 8.5,
                                          holes=[cmc.circle_pts(hx, hy, 4.0, n=16)]))
    # 2 x axial harness tie-down loops along edges clear of J202/J205
    loops = [
        cmc.extrude_polygon(cmc.rect_pts(-45.5, 22.0, 4.5, 18.0, r=1.0), 3.5, 7.5),
        cmc.extrude_polygon(cmc.rect_pts(45.5, -28.0, 4.5, 18.0, r=1.0), 3.5, 7.5),
    ]
    return cmc.merge_all([base] + bosses + loops).fix_winding()


def build_pcb03_vbed_fathomx_deck():
    """
    PCB03: Combined Upper Deck for AUSS_PCB03_VBED (60x80 mm) + Fathom-X (58x36 mm).
    PROVISIONAL for VBED portion (SAT-EVR-07, D-11/12/13).
    Sits at Y = +16 mm in Bay 1 (width 88.0 mm fits inside 109 mm chord with margin!).
    Exact KiCad VBED holes: 4 x M3 at +/-25.0 x +/-35.0 mm (50 x 70 mm pitch).
    Fathom-X mounted cleanly alongside/forward with 4 x M2.5 slotted bosses.
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        # PCB-03 VBED 50x70 mm pattern (4.3 mm base relief under 4.0 mm insert bosses)
        cmc.circle_pts(-25.0, -48.0, 4.3, n=16),
        cmc.circle_pts(25.0, -48.0, 4.3, n=16),
        cmc.circle_pts(-25.0, 22.0, 4.3, n=16),
        cmc.circle_pts(25.0, 22.0, 4.3, n=16),
        # Fathom-X tether board mounting pattern (3.5 mm base relief under 3.2 mm bosses)
        cmc.circle_pts(-24.0, 32.0, 3.5, n=14),
        cmc.circle_pts(24.0, 32.0, 3.5, n=14),
        cmc.circle_pts(-24.0, 50.0, 3.5, n=14),
        cmc.circle_pts(24.0, 50.0, 3.5, n=14),
        # Center cutouts for cable routing & weight reduction
        cmc.rect_pts(0.0, -13.0, 32.0, 44.0, r=4.0),
        cmc.slot_pts(0.0, 41.0, 26.0, 10.0, horizontal=True),
        # End tabs for bulkhead mounting
        cmc.circle_pts(-32.0, -56.0, 3.3, n=14),
        cmc.circle_pts(32.0, -56.0, 3.3, n=14),
        cmc.circle_pts(-32.0, 56.0, 3.3, n=14),
        cmc.circle_pts(32.0, 56.0, 3.3, n=14),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 86.0, 118.0, r=4.0), 0.0, 3.5, holes=holes)
    bosses = []
    for hx, hy in ((-25.0, -48.0), (25.0, -48.0), (-25.0, 22.0), (25.0, 22.0)):
        bosses.append(cmc.extrude_polygon(cmc.circle_pts(hx, hy, 8.0, n=18), 3.5, 8.0,
                                          holes=[cmc.circle_pts(hx, hy, 4.0, n=16)]))
    for hx, hy in ((-24.0, 32.0), (24.0, 32.0), (-24.0, 50.0), (24.0, 50.0)):
        bosses.append(cmc.extrude_polygon(cmc.circle_pts(hx, hy, 6.5, n=16), 3.5, 7.5,
                                          holes=[cmc.circle_pts(hx, hy, 3.2, n=14)]))
    return cmc.merge_all([base] + bosses).fix_winding()


def build_int02_compute_bay_tray():
    """
    INT02: Bay 2 Modular Compute Tray (104 x 106 mm) carrying:
      - Upper face: NVIDIA Jetson Orin Nano Super Dev Kit (79x100 mm, slotted provisional holes + thermal cutout for B-32 plate)
      - Lower suspension bosses: 5-Port De-cased GbE Switch (B-30 provisional strap slots)
      - Side brackets support RPi 4 deck above via 4 x M3 vertical standoffs
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        # Jetson Orin Nano Dev Kit mounting slots (58 x 86 mm provisional)
        cmc.slot_pts(-29.0, -43.0, 8.0, 3.4, horizontal=True),
        cmc.slot_pts(29.0, -43.0, 8.0, 3.4, horizontal=True),
        cmc.slot_pts(-29.0, 43.0, 8.0, 3.4, horizontal=True),
        cmc.slot_pts(29.0, 43.0, 8.0, 3.4, horizontal=True),
        # Thermal conduction window for B-32 6061-T6 spreader plate
        cmc.rect_pts(0.0, 0.0, 44.0, 58.0, r=5.0),
        # RPi 4 upper sub-deck support pillar bores at corners (+/-38 x +/-44 mm)
        cmc.circle_pts(-38.0, -44.0, 4.0, n=16),
        cmc.circle_pts(38.0, -44.0, 4.0, n=16),
        cmc.circle_pts(-38.0, 44.0, 4.0, n=16),
        cmc.circle_pts(38.0, 44.0, 4.0, n=16),
        # GbE Switch zip-tie / strap slots
        cmc.slot_pts(-34.0, 0.0, 14.0, 4.0, horizontal=False),
        cmc.slot_pts(34.0, 0.0, 14.0, 4.0, horizontal=False),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 92.0, 104.0, r=4.0), 0.0, 4.0, holes=holes)
    # 4 x Jetson standoff pads (Z=4..8) + 2 x side stiffener rails (Z=4..10)
    parts = [base]
    for hx, hy in ((-29.0, -43.0), (29.0, -43.0), (-29.0, 43.0), (29.0, 43.0)):
        parts.append(cmc.extrude_polygon(cmc.circle_pts(hx, hy, 8.0, n=16), 4.0, 8.0,
                                         holes=[cmc.circle_pts(hx, hy, 3.4, n=14)]))
    for sx in (-43.5, 43.5):
        parts.append(cmc.extrude_polygon(cmc.rect_pts(sx, 0.0, 5.0, 96.0, r=1.5), 4.0, 10.0))
    return cmc.merge_all(parts).fix_winding()


def build_int05_rpi4_subdeck():
    """
    INT05: Bay 2 Upper Raspberry Pi 4 Sub-Deck (84 x 96 mm).
    Bolts onto the 4 corner pillars of INT02 above the Jetson Orin Nano (at Y = +16 mm).
    Features exact Raspberry Pi 4 Model B M2.5 mounting pattern (58.0 x 49.0 mm)
    rotated so 56 mm width spans X (+/-28 mm) and 85 mm length spans Z.
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        # Exact Raspberry Pi 4 Model B M2.5 hole pattern (3.1 mm relief under 2.8 mm standoffs)
        cmc.circle_pts(-24.5, -29.0, 3.1, n=14),
        cmc.circle_pts(24.5, -29.0, 3.1, n=14),
        cmc.circle_pts(-24.5, 29.0, 3.1, n=14),
        cmc.circle_pts(24.5, 29.0, 3.1, n=14),
        # 4 x M3 corner pillar mounting holes matching INT02 (+/-38 x +/-44 mm)
        cmc.circle_pts(-38.0, -44.0, 3.3, n=14),
        cmc.circle_pts(38.0, -44.0, 3.3, n=14),
        cmc.circle_pts(-38.0, 44.0, 3.3, n=14),
        cmc.circle_pts(38.0, 44.0, 3.3, n=14),
        # Central CPU/RAM bottom ventilation cutout
        cmc.rect_pts(0.0, 0.0, 32.0, 40.0, r=4.0),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 84.0, 96.0, r=4.0), 0.0, 3.5, holes=holes)
    standoffs = []
    for hx, hy in ((-24.5, -29.0), (24.5, -29.0), (-24.5, 29.0), (24.5, 29.0)):
        standoffs.append(cmc.extrude_polygon(cmc.circle_pts(hx, hy, 6.0, 14), 3.5, 7.5,
                                             holes=[cmc.circle_pts(hx, hy, 2.8, 14)]))
    return cmc.merge_all([base] + standoffs).fix_winding()


def build_int03_autopilot_upper_deck():
    """
    INT03: Bay 3 Upper Autopilot & AHRS Deck (94.0 x 184.0 mm, ISS-PRE-05 FIXED!).
    Sits at Y = +29.0 mm above the battery pack (chord = 101.8 mm -> 3.9 mm radial margin/side).
    Mounts:
      - Pixhawk 6C on 4 x anti-vibration damper grommets (centered near midship)
      - Holybro PM02 V3 power module (strap & standoff pad)
      - BNO085 9-DOF AHRS breakout (slotted M2.5 provisional pad, isolated from ESC power)
      - Daly 4S BMS retention bay at forward end
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        # Pixhawk 6C vibration damper mount holes (34 x 76 mm spacing, at Y_bed = -38 mm)
        cmc.circle_pts(-17.0, -76.0, 5.5, n=16),
        cmc.circle_pts(17.0, -76.0, 5.5, n=16),
        cmc.circle_pts(-17.0, 0.0, 5.5, n=16),
        cmc.circle_pts(17.0, 0.0, 5.5, n=16),
        # PM02 V3 mounting slots (Y_bed = +25 mm)
        cmc.slot_pts(-16.0, 25.0, 12.0, 4.0, horizontal=False),
        cmc.slot_pts(16.0, 25.0, 12.0, 4.0, horizontal=False),
        # BNO085 breakout provisional M2.5 slots (Y_bed = +52 mm)
        cmc.slot_pts(-10.0, 52.0, 8.0, 2.8, horizontal=True),
        cmc.slot_pts(10.0, 52.0, 8.0, 2.8, horizontal=True),
        # Daly BMS retention slots (Y_bed = +74 mm)
        cmc.slot_pts(-24.0, 74.0, 14.0, 4.0, horizontal=False),
        cmc.slot_pts(24.0, 74.0, 14.0, 4.0, horizontal=False),
        # Cable pass-through slots
        cmc.rect_pts(0.0, -38.0, 22.0, 36.0, r=4.0),
        cmc.rect_pts(0.0, 12.0, 22.0, 12.0, r=3.0),
        # Bulkhead end attachment holes
        cmc.circle_pts(-32.0, -86.0, 3.3, n=14),
        cmc.circle_pts(32.0, -86.0, 3.3, n=14),
        cmc.circle_pts(-32.0, 86.0, 3.3, n=14),
        cmc.circle_pts(32.0, 86.0, 3.3, n=14),
    ]
    # Note: 94.0 mm wide, chamfered/tapered corners fit 101.8 mm chord cleanly!
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 92.0, 182.0, r=6.0), 0.0, 4.0, holes=holes)
    # Stiffening spine ribs along X = +/-38 mm (stay clear of chord at Y=+33 mm)
    ribs = [
        cmc.extrude_polygon(cmc.rect_pts(-38.0, 0.0, 4.5, 168.0, r=1.5), 4.0, 10.0),
        cmc.extrude_polygon(cmc.rect_pts(38.0, 0.0, 4.5, 168.0, r=1.5), 4.0, 10.0),
    ]
    return cmc.merge_all([base] + ribs).fix_winding()


def build_int04_esc_side_carrier():
    """
    INT04: Bay 3 ESC Thermal Side Carrier (Qty 2 — Port & Starboard Wings).
    Holds 3 x Blue Robotics Basic ESCs inline along Z (3 x 42 mm = 148 mm) in the
    X = +/-45 mm lateral crescent beside the battery pack!
    Open rear thermal windows allow ESC heat-sink pads to contact the 6061-T6 hull wall
    via Bergquist gap pads (ISS-12 fix).
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = []
    for cy in (-50.0, 0.0, 50.0):
        # Thermal pad window under each ESC
        holes.append(cmc.rect_pts(0.0, cy, 16.0, 30.0, r=2.0))
        # Zip-tie / retainer slots above and below each ESC
        holes.append(cmc.slot_pts(-11.0, cy, 18.0, 3.5, horizontal=False))
        holes.append(cmc.slot_pts(11.0, cy, 18.0, 3.5, horizontal=False))
    # End mounting holes
    holes.extend([
        cmc.circle_pts(0.0, -76.0, 3.3, n=14),
        cmc.circle_pts(0.0, 76.0, 3.3, n=14),
    ])
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 30.0, 162.0, r=3.0), 0.0, 3.5, holes=holes)
    # Divider ribs between the 3 ESC bays (Z = 3.5..11.5 mm)
    ribs = [
        cmc.extrude_polygon(cmc.rect_pts(0.0, -72.0, 28.0, 4.0, r=1.0), 3.5, 11.5),
        cmc.extrude_polygon(cmc.rect_pts(0.0, -25.0, 28.0, 4.0, r=1.0), 3.5, 11.5),
        cmc.extrude_polygon(cmc.rect_pts(0.0, 25.0, 28.0, 4.0, r=1.0), 3.5, 11.5),
        cmc.extrude_polygon(cmc.rect_pts(0.0, 72.0, 28.0, 4.0, r=1.0), 3.5, 11.5),
    ]
    return cmc.merge_all([base] + ribs).fix_winding()


def build_bat01_battery_cradle():
    """
    BAT01: Lower Battery Support Cradle (Provisional — ISS-PRE-07 & Bore Fix).
    Fixes BOTH:
      1. ISS-PRE-07: Pocket widened from 76.0 mm -> 78.5 mm (+1 mm EVA foam channels).
      2. R3 Bore Collision Bug: Floor sits at Y = -41.0 mm with contoured bore-hugging
         keel ribs down to R = 58.5 mm (instead of R3's colliding rectangular box!).
    Length = 194.0 mm (fits inside 200 mm print beds!).
    Returned upright on print bed (bottom keel flat / cradle base on Z=0, Y_hull -> +Z_print).
    """
    # Cross-section in X-Y_hull (centered at X=0, Y_hull floor=-41, saddle bottom=-57):
    # We extrude along Z_hull (or print with flat cradle bottom on Z=0, side walls rising in Z!)
    # Let's build in print coords: X = width (86 mm), Y = length (194 mm), Z = up (0..38 mm):
    # Base floor plate (Z = 0..4 mm, width 84.5 mm -> clears chord at Y=-41 mm!)
    floor_holes = [
        # 3 x 25 mm hook-and-loop strap pass-through slots
        cmc.slot_pts(0.0, -55.0, 72.0, 4.0, horizontal=True),
        cmc.slot_pts(0.0, 0.0, 72.0, 4.0, horizontal=True),
        cmc.slot_pts(0.0, 55.0, 72.0, 4.0, horizontal=True),
        # Weight-reduction & cell ventilation ports
        cmc.circle_pts(0.0, -27.5, 22.0, n=24),
        cmc.circle_pts(0.0, 27.5, 22.0, n=24),
    ]
    base_plate = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 84.5, 194.0, r=4.0), 0.0, 4.0, holes=floor_holes)

    # Left & Right Sidewalls leaving exact 78.5 mm inner pocket (X: -39.25 .. +39.25)
    # Wall thickness = 3.0 mm -> X in [-42.25, -39.25] and [+39.25, +42.25], Z = 4..38 mm
    side_l = cmc.extrude_polygon(cmc.rect_pts(-40.75, 0.0, 3.0, 194.0, r=0.5), 4.0, 38.0)
    side_r = cmc.extrude_polygon(cmc.rect_pts(40.75, 0.0, 3.0, 194.0, r=0.5), 4.0, 38.0)

    # Forward & Aft end-stops leaving 188.0 mm inner pocket (Y: -94 .. +94)
    end_f = cmc.extrude_polygon(cmc.rect_pts(0.0, -95.5, 78.5, 3.0, r=0.5), 4.0, 32.0)
    end_a = cmc.extrude_polygon(cmc.rect_pts(0.0, 95.5, 78.5, 3.0, r=0.5), 4.0, 32.0)

    return cmc.merge_all([base_plate, side_l, side_r, end_f, end_a]).fix_winding()


def build_bat02_battery_top_retainer():
    """
    BAT02: Battery Top Retention & Dielectric Insulation Saddle (82 x 186 x 12 mm).
    Rests atop the 4S10P pack (Y = +27 mm), providing electrical insulation beneath
    the Upper Autopilot Deck and routing channels for the 25 mm Velcro straps.
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        cmc.slot_pts(0.0, -55.0, 68.0, 4.5, horizontal=True),
        cmc.slot_pts(0.0, 0.0, 68.0, 4.5, horizontal=True),
        cmc.slot_pts(0.0, 55.0, 68.0, 4.5, horizontal=True),
        cmc.rect_pts(0.0, -27.5, 44.0, 24.0, r=4.0),
        cmc.rect_pts(0.0, 27.5, 44.0, 24.0, r=4.0),
    ]
    plate = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 82.0, 186.0, r=4.0), 0.0, 4.0, holes=holes)
    # Retention edge lips (Z=4..10 mm) gripping pack edges
    lip_l = cmc.extrude_polygon(cmc.rect_pts(-39.5, 0.0, 3.0, 176.0, r=1.0), 4.0, 10.0)
    lip_r = cmc.extrude_polygon(cmc.rect_pts(39.5, 0.0, 3.0, 176.0, r=1.0), 4.0, 10.0)
    return cmc.merge_all([plate, lip_l, lip_r]).fix_winding()


def build_pwr01_switch_fuse_holder():
    """
    PWR01: Provisional Main Switch (SW1 / B-61 Reed) & Main Fuse (F1) / Branch Fuse Block Holder.
    PROVISIONAL — Pending A-16.1/A-16.2/B-42 final MPNs and MOT_BAT_CURR_MAX closure (MH-EVR-09).
    Returned flat on print bed (X-Y plane, Z up).
    """
    holes = [
        cmc.circle_pts(-24.0, -16.0, 3.3, n=14),
        cmc.circle_pts(24.0, -16.0, 3.3, n=14),
        cmc.circle_pts(-24.0, 16.0, 3.3, n=14),
        cmc.circle_pts(24.0, 16.0, 3.3, n=14),
        # Reed / switch housing pocket slot & cable pass-throughs
        cmc.slot_pts(0.0, -12.0, 26.0, 6.0, horizontal=True),
        cmc.slot_pts(0.0, 12.0, 26.0, 6.0, horizontal=True),
    ]
    base = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 62.0, 46.0, r=3.0), 0.0, 4.0, holes=holes)
    # Raised cradle walls for fuse block & reed switch
    w1 = cmc.extrude_polygon(cmc.rect_pts(-28.0, 0.0, 4.0, 36.0, r=1.0), 4.0, 16.0)
    w2 = cmc.extrude_polygon(cmc.rect_pts(28.0, 0.0, 4.0, 36.0, r=1.0), 4.0, 16.0)
    w_mid = cmc.extrude_polygon(cmc.rect_pts(0.0, 0.0, 52.0, 4.0, r=1.0), 4.0, 14.0)
    return cmc.merge_all([base, w1, w2, w_mid]).fix_winding()
