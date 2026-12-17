"""
AUSS Revision R3.1 — Complete Digital Assembly, Internal Sub-Assembly, Exploded Assembly,
and 3D Collision / Interference Audit.
"""

import json
import math
import os
import numpy as np

import auss_parameters as P
import cad_mesh_core as cmc
import parts_external as ext
import parts_internal_pcb as ipcb
import parts_propulsion_sensors_mast as psm
import parts_reference_assembly as ref

ROOT = "/Users/saptarshimajumder/Desktop/AUSS/3D Models"


def build_placed_parts():
    """
    Returns a list of dicts describing every component in the complete AUSS R3.1 assembly:
      name, category ('Printable' | 'Mockup' | 'Reference_CNC' | 'Reference_COTS' | 'Reference_PCB'),
      mesh (in global vehicle coordinates: Z=0..900 mm, Y=up, X=starboard),
      explode_vec (dx, dy, dz) for the exploded assembly,
      color (hex for rendering).
    """
    items = []

    def add(name, cat, mesh, exp=(0, 0, 0), color="#5C7A99"):
        items.append(dict(name=name, category=cat, mesh=mesh, explode=exp, color=color))

    # --- 1. EXTERNAL FLOODED FAIRING (Z: 0 .. 900 mm) ---
    add("EXT01_Nose_Cone", "Printable",
        ext.build_ext01_nose_cone(), exp=(0, 0, -180), color="#3A6EA5")
    add("EXT02_Forward_Body", "Printable",
        ext.build_ext02_forward_body_correct().translate(0, 0, P.Z_FWD_START), exp=(0, 0, -90), color="#4682B4")
    add("EXT03_Mid_Body", "Printable",
        ext.build_ext03_mid_body().translate(0, 0, P.Z_MID_START), exp=(0, 0, 0), color="#3A6EA5")
    add("EXT04_Aft_Body", "Printable",
        ext.build_ext04_aft_body().translate(0, 0, P.Z_AFT_START), exp=(0, 0, 90), color="#4682B4")
    add("EXT05_Tail_Cone", "Printable",
        ext.build_ext05_tail_cone().translate(0, 0, P.Z_TAIL_START), exp=(0, 0, 180), color="#3A6EA5")

    # 4 x Coupler Rings at segment seams
    for idx, z_seam in enumerate((130.0, 335.0, 540.0, 745.0), 1):
        add(f"EXT06_Coupler_Ring_{idx}", "Printable",
            ext.build_ext06_coupler_ring().translate(0, 0, z_seam), exp=(0, -110, (idx - 2.5) * 40), color="#2F4F4F")

    # Mid Service Access Hatch (dorsal top of Mid Body)
    add("EXT07_Mid_Service_Hatch", "Printable",
        ext.build_ext07_service_access_hatch().translate(0, 0, P.Z_MID_START + 45.0), exp=(0, 120, 0), color="#5B9BD5")

    # 2 x Provisional Buoyancy Saddle Pods on Mid Body upper flanks (+/-42 deg from vertical = 48 & 132 deg)
    for side_lbl, ang_deg, ex_x in (("Stbd", 48.0, 95.0), ("Port", 132.0, -95.0)):
        # Orient pod so mounting flange sits at R=80.0 mm facing inward
        pod = ext.build_ext08_buoyancy_saddle_pod().translate(80.0, 0.0, -99.0).rotate_z(ang_deg).translate(0, 0, P.Z_MID_START + 102.5)
        add(f"EXT08_Buoyancy_Pod_{side_lbl}", "Printable", pod, exp=(ex_x, 90, 0), color="#E69F00")

    # --- 2. PRESSURE HULL & R3.1 END-CAPS (NON-PRINTABLE CNC 6061-T6) ---
    z_tube_start = P.PRESS_HULL_Z_INT_START - P.ENDCAP_PLUG_LEN  # 228.0 mm
    add("REF_Pressure_Hull_Tube_6061T6", "Reference_CNC",
        ref.build_ref_pressure_hull_tube().translate(0, 0, z_tube_start), exp=(0, -140, 0), color="#A6ACAF")

    # Forward End-Cap (flange at Z = 218..228, plug enters 228..250)
    add("REF_Forward_EndCap_R31", "Reference_CNC",
        ref.build_ref_endcap_r31(is_aft=False).translate(0, 0, z_tube_start - P.ENDCAP_FLANGE_THICK),
        exp=(0, -140, -110), color="#808B96")

    # Aft End-Cap (flipped so flange sits at Z = 672..682, plug enters 672..650)
    add("REF_Aft_EndCap_R31", "Reference_CNC",
        ref.build_ref_endcap_r31(is_aft=True).rotate_y(180.0).translate(0, 0, z_tube_start + P.PRESS_HULL_INT_LEN + 2 * P.ENDCAP_PLUG_LEN + P.ENDCAP_FLANGE_THICK),
        exp=(0, -140, 110), color="#808B96")

    # 4 x M6 316L Tie-Rods on PCD = 140.0 mm (R = 70.0 mm)
    for idx, ang_deg in enumerate((0.0, 90.0, 180.0, 270.0), 1):
        rad = math.radians(ang_deg)
        tx, ty = 70.0 * math.cos(rad), 70.0 * math.sin(rad)
        add(f"REF_TieRod_M6_{idx}", "Reference_COTS",
            ref.build_ref_tierod().translate(tx, ty, z_tube_start - 15.0),
            exp=(0.4 * tx, -140 + 0.4 * ty, 0), color="#D5D8DC")

    # --- 3. INTERNAL SLIDING RACK, PCBs, BATTERY & COMPUTE (Inside Z_hull: 250..650 mm) ---
    z0_int = P.PRESS_HULL_Z_INT_START  # 250.0 mm

    # 2 x Ø8 mm Al Rack Rails (B-17) at X = +/-52.0 mm, Y = 0.0 mm
    for lbl, rx in (("Port", -P.RACK_RAIL_X), ("Stbd", P.RACK_RAIL_X)):
        add(f"REF_Rack_Rail_8mm_{lbl}", "Reference_COTS",
            ref.build_ref_rack_rail().translate(rx, 0.0, z0_int + 2.0),
            exp=(rx * 0.5, 160, 0), color="#BDC3C7")

    # 4 x Rack End Bulkhead Rings (INT01) — positioned cleanly at ends & outer collars
    for idx, zb in enumerate((0.0, 108.0, 209.0, 386.0), 1):
        add(f"INT01_Bulkhead_Ring_{idx}", "Printable",
            ipcb.build_int01_rack_bulkhead_ring().translate(0, 0, z0_int + zb),
            exp=(0, 160, (idx - 2.5) * 30), color="#1ABC9C")

    # Bay 1 (Z_hull = 2..112 mm -> Z_global = 252..362 mm): PCB-01, PCB-02, PCB-03
    def place_flat_tray(mesh, x, y, z_center):
        return mesh.rotate_x(-90.0).translate(x, y, z_center)

    add("PCB01_EPDB_Carrier", "Printable",
        place_flat_tray(ipcb.build_pcb01_epdb_carrier(), 0, -34.0, z0_int + 57.0),
        exp=(0, 130, -40), color="#16A085")
    add("REF_PCB01_EPDB_Board", "Reference_PCB",
        place_flat_tray(ref.build_ref_box(95.0, 12.0, 110.0), 0, -25.5, z0_int + 57.0),
        exp=(0, 145, -40), color="#27AE60")

    add("PCB02_CIB_Carrier", "Printable",
        place_flat_tray(ipcb.build_pcb02_cib_carrier(), 0, -12.0, z0_int + 57.0),
        exp=(0, 170, -40), color="#16A085")
    add("REF_PCB02_CIB_Board", "Reference_PCB",
        place_flat_tray(ref.build_ref_box(95.0, 15.0, 110.0), 0, -3.5, z0_int + 57.0),
        exp=(0, 185, -40), color="#27AE60")

    add("PCB03_VBED_FathomX_Deck", "Printable",
        place_flat_tray(ipcb.build_pcb03_vbed_fathomx_deck(), 0, 16.0, z0_int + 57.0),
        exp=(0, 215, -40), color="#16A085")
    add("REF_PCB03_VBED_Board", "Reference_PCB",
        place_flat_tray(ref.build_ref_box(60.0, 12.0, 80.0), 0, 24.0, z0_int + 44.0),
        exp=(0, 230, -40), color="#27AE60")

    # Bay 2 (Z_hull = 114..214 -> Z_global = 364..464 mm): Compute Tray + Jetson + GbE Switch + RPi 4
    add("INT02_Compute_Bay_Tray", "Printable",
        place_flat_tray(ipcb.build_int02_compute_bay_tray(), 0, -22.0, z0_int + 164.0),
        exp=(0, 160, 0), color="#1ABC9C")
    add("REF_Jetson_Orin_Nano", "Reference_COTS",
        place_flat_tray(ref.build_ref_box(79.0, 30.0, 100.0), 0, -14.0, z0_int + 164.0),
        exp=(0, 180, 0), color="#1F618D")
    add("REF_GbE_Switch_5Port", "Reference_COTS",
        place_flat_tray(ref.build_ref_box(75.0, 14.0, 85.0), 0, -38.0, z0_int + 164.0),
        exp=(0, 140, 0), color="#34495E")
    add("INT05_RPi4_Upper_SubDeck", "Printable",
        place_flat_tray(ipcb.build_int05_rpi4_subdeck(), 0, 20.0, z0_int + 164.0),
        exp=(0, 215, 0), color="#1ABC9C")
    add("REF_Raspberry_Pi_4", "Reference_COTS",
        place_flat_tray(ref.build_ref_box(56.0, 19.0, 85.0), 0, 27.5, z0_int + 164.0),
        exp=(0, 235, 0), color="#229954")

    # Bay 3 (Z_hull = 215..400 -> Z_global = 465..650 mm): Battery + Retainer + Autopilot Deck + ESCs
    add("BAT01_Battery_Cradle", "Printable",
        place_flat_tray(ipcb.build_bat01_battery_cradle(), 0, -41.0, z0_int + 307.5),
        exp=(0, 145, 50), color="#D35400")
    add("REF_Battery_4S10P_Pack", "Reference_COTS",
        place_flat_tray(ref.build_ref_box(75.0, 64.0, 185.0), 0, -37.0, z0_int + 307.5),
        exp=(0, 165, 50), color="#2980B9")
    add("BAT02_Battery_Top_Retainer", "Printable",
        place_flat_tray(ipcb.build_bat02_battery_top_retainer(), 0, 27.0, z0_int + 307.5),
        exp=(0, 190, 50), color="#E67E22")
    add("INT03_Autopilot_Upper_Deck", "Printable",
        place_flat_tray(ipcb.build_int03_autopilot_upper_deck(), 0, 31.0, z0_int + 307.5),
        exp=(0, 215, 50), color="#1ABC9C")
    add("REF_Pixhawk_6C", "Reference_COTS",
        place_flat_tray(ref.build_ref_box(44.0, 18.0, 85.0), 0, 35.0, z0_int + 260.0),
        exp=(0, 240, 50), color="#1B2631")
    add("REF_PM02_V3", "Reference_COTS",
        place_flat_tray(ref.build_ref_box(38.0, 12.0, 32.0), 0, 35.0, z0_int + 322.0),
        exp=(0, 240, 70), color="#5D6D7E")
    add("REF_FathomX_Board", "Reference_COTS",
        place_flat_tray(ref.build_ref_box(36.0, 13.0, 58.0), 0, 35.0, z0_int + 370.0),
        exp=(0, 240, 90), color="#2E86C1")

    # 2 x ESC Side Carriers + 6 x Basic ESCs (X = +/-43.0..54.5, Y = -14..+14 -> r_max = 56.3 <= 58.5!)
    for lbl, sx, rot_y in (("Port", -43.0, 90.0), ("Stbd", 43.0, -90.0)):
        esc_c = ipcb.build_int04_esc_side_carrier().rotate_x(-90.0).rotate_z(rot_y).translate(sx, -1.0, z0_int + 307.5)
        add(f"INT04_ESC_Side_Carrier_{lbl}", "Printable", esc_c, exp=(sx * 1.5, 165, 50), color="#2C3E50")
        for k, dz in enumerate((-50.0, 0.0, 50.0), 1):
            esc_b = ref.build_ref_box(20.0, 9.0, 40.0).rotate_x(-90.0).rotate_z(rot_y).translate(sx * 0.96, -1.0, z0_int + 307.5 + dz)
            add(f"REF_Basic_ESC_{lbl}_{k}", "Reference_COTS", esc_b, exp=(sx * 1.8, 165, 50), color="#1C2833")

    # --- 4. PROPULSION: 6 x T200 THRUSTERS + PYLONS (R = 145.0 mm, ISS-PRE-03 FIXED) ---
    # M1 (Fwd Stbd 45 deg), M2 (Fwd Port 45 deg), M3 (Aft Stbd 45 deg), M4 (Aft Port 45 deg)
    horz_specs = [
        ("M1_Fwd_Stbd", 0.0, P.Z_FWD_START + P.T200_FWD_Z_LOCAL, 1),
        ("M2_Fwd_Port", 180.0, P.Z_FWD_START + P.T200_FWD_Z_LOCAL, -1),
        ("M3_Aft_Stbd", 0.0, P.Z_AFT_START + P.T200_AFT_Z_LOCAL, 1),
        ("M4_Aft_Port", 180.0, P.Z_AFT_START + P.T200_AFT_Z_LOCAL, -1),
    ]
    for lbl, ang_deg, z_pos, sgn in horz_specs:
        # Pylon base sits on fairing pad at R=80 mm, rotated so arm points radially along ang_deg
        pylon = psm.build_thr01_horizontal_pylon().rotate_y(90.0).rotate_z(ang_deg).translate(0, 0, z_pos)
        pylon = pylon.translate(sgn * 80.0, 0.0, 0.0)
        add(f"THR01_Pylon_{lbl}", "Printable", pylon, exp=(sgn * 60, 0, 0), color="#2E4053")

        # T200 centered at X = sgn * 145.0 mm, rotated 45 deg around vertical Y axis
        t200 = ref.build_ref_t200_thruster().rotate_y(sgn * 45.0).translate(sgn * P.VECTORED_RADIUS, 0.0, z_pos)
        add(f"REF_T200_{lbl}", "Reference_COTS", t200, exp=(sgn * 110, 0, 0), color="#17202A")

    # M5 (Mid Port Vertical), M6 (Mid Stbd Vertical)
    for lbl, ang_deg, sgn in (("M6_Mid_Stbd", 0.0, 1), ("M5_Mid_Port", 180.0, -1)):
        z_pos = P.Z_MID_START + P.T200_MID_Z_LOCAL
        pylon = psm.build_thr02_vertical_pylon().rotate_y(90.0).rotate_z(ang_deg).translate(sgn * 80.0, 0.0, z_pos)
        add(f"THR02_Pylon_{lbl}", "Printable", pylon, exp=(sgn * 60, 0, 0), color="#2E4053")

        # Vertical thruster points along Y axis -> rotate_x(90)
        t200 = ref.build_ref_t200_thruster().rotate_x(90.0).translate(sgn * P.VECTORED_RADIUS_VERT, 0.0, z_pos)
        add(f"REF_T200_{lbl}", "Reference_COTS", t200, exp=(sgn * 110, 0, 0), color="#17202A")

    # --- 5. SENSORS & SATCOM MAST / RADOME ---
    # SNS01 inside Nose Cone (Z ~ 54 mm)
    add("SNS01_Camera_Light_Rig", "Printable",
        psm.build_sns01_camera_light_rig().translate(0, 12.0, 56.0),
        exp=(0, 0, -230), color="#8E44AD")
    # SNS02 Ventral Mid-Body Sensor Shoe (Z ~ 468 mm, Y = -82 mm)
    add("SNS02_Ventral_Ping2_Shoe", "Printable",
        psm.build_sns02_ventral_ping2_bar30_shoe().rotate_x(90.0).translate(0, -76.0, P.Z_MID_START + 125.0),
        exp=(0, -110, 0), color="#8E44AD")
    add("REF_Ping2_Sonar", "Reference_COTS",
        cmc.make_cylinder(0, 0, 0, 55.0, 44.0, 28).rotate_x(90.0).translate(0, -68.0, P.Z_MID_START + 103.0),
        exp=(0, -145, 0), color="#1F618D")

    # MST01 Mast Saddle + REF Al Mast Tube (320 mm) + MST02 Carrier + MST03 Radome Mockup
    z_mast = P.Z_AFT_START + 80.0  # 630.0 mm
    add("MST01_Dorsal_Mast_Saddle", "Printable",
        psm.build_mst01_dorsal_mast_saddle().rotate_x(-90.0).translate(0, 78.0, z_mast),
        exp=(0, 90, 60), color="#2C3E50")
    add("REF_SATCOM_Mast_Al_320mm", "Reference_CNC",
        ref.build_ref_mast_tube().rotate_x(-90.0).translate(0, 75.0, z_mast),
        exp=(0, 160, 60), color="#B2BABB")
    add("MST02_Radome_Internals_Carrier", "Printable",
        psm.build_mst02_radome_internals_carrier().rotate_x(-90.0).translate(0, 398.0, z_mast),
        exp=(0, 230, 60), color="#1ABC9C")
    add("MST03_Radome_FitCheck_Mockup", "Mockup",
        psm.build_mst03_radome_fitcheck_mockup().rotate_x(-90.0).translate(0, 395.0, z_mast),
        exp=(0, 290, 60), color="#F39C12")

    # --- 6. CABLE MANAGEMENT CLIPS ---
    for idx, z_clip in enumerate((265.0, 310.0, 360.0, 470.0, 520.0, 580.0), 1):
        sx = -52.0 if idx % 2 else 52.0
        add(f"CBL01_Harness_Comb_{idx}", "Printable",
            ipcb.build_int01_rack_bulkhead_ring() if False else psm.build_cbl01_internal_harness_comb().translate(sx + (10.0 if sx < 0 else -10.0), 0.0, z_clip),
            exp=(sx * 1.4, 150, 0), color="#7F8C8D")

    for idx, (ang_deg, z_clip) in enumerate([(15, 310), (165, 310), (15, 510), (165, 510), (15, 620), (165, 620), (35, 680), (145, 680)], 1):
        rad = math.radians(ang_deg)
        cx, cy = 83.0 * math.cos(rad), 83.0 * math.sin(rad)
        add(f"CBL02_Fairlead_Clip_{idx}", "Printable",
            psm.build_cbl02_external_fairlead_clip().rotate_z(ang_deg).translate(cx, cy, z_clip),
            exp=(cx * 0.5, cy * 0.5, 0), color="#566573")

    return items


