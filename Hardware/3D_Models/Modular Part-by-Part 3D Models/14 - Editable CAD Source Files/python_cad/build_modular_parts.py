"""
AUSS Modular Part-by-Part Builder & Segregation Pipeline (36 Unique Parts / 70 Printed Pcs)
strictly enforces:
  - Naming convention: AUSS_<Part-ID>_<Part-Name>_<Revision>.<ext>
  - Approved printable parts ONLY (21 designs / 47 pcs) placed into:
      11 - Individual Print Ready STL Files/
      12 - Individual STEP Files/
      13 - Individual 3MF Files/
  - Provisional & Engineering-Review-Required parts (15 designs / 23 pcs) segregated into:
      21 - Provisional Parts - DO NOT PRINT/ (STL/, STEP/, 3MF/)
  - Re-imports every STL, STEP, and 3MF to check units, bounding envelope, watertightness,
    non-manifoldness, hollow open cavities, and printer bed compatibility (250x220x250 & 300x300x300).
"""

import json
import os
import shutil
import zipfile
import xml.etree.ElementTree as ET
import numpy as np

import modular_parameters as MP
import cad_mesh_core as cmc
import modular_parts_external as mext
import modular_parts_internal_pcb as mipcb
import modular_parts_mounts_accessories as mpsm

MOD_ROOT = "/Users/saptarshimajumder/Desktop/AUSS/3D Models/Modular Part-by-Part 3D Models"