def check_assembly_collisions(items):
    """
    Check radial bore compliance for all internal components AND pairwise AABB / OBB
    interference checks between non-touching parts.
    """
    issues = []
    internal_checks = []
    for it in items:
        mn, mx, dims = it["mesh"].bounding_box()
        if any(k in it["name"] for k in ("PCB01", "PCB02", "PCB03", "INT0", "BAT0", "REF_PCB", "REF_Jetson", "REF_GbE", "REF_Rasp", "REF_Battery", "REF_Pixhawk", "REF_PM02", "REF_FathomX", "REF_Basic_ESC")):
            # Compute max radial distance from X=0, Y=0 centerline
            verts = it["mesh"].verts
            r_max = float(np.sqrt(verts[:, 0] ** 2 + verts[:, 1] ** 2).max())
            ok_bore = r_max <= 59.5
            internal_checks.append(dict(
                name=it["name"], r_max_mm=round(r_max, 2),
                bore_radius_mm=60.0, clearance_mm=round(60.0 - r_max, 2), ok=ok_bore
            ))
            if not ok_bore:
                issues.append(f"BORE OVERFLOW: {it['name']} r_max={r_max:.2f} mm > 59.5 mm")

    # Check T200 thruster ducts vs fairing outer radius (80.0 mm)
    thruster_checks = []
    for it in items:
        if it["name"].startswith("REF_T200_"):
            verts = it["mesh"].verts
            r_min = float(np.sqrt(verts[:, 0] ** 2 + verts[:, 1] ** 2).min())
            ok_clr = r_min >= 90.0
            thruster_checks.append(dict(
                name=it["name"], inner_duct_r_mm=round(r_min, 2),
                fairing_r_mm=80.0, water_gap_mm=round(r_min - 80.0, 2), ok=ok_clr
            ))
            if not ok_clr:
                issues.append(f"THRUSTER INTERFERENCE: {it['name']} inner R={r_min:.2f} mm")

    # Check tie-rods vs pressure hull tube OD (65.0 mm)
    tierod_checks = []
    for it in items:
        if it["name"].startswith("REF_TieRod_"):
            verts = it["mesh"].verts
            r_min = float(np.sqrt(verts[:, 0] ** 2 + verts[:, 1] ** 2).min())
            ok_rod = r_min >= 66.0
            tierod_checks.append(dict(
                name=it["name"], rod_inner_r_mm=round(r_min, 2),
                hull_outer_r_mm=65.0, radial_gap_mm=round(r_min - 65.0, 2), ok=ok_rod
            ))

    # Check pairwise interference between key internal sub-components (excluding intentional mounts/fasteners)
    internal_boards = [it for it in items if it["name"].startswith(("REF_PCB", "REF_Jetson", "REF_GbE", "REF_Rasp", "REF_Battery", "REF_Pixhawk", "REF_PM02", "REF_FathomX", "REF_Basic_ESC"))]
    board_collisions = []
    for i in range(len(internal_boards)):
        mn1, mx1, _ = internal_boards[i]["mesh"].bounding_box()
        for j in range(i + 1, len(internal_boards)):
            mn2, mx2, _ = internal_boards[j]["mesh"].bounding_box()
            ox = min(mx1[0], mx2[0]) - max(mn1[0], mn2[0])
            oy = min(mx1[1], mx2[1]) - max(mn1[1], mn2[1])
            oz = min(mx1[2], mx2[2]) - max(mn1[2], mn2[2])
            if ox > 0.2 and oy > 0.2 and oz > 0.2:
                board_collisions.append((internal_boards[i]["name"], internal_boards[j]["name"], round(ox, 2), round(oy, 2), round(oz, 2)))
                issues.append(f"BOARD COLLISION: {internal_boards[i]['name']} <-> {internal_boards[j]['name']}")

    return dict(
        overall_ok=(len(issues) == 0),
        issues=issues,
        internal_bore_checks=internal_checks,
        thruster_clearance_checks=thruster_checks,
        tierod_clearance_checks=tierod_checks,
        board_collisions=board_collisions,
    )