def get_modular_catalog():
    """Returns exact 36-part modular inventory with status, R3.1->R3.2 change tracking, and specs."""
    return [
        # (part_id, part_name, rev, cat_folder, mod_status, qty, mat, approved, priority, builder, print_orient, install_orient, supports, layer_h, walls, infill, fasteners, deps, remarks)
        ("EXT01", "Fairing_Nose_Cone", "R32", "03 - External Body Sections", "Modified", 1, "ASA", True,
         "Priority 3 — External Structural Prototype", mext.build_ext01_nose_cone_r32,
         "Rear mating ring down on bed (Z=0), nose up", "Forward nose tip Z=0..140 mm",
         "Tree supports under side flood slots; 8 mm brim", 0.20, 5, "100% / 5 walls",
         "8x M3x8 SS screws into brass heat-set inserts", "EXT02, EXT06, SNS01",
         "Hollow flooded nose bay; fixed 8x M3 lugs @ 22.5+45k deg aligned to EXT06 & closed tip dome Z=4..140"),

        ("EXT02", "Fairing_Forward_Body", "R32", "03 - External Body Sections", "Modified", 1, "ASA", True,
         "Priority 3 — External Structural Prototype", mext.build_ext02_forward_body_r32,
         "Male spigot end down on bed (Z=0)", "Forward hull jacket Z=140..345 mm",
         "None (45-deg self-supporting chamfers) + 8 mm brim", 0.20, 5, "100% walls",
         "16x M4 brass inserts (THR01 pads) + 16x M3 seam bores", "EXT01, EXT03, EXT06, THR01",
         "Fixed flush X=+/-80.0 mm pylon seats (no 8 mm overlap) + 8x M3 seam holes matching EXT06"),

        ("EXT03", "Fairing_Mid_Body", "R32", "03 - External Body Sections", "Modified", 1, "ASA", True,
         "Priority 3 — External Structural Prototype", mext.build_ext03_mid_body_r32,
         "Male spigot end down on bed (Z=0)", "Mid hull jacket Z=345..550 mm",
         "Minimal supports under dorsal hatch lip + 8 mm brim", 0.20, 5, "100% walls",
         "8x M4 inserts (THR02) + 6x M4 inserts (EXT08A rails) + 4x M3 hatch inserts", "EXT02, EXT04, EXT06, EXT07, SNS02, THR02",
         "Flush X=+/-80.0 mm pylon pads, dorsal hatch M3 insert bosses & open ventral sonar port"),

        ("EXT04", "Fairing_Aft_Body", "R32", "03 - External Body Sections", "Modified", 1, "ASA", True,
         "Priority 3 — External Structural Prototype", mext.build_ext04_aft_body_r32,
         "Male spigot end down on bed (Z=0)", "Aft hull jacket Z=550..755 mm",
         "Minimal supports under Ø26 mm mast bore + 8 mm brim", 0.20, 5, "100% walls",
         "8x M4 inserts (THR01) + 4x M4 inserts (MST01 mast pad)", "EXT03, EXT05, EXT06, THR01, MST01",
         "Flush pylon & mast seats @ R=80.0 mm + PCD 140 tie-rod relief + 8x seam holes"),

        ("EXT05", "Fairing_Tail_Cone", "R32", "03 - External Body Sections", "Modified", 1, "ASA", True,
         "Priority 3 — External Structural Prototype", mext.build_ext05_tail_cone_r32,
         "Forward spigot ring down on bed (Z=0), tail up", "Aft tail Z=755..900 mm",
         "Tree supports under aft grille bridges + 8 mm brim", 0.20, 5, "100% walls",
         "8x M3 seam bores @ Z=5 matching EXT06 + PCD 140 M6 nut wrench windows", "EXT04, EXT06",
         "Open tail cone for aft penetrators, VBE tether, & wrench access"),

        ("EXT06", "Fairing_Coupler_Ring", "R31", "08 - Joining and Assembly Components", "Retained", 4, "PETG-CF", True,
         "Priority 3 — External Structural Prototype", mext.build_ext06_coupler_ring_r31,
         "Flat annular face on bed (Z=0)", "Concentric internal seam collars Z=130, 335, 540, 745 mm",
         "None", 0.20, 6, "80% Gyroid",
         "8x M3 brass heat-set inserts per ring (32 total)", "EXT01..EXT05",
         "Retained from R3.1; 4x Ø7.2 mm tie-rod bores (PCD 140) & 8x M3 seam holes @ 22.5+45k deg"),

        ("EXT07", "Mid_Service_Access_Hatch", "R32", "03 - External Body Sections", "Modified", 1, "ASA", True,
         "Priority 3 — External Structural Prototype", mext.build_ext07_service_access_hatch_r32,
         "Convex outer surface UP / edges anchored w/ tree support + brim", "Dorsal top Mid Body Z=390..504 mm",
         "Touching buildplate supports under curved overhang", 0.16, 4, "100% Solid",
         "4x M3x10 mm 316L SHCS into EXT03 bosses", "EXT03",
         "Removable inspection cover for mid-ship penetrators & purge valve without fairing tear-down"),

        ("EXT08A", "Buoyancy_Pod_Base_Tray", "R32", "03 - External Body Sections", "Subdivided & Modified", 2, "ASA", False,
         "On Hold — Engineering Review Required", mext.build_ext08a_buoyancy_pod_base,
         "Flat saddle back down on bed (Z=0), pocket opening up", "Port/Stbd dorsal flanks of EXT03 @ +/-42 deg",
         "None", 0.20, 5, "60% Gyroid",
         "3x M4x14 mm SS screws per pod to EXT03 rails + 6x M3 lid inserts", "EXT03, EXT08B, Syntactic Foam B-21",
         "PROVISIONAL (ISS-PRE-04): Subdivided from solid R3.1 EXT08 into open hollow syntactic-foam tray! Hold until foam crush test"),

        ("EXT08B", "Buoyancy_Pod_Top_Cover", "R32", "03 - External Body Sections", "New Subdivision", 2, "ASA", False,
         "On Hold — Engineering Review Required", mext.build_ext08b_buoyancy_pod_cover,
         "Flat bottom rim down on bed (Z=0), dome ridge up", "Bolts onto EXT08A enclosing foam blocks",
         "None", 0.20, 4, "50% Gyroid",
         "6x M3x10 mm SS SHCS per cover into EXT08A inserts", "EXT08A, Syntactic Foam B-21",
         "PROVISIONAL: Removable aerodynamic top cover allowing syntactic foam insertion & ballast tuning"),

        ("INT01", "Rack_End_U_Frame", "R32", "04 - Internal Mechanical Structures", "Modified", 2, "PETG", True,
         "Priority 2 — Non-Critical Internal Mounts", mipcb.build_int01_rack_end_frame_r32,
         "Flat U-face down on bed (Z=0)", "Forward (Z_hull=0..6) & Aft (Z_hull=394..400) rail frames",
         "None", 0.20, 5, "60% Gyroid",
         "2x Ø8x396 mm Al rails + 4x M3 rail set screws", "Ø8 mm Al Rails B-17",
         "Open horseshoe frame avoids R3.1 Bay 1/Bay 3 axial collision while tying both Ø8 mm rails solidly"),

        ("INT02", "Compute_Bay_Tray", "R32", "04 - Internal Mechanical Structures", "Modified", 1, "PETG", False,
         "Priority 2 — Non-Critical Internal Mounts (Provisional)", mipcb.build_int02_compute_bay_tray_r32,
         "Flat tray bottom down on bed (Z=0)", "Bay 2 lower compute deck @ Y=-22 mm, Z_hull=114..216",
         "None (rail lugs self-supporting)", 0.20, 5, "60% Gyroid",
         "4x M3 Jetson screws + 4x M3x38 mm hex standoffs (INT05) + rail clamps", "INT05, Jetson Orin Nano, GbE Switch",
         "PROVISIONAL: Open cavity tray w/ Ø8 mm rail lugs & B-32 thermal cutout. Verify physical B-32 plate & B-30 switch"),

        ("INT03", "Autopilot_Upper_Deck", "R32", "04 - Internal Mechanical Structures", "Modified", 1, "PETG", False,
         "Priority 2 — Non-Critical Internal Mounts (Provisional)", mipcb.build_int03_autopilot_upper_deck_r32,
         "Flat deck bottom down on bed (Z=0)", "Bay 3 upper deck @ Y=+31 mm above battery",
         "None", 0.20, 5, "60% Gyroid",
         "4x M3 standoffs + Pixhawk rubber dampers + BNO085/PM02 straps", "BAT01/02, Pixhawk 6C, PM02, BNO085",
         "PROVISIONAL: 92x174 mm narrowed deck (ISS-PRE-05); measure BNO085 & Daly 4S BMS footprint before final print"),

        ("INT04", "ESC_Thermal_Side_Carrier", "R32", "04 - Internal Mechanical Structures", "Modified", 2, "PETG", False,
         "Priority 2 — Non-Critical Internal Mounts (Provisional)", mipcb.build_int04_esc_side_carrier_r32,
         "Open side carrier flat on bed (Z=0)", "Bay 3 lower Port/Stbd flanks Y=-26..-5.5 mm, X=+/-39..50.5 mm",
         "None", 0.20, 4, "60% Gyroid",
         "6x small cable ties + M3 attach screws to BAT01 end frames", "BAT01, 6x Basic ESCs",
         "PROVISIONAL: Relocated below Ø8 mm rails (fixes R3.1 rail collision!); thermal pad windows face hull bore"),

        ("INT05", "RPi4_Upper_SubDeck", "R31", "04 - Internal Mechanical Structures", "Retained", 1, "PETG", True,
         "Priority 2 — Non-Critical Internal Mounts", mipcb.build_int05_rpi4_subdeck_r31,
         "Flat tray down on bed (Z=0), standoffs up", "Bay 2 upper sub-deck @ Y=+20 mm above Jetson",
         "None", 0.20, 4, "50% Gyroid",
         "4x M2.5x6 mm nylon screws (Pi 4) + 4x M3x38 mm F-F standoffs (to INT02)", "INT02, Raspberry Pi 4",
         "Retained R3.1; exact RPi 4 58x49 mm M2.5 holes + central CPU cooling window; zero Pi4 solid fused"),

        ("PCB01", "PCB01_EPDB_Carrier", "R32", "06 - PCB and Electronics Mounts", "Modified", 1, "PETG", True,
         "Priority 2 — Non-Critical Internal Mounts", mipcb.build_pcb01_epdb_carrier_r32,
         "Flat tray face down on bed (Z=0), standoffs up", "Bay 1 bottom carrier @ Y=-34 mm, Z_hull=2..113.5",
         "None", 0.20, 4, "50% Gyroid",
         "4x M3x8 mm screws (EPDB) + 4x M3x18 mm hex standoffs (to PCB02)", "PCB02, AUSS_PCB01_EPDB",
         "Exact KiCad Rev A 85x100 mm M3 pattern & connector clearance; added aligned stacking lugs to PCB02"),

        ("PCB02", "PCB02_CIB_Carrier", "R32", "06 - PCB and Electronics Mounts", "Modified", 1, "PETG", True,
         "Priority 2 — Non-Critical Internal Mounts", mipcb.build_pcb02_cib_carrier_r32,
         "Flat tray face down on bed (Z=0), rail lugs up", "Bay 1 middle backbone @ Y=-12 mm, Z_hull=2..113.5",
         "None (rail bores round up vertically on Z=12)", 0.20, 5, "60% Gyroid",
         "4x M3x8 mm screws (CIB) + M3 rail set screws + vertical standoffs", "PCB01, PCB03, AUSS_PCB02_CIB",
         "Exact KiCad Rev A 85x100 mm M3 + Teensy USB/pin cutout + integrated Ø8.2 mm rail slide lugs"),

        ("PCB03", "PCB03_VBED_FathomX_Deck", "R32", "06 - PCB and Electronics Mounts", "Modified", 1, "PETG", False,
         "Priority 2 — Non-Critical Internal Mounts (Provisional)", mipcb.build_pcb03_vbed_fathomx_deck_r32,
         "Flat deck face down on bed (Z=0), standoffs up", "Bay 1 upper deck @ Y=+16 mm above CIB",
         "None", 0.20, 4, "50% Gyroid",
         "4x M3 (VBED) + 4x M2.5 (Fathom-X) + 4x M3x24 mm standoffs (to PCB02)", "PCB02, AUSS_PCB03_VBED",
         "PROVISIONAL: Exact KiCad 50x70 mm M3 bores + vertical lugs to PCB02; held for VBED SAT-EVR-07 closure"),

        ("BAT01", "Battery_Support_Cradle", "R32", "05 - Battery and Power Mounts", "Modified", 1, "PETG", False,
         "Priority 2 — Non-Critical Internal Mounts (Provisional)", mipcb.build_bat01_battery_cradle_r32,
         "Bottom cradle plate flat on bed (Z=0), walls up", "Bay 3 lower @ Y=-41 mm, Z_hull=214..398 mm",
         "None", 0.20, 5, "50% Gyroid",
         "3x 25 mm hook-and-loop straps + Ø8 mm rail suspension yokes", "BAT02, INT04, 4S10P Pack",
         "PROVISIONAL (ISS-PRE-07 + R31-NEW-02): Open cavity 78.5 mm wide @ Y=-41 mm w/ rail yokes & lowered side walls clearing INT04; measure 4S10P pack first"),

        ("BAT02", "Battery_Top_Retainer_Saddle", "R31", "05 - Battery and Power Mounts", "Retained", 1, "PETG", False,
         "Priority 2 — Non-Critical Internal Mounts (Provisional)", mipcb.build_bat02_battery_top_retainer_r31,
         "Flat dielectric plate down on bed (Z=0)", "Atop 4S10P battery pack @ Y=+27 mm (under INT03)",
         "None", 0.20, 4, "50% Gyroid",
         "3x 25 mm Velcro straps shared with BAT01", "BAT01, INT03, 4S10P Pack",
         "PROVISIONAL: Retained R3.1 open strap saddle & electrical barrier; verify final 4S10P cell pack height"),

        ("PWR01", "Main_Switch_Fuse_Holder", "R31", "05 - Battery and Power Mounts", "Retained", 1, "PETG", False,
         "On Hold — Engineering Review Required", mipcb.build_pwr01_switch_fuse_holder_r31,
         "Flat plate down on bed (Z=0)", "Adjacent to Bay 1/3 internal rail harness",
         "None", 0.20, 4, "60% Gyroid",
         "4x M3 screws + zip-ties", "A-16.1/A-16.2/B-42 Switch & Fuse",
         "PROVISIONAL / ON HOLD: Open cradle retained; pending D-01/D-02 MPN selection"),

        ("THR01", "T200_Horizontal_Pylon_Bracket", "R32", "07 - External Hardware Mounts", "Modified", 4, "PETG-CF", False,
         "On Hold — Engineering Review Required", mpsm.build_thr01_horizontal_pylon_r32,
         "4-bolt base flange flat on bed (Z=0), arm up", "M1/M2 (@ Z=235) & M3/M4 (@ Z=660) flush at X=+/-80 mm -> R=172 mm",
         "Optional touching-bed support under 45-deg overhang", 0.16, 8, "100% Rectilinear",
         "4x M4x16 SS (fairing) + 4x M3 brass inserts (T200)", "EXT02, EXT04, Blue Robotics T200",
         "HOLD (Structural Review): R=172 mm avoids canted collision (16.69 mm gap); added open 6.8 mm U-slot for uncut T200 tether"),

        ("THR02", "T200_Vertical_Pylon_Bracket", "R32", "07 - External Hardware Mounts", "Modified", 2, "PETG-CF", False,
         "On Hold — Engineering Review Required", mpsm.build_thr02_vertical_pylon_r32,
         "4-bolt base flange flat on bed (Z=0), arm up", "M5 Port & M6 Stbd on EXT03 @ Z=447.5 mm -> R=145 mm",
         "Touching-bed support under 90-deg pad overhang", 0.16, 8, "100% Rectilinear",
         "4x M4x16 SS (fairing) + 4x M3 brass inserts (T200)", "EXT03, Blue Robotics T200",
         "HOLD (Structural Review): Flush X=+/-80 mm base + added open 6.8 mm U-slot for uncut T200 cable"),

        ("SNS01", "Forward_Camera_Light_Rig", "R32", "07 - External Hardware Mounts", "Modified", 1, "PETG-CF", False,
         "On Hold — Engineering Review Required", mpsm.build_sns01_camera_light_rig_r32,
         "Flat plate down on bed (Z=0), collars up", "Inside open EXT01 bay @ Z=80 mm (zero wall contact)",
         "None", 0.20, 5, "60% Gyroid",
         "6x M3x10 mm SS screws", "EXT01, DWE exploreHD 3.0, 2x Lumen LEDs",
         "PROVISIONAL (ISS-PRE-08 / MH-EVR-32): Narrowed 90 mm width & X=+/-32 mm lights fix R3.1 nose wall interference!"),

        ("SNS02", "Ventral_Ping2_Bar30_Shoe", "R31", "07 - External Hardware Mounts", "Retained", 1, "PETG", True,
         "Priority 2 — Non-Critical Internal Mounts", mpsm.build_sns02_ventral_ping2_bar30_shoe_r31,
         "Flat mounting face on bed (Z=0), protective skids up", "EXT03 ventral keel Y=-76 mm, Z=422..518 mm",
         "None", 0.20, 5, "80% Gyroid",
         "4x M3x12 mm SS screws + Ping2/Bar30 collars", "EXT03, Ping2 Altimeter, Bar30, PMW3901",
         "Retained R3.1; open acoustic & optical windows with protective skid rails"),

        ("SNS03", "FLS_SSS_Modular_Bracket", "R31", "07 - External Hardware Mounts", "Retained", 1, "PETG-CF", False,
         "On Hold — Engineering Review Required", mpsm.build_sns03_fls_sss_bracket_r31,
         "Slotted base flat on bed (Z=0), saddles up", "Modular ventral/chin sonar mount (provisional)",
         "None", 0.20, 6, "80% Gyroid",
         "4x M4 screws + Ø50 mm clamp hardware", "C-04 FLS/SSS Candidate",
         "PROVISIONAL / ON HOLD (MH-EVR-31): Retained pending sonar selection"),

        ("MST01", "Dorsal_Mast_Saddle_Clamp", "R32", "07 - External Hardware Mounts", "Modified", 1, "PETG-CF", True,
         "Priority 3 — External Structural Prototype", mpsm.build_mst01_dorsal_mast_saddle_r32,
         "Flange flat on bed (Z=0), split collar up", "EXT04 dorsal boss @ Y=+80 mm, Z=630 mm",
         "None", 0.16, 6, "100% Solid",
         "4x M4x16 mm (fairing) + 2x M4x20 mm pinch bolts + locknuts", "EXT04, Al 6061 Ø25x320 mm Mast A-23",
         "Upgraded to true split-jaw C-collar (4.5 mm pinch slit) for mechanical clamping of Ø25 mm mast"),

        ("MST02", "Radome_Internals_Carrier", "R31", "07 - External Hardware Mounts", "Retained", 1, "PETG", True,
         "Priority 2 — Non-Critical Internal Mounts", mpsm.build_mst02_radome_internals_carrier_r31,
         "Flat disc bottom down on bed (Z=0), bridge up", "Inside Ø70 mm ID GRP Radome atop mast",
         "Small tree support under GNSS top bridge", 0.16, 4, "50% Gyroid",
         "4x M2.5 screws (RockBLOCK) + GNSS adhesive/clips", "GRP Radome A-21, RockBLOCK 9603",
         "Retained R3.1; resized Ø66 mm empty carrier matching MH-EVR-17 GRP radome"),

        ("MST03", "Radome_FitCheck_Mockup", "R31", "21 - Provisional Parts - DO NOT PRINT", "Retained", 1, "ASA", False,
         "Priority 1 — Verification and Fit Checking", mpsm.build_mst03_radome_fitcheck_mockup_r31,
         "Open base rim down on bed (Z=0), dome up", "FIT-CHECK MOCK-UP ON MAST TOP (NOT SUBMERSIBLE)",
         "None (hemisphere inside closes <45 deg near cap)", 0.20, 4, "50% Gyroid",
         "Slip fit onto Ø25x320 mm mast & MST02", "MST02, RockBLOCK 9603",
         "FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED. Placed in Folder 21 so FDM print is never submerged!"),

        ("CBL01", "Internal_Harness_Comb_Clip", "R32", "09 - Cable Management Components", "Modified", 6, "PETG", True,
         "Priority 2 — Non-Critical Internal Mounts", mpsm.build_cbl01_internal_harness_comb_r32,
         "Flat face down on bed (Z=0)", "Snaps laterally onto Ø8 mm Al rails (3x Port, 3x Stbd)",
         "None", 0.20, 4, "80% Solid",
         "Snap-fit onto Ø8.0 mm rod (B-17) + small zip-ties", "Ø8 mm Al Rails B-17",
         "Upgraded with 5.6 mm C-snap jaw so clips snap onto assembled rails radially; fixed Port/Stbd placement"),

        ("CBL02", "External_Fairlead_Clip", "R32", "09 - Cable Management Components", "Modified", 8, "ASA", True,
         "Priority 2 — Non-Critical Internal Mounts", mpsm.build_cbl02_external_fairlead_clip_r32,
         "Flat foot down on bed (Z=0), open U-mouth up", "Bolted flush outside R=80 mm fairing skin",
         "None", 0.20, 4, "100% Solid",
         "1x M3x8 mm screw per clip + zip-tie loop", "EXT02, EXT03, EXT04",
         "Upgraded with flush exterior mounting foot & 4.8 mm open snap mouth (fixes R3.1 skin clipping!)"),

        ("CBL03", "TieRod_Isolating_Bushing", "R31", "08 - Joining and Assembly Components", "Retained", 8, "PETG / PA6", True,
         "Priority 1 — Verification and Fit Checking", mpsm.build_cbl03_tierod_isolating_bushing_r31,
         "Flange down on bed (Z=0), shoulder sleeve up", "PCD 140.0 mm M6 holes on CNC End-Caps",
         "None", 0.12, 4, "100% Solid",
         "M6 316L Tie-Rods (B-04)", "REF End-Caps, M6 Tie-Rods",
         "Retained R3.1 fit-check bushings (use CNC PTFE/PA66 B-05 + Tef-Gel for operational build)"),

        ("FIX01", "Vehicle_Assembly_Cradle_Stand", "R31", "10 - Assembly Fixtures and Accessories", "Retained", 2, "PLA / PETG", True,
         "Priority 4 — Assembly and Maintenance Accessories", mpsm.build_fix01_vehicle_assembly_cradle_r31,
         "Side face down on bed (Z=0), U-cradle in X-Y plane", "Workshop bench stand under EXT02 & EXT04",
         "None", 0.24, 4, "35% Gyroid",
         "Optional adhesive EVA foam liner (2 mm)", "Complete Fairing Ø160 mm",
         "Retained R3.1; holds hull 40 mm off table to protect ventral Ping2 shoe during assembly"),

        ("FIX02", "Internal_Rack_Bench_Jig", "R31", "10 - Assembly Fixtures and Accessories", "Retained", 2, "PLA / PETG", True,
         "Priority 4 — Assembly and Maintenance Accessories", mpsm.build_fix02_internal_rack_bench_jig_r31,
         "Side face down on bed (Z=0)", "Workshop wiring & bench bring-up jig under internal rails/stack",
         "None", 0.20, 4, "40% Gyroid",
         "None", "Internal Rack Stack",
         "Retained R3.1; cradles Ø117 mm rack envelope during dry bench wiring & integration"),

        ("FIX03", "Tolerance_Interlock_Test_Coupon", "R31", "10 - Assembly Fixtures and Accessories", "Retained", 1, "ASA / PETG", True,
         "Priority 1 — Verification and Fit Checking", mpsm.build_fix03_tolerance_test_coupon_r31,
         "Flat bottom down on bed (Z=0)", "PRIORITY 1 CALIBRATION TEST PIECE BEFORE FULL BUILD",
         "None", 0.20, 4, "50% Gyroid",
         "Sample M3 insert, M3/M6 bolts, Ø8 mm rod", "Lab Printer Calibration",
         "Retained R3.1 Priority 1 coupon validating M3 insert, T200 square pattern, Ø8.2 rail, Ø6.6 rod, 0.2 mm interlock"),

        ("FIX04", "Pressure_Hull_FitCheck_Sleeve", "R31", "10 - Assembly Fixtures and Accessories", "Retained", 1, "PETG", True,
         "Priority 1 — Verification and Fit Checking", mpsm.build_fix04_hull_fitcheck_sleeve_r31,
         "Flange face down on bed (Z=0), tube up", "PRIORITY 1 INTERNAL RACK SLIP & PCD 140 FLANGE CHECK",
         "None", 0.20, 4, "45% Gyroid",
         "4x M6 rod sample", "INT01..05, PCB01..03, BAT01",
         "FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED. Verifies rack radial clearance inside Ø120 mm bore pre-CNC"),

        ("PRV01", "VBE_Reservoir_Pump_Bracket", "R31", "21 - Provisional Parts - DO NOT PRINT", "Retained", 1, "PETG-CF", False,
         "On Hold — Engineering Review Required", mpsm.build_prv01_vbe_reservoir_pump_bracket_r31,
         "Flat base down on bed (Z=0)", "Auxiliary VBE Pod OR Extended 500 mm Hull (R31-NEW-03)",
         "None", 0.20, 5, "70% Gyroid",
         "4x M4 + hydraulic hose clamps", "VBE Pump/Valve (D-11/12/13)",
         "PROVISIONAL / ON HOLD: Excluded from 11/ Print Folder pending R31-NEW-03 VBE volume decision"),
    ]


import build_all_parts as r31_bap


def verify_stl_file(stl_path):
    return r31_bap.verify_stl_file(stl_path)


def verify_step_file(step_path):
    return r31_bap.verify_step_file(step_path)


def verify_3mf_file(mf_path):
    return r31_bap.verify_3mf_file(mf_path)


def main():
    catalog = get_modular_catalog()
    manifest = []
    fails = 0

    stl_approved_dir = os.path.join(MOD_ROOT, "11 - Individual Print Ready STL Files")
    step_approved_dir = os.path.join(MOD_ROOT, "12 - Individual STEP Files")
    mf_approved_dir = os.path.join(MOD_ROOT, "13 - Individual 3MF Files")

    prov_stl_dir = os.path.join(MOD_ROOT, "21 - Provisional Parts - DO NOT PRINT", "STL")
    prov_step_dir = os.path.join(MOD_ROOT, "21 - Provisional Parts - DO NOT PRINT", "STEP")
    prov_mf_dir = os.path.join(MOD_ROOT, "21 - Provisional Parts - DO NOT PRINT", "3MF")

    for row in catalog:
        (pid, pname, rev, cat_fld, mod_status, qty, mat, approved, prio, builder,
         po, io, sup, lh, wl, inf, fast, deps, rem) = row

        bname = f"AUSS_{pid}_{pname}_{rev}"
        mesh = builder().fix_winding()

        if approved:
            stl_p = os.path.join(stl_approved_dir, f"{bname}.stl")
            step_p = os.path.join(step_approved_dir, f"{bname}.step")
            mf_p = os.path.join(mf_approved_dir, f"{bname}.3mf")
        else:
            stl_p = os.path.join(prov_stl_dir, f"{bname}.stl")
            step_p = os.path.join(prov_step_dir, f"{bname}.step")
            mf_p = os.path.join(prov_mf_dir, f"{bname}.3mf")

        cmc.export_stl_binary(mesh, stl_p, header_text=f"{bname} | {'APPROVED PROTO' if approved else 'PROVISIONAL DO NOT PRINT'}")
        cmc.export_step_ap214(mesh, step_p, product_name=bname)
        cmc.export_3mf(mesh, mf_p, part_name=bname)

        # Also copy Approved files into functional category folder (03..10), and place note for Provisional
        cat_dir = os.path.join(MOD_ROOT, cat_fld)
        if approved and cat_fld not in ("21 - Provisional Parts - DO NOT PRINT",):
            shutil.copy2(stl_p, os.path.join(cat_dir, f"{bname}.stl"))
            shutil.copy2(step_p, os.path.join(cat_dir, f"{bname}.step"))

        stl_res = verify_stl_file(stl_p)
        step_res = verify_step_file(step_p)
        mf_res = verify_3mf_file(mf_p)

        dims = stl_res["dims_mm"]
        s_dims = sorted(dims)
        fits_250 = (s_dims[0] <= 220.0 and s_dims[1] <= 250.0 and s_dims[2] <= 250.0)
        fits_300 = all(d <= 300.0 for d in dims)

        vol_cm3 = stl_res["volume_mm3"] / 1000.0
        dens = 1.07 if "ASA" in mat else (1.29 if "CF" in mat else 1.24)
        fill_f = 0.85 if "100" in inf or "80" in inf else (0.72 if "60" in inf or "70" in inf else 0.62)
        est_g_u = round(vol_cm3 * dens * fill_f, 1)
        est_g_tot = round(est_g_u * qty, 1)
        est_hr_u = round(max(0.2, est_g_u / 13.5), 1)

        if not (stl_res["ok"] and step_res["ok"] and mf_res["ok"] and fits_250):
            fails += 1
            print(f"[FAIL] {bname} -> STL:{stl_res['ok']} STEP:{step_res['ok']} 3MF:{mf_res['ok']} 250bed:{fits_250} dims:{dims}")
        else:
            print(f"[OK  ] {bname:44s} | {'APPR' if approved else 'PROV'} | {dims[0]:5.1f}x{dims[1]:5.1f}x{dims[2]:5.1f} mm | Q={qty} | {est_g_tot:5.1f}g")

        manifest.append({
            "part_id": pid,
            "part_name": pname,
            "base_name": bname,
            "revision": rev,
            "mod_status": mod_status,
            "category_folder": cat_fld,
            "qty": qty,
            "material": mat,
            "approved_for_mfg": approved,
            "provisional": (not approved),
            "priority": prio,
            "dims_mm": dims,
            "fits_250x220x250": fits_250,
            "fits_300x300x300": fits_300,
            "volume_cm3_solid": round(vol_cm3, 2),
            "est_filament_g_unit": est_g_u,
            "est_filament_g_total": est_g_tot,
            "est_print_hr_unit": est_hr_u,
            "print_orient": po,
            "install_orient": io,
            "supports": sup,
            "layer_h": lh,
            "walls": wl,
            "infill": inf,
            "fasteners": fast,
            "deps": deps,
            "remarks": rem,
            "stl_path_rel": os.path.relpath(stl_p, MOD_ROOT),
            "step_path_rel": os.path.relpath(step_p, MOD_ROOT),
            "threemf_path_rel": os.path.relpath(mf_p, MOD_ROOT),
            "stl_check": stl_res,
            "step_check": step_res,
            "threemf_check": mf_res,
        })

    # Write safety notice files into category folders with provisional items
    for fld, note in [
        ("03 - External Body Sections", "Note: EXT08A and EXT08B (Buoyancy Pod Base & Cover) are PROVISIONAL (awaiting ISS-PRE-04 foam testing) and reside strictly inside '../21 - Provisional Parts - DO NOT PRINT/'."),
        ("04 - Internal Mechanical Structures", "Note: INT02, INT03, and INT04 are PROVISIONAL (pending physical COTS board/thermal/BMS measurements) and reside strictly inside '../21 - Provisional Parts - DO NOT PRINT/'."),
        ("05 - Battery Holders and Trays", "ALL Battery & Power mounts (BAT01, BAT02, PWR01) are PROVISIONAL awaiting physical 4S10P battery pack & switch/fuse measurements. Files reside strictly in '../21 - Provisional Parts - DO NOT PRINT/'."),
        ("06 - PCB and Electronics Mounts", "Note: PCB03 (VBED & Fathom-X Deck) is PROVISIONAL (pending SAT-EVR-07 / D-11..13 closure) and resides strictly inside '../21 - Provisional Parts - DO NOT PRINT/'."),
        ("07 - External Hardware Mounts", "Note: THR01, THR02, SNS01, SNS03, MST03, and PRV01 await structural review / sensor selection / fit-check mockup isolation and reside strictly inside '../21 - Provisional Parts - DO NOT PRINT/'."),
    ]:
        with open(os.path.join(MOD_ROOT, fld, "_PROVISIONAL_PARTS_NOTICE.txt"), "w") as nf:
            nf.write(note + "\n")

    out_json = os.path.join(MOD_ROOT, "20 - Design Verification Reports", "modular_cad_verification_manifest.json")
    with open(out_json, "w") as jf:
        json.dump(manifest, jf, indent=2)
    print(f"\nBuilt & verified {len(manifest)} unique modular parts ({sum(x['qty'] for x in manifest)} pcs). Approved={sum(1 for x in manifest if x['approved_for_mfg'])}, Provisional/Hold={sum(1 for x in manifest if not x['approved_for_mfg'])}, Failures={fails}.")


if __name__ == "__main__":
    main()