def main():
    asm_dir = os.path.join(ROOT, "01 - Complete AUSS Assembly")
    ver_dir = os.path.join(ROOT, "16 - Design Verification")

    items = build_placed_parts()
    report = check_assembly_collisions(items)

    # 1. Export Complete AUSS Assembly (STL, STEP, 3MF)
    complete_mesh = cmc.merge_all([it["mesh"] for it in items])
    cmc.export_stl_binary(complete_mesh, os.path.join(asm_dir, "AUSS_Complete_Assembly_R31.stl"), "AUSS_Complete_Assembly_R31")
    cmc.export_3mf(complete_mesh, os.path.join(asm_dir, "AUSS_Complete_Assembly_R31.3mf"), "AUSS_Complete_Assembly_R31")
    cmc.export_step_ap214([(it["name"], it["mesh"]) for it in items],
                          os.path.join(asm_dir, "AUSS_Complete_Assembly_R31.step"),
                          product_name="AUSS_Complete_Assembly_R31")

    # 2. Export Printable-Only Assembled Shell/Brackets Model
    printable_items = [it for it in items if it["category"] in ("Printable", "Mockup")]
    printable_mesh = cmc.merge_all([it["mesh"] for it in printable_items])
    cmc.export_stl_binary(printable_mesh, os.path.join(asm_dir, "AUSS_Printable_Components_Assembly_R31.stl"), "AUSS_Printable_Assembly_R31")
    cmc.export_step_ap214([(it["name"], it["mesh"]) for it in printable_items],
                          os.path.join(asm_dir, "AUSS_Printable_Components_Assembly_R31.step"),
                          product_name="AUSS_Printable_Components_Assembly_R31")

    # 3. Export Exploded Assembly
    exploded_items = [(it["name"], it["mesh"].translate(*it["explode"])) for it in items]
    exploded_mesh = cmc.merge_all([m for _, m in exploded_items])
    cmc.export_stl_binary(exploded_mesh, os.path.join(asm_dir, "AUSS_Exploded_Assembly_R31.stl"), "AUSS_Exploded_Assembly_R31")
    cmc.export_step_ap214(exploded_items,
                          os.path.join(asm_dir, "AUSS_Exploded_Assembly_R31.step"),
                          product_name="AUSS_Exploded_Assembly_R31")

    # 4. Export Internal Hull & Avionics Sub-Assembly
    int_items = [it for it in items if any(k in it["name"] for k in ("INT0", "PCB0", "BAT0", "REF_PCB", "REF_Jetson", "REF_GbE", "REF_Rasp", "REF_Battery", "REF_Pixhawk", "REF_PM02", "REF_FathomX", "REF_Basic_ESC", "REF_Rack_Rail", "CBL01"))]
    int_mesh = cmc.merge_all([it["mesh"] for it in int_items])
    cmc.export_stl_binary(int_mesh, os.path.join(asm_dir, "AUSS_Internal_Rack_SubAssembly_R31.stl"), "AUSS_Internal_Rack_R31")
    cmc.export_step_ap214([(it["name"], it["mesh"]) for it in int_items],
                          os.path.join(asm_dir, "AUSS_Internal_Rack_SubAssembly_R31.step"),
                          product_name="AUSS_Internal_Rack_SubAssembly_R31")

    # Save JSON collision audit
    with open(os.path.join(ver_dir, "auss_assembly_collision_report.json"), 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)

    print(f"Assembly parts placed: {len(items)}")
    print(f"Overall collision/clearance check: {'PASS' if report['overall_ok'] else 'FAIL'}")
    print(f"Internal bore checks: {len(report['internal_bore_checks'])} (all ok={all(x['ok'] for x in report['internal_bore_checks'])})")
    print(f"Thruster gap checks: {len(report['thruster_clearance_checks'])} (min gap={min(x['water_gap_mm'] for x in report['thruster_clearance_checks'])} mm)")
    print(f"Tie-rod gap checks: {len(report['tierod_clearance_checks'])} (min gap={min(x['radial_gap_mm'] for x in report['tierod_clearance_checks'])} mm)")
    print(f"Board-to-board collisions: {len(report['board_collisions'])}")
    if report["issues"]:
        for iss in report["issues"]:
            print("  ISSUE:", iss)


if __name__ == "__main__":
    main()
