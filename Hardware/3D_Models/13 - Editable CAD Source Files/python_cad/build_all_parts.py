"""
AUSS Revision R3.1 — Master Part Catalog, Parametric Generator & Integrity Verifier
Builds all 35 custom 3D-printable/fit-check components, exports STL, STEP, and 3MF,
and re-imports every generated file to verify watertightness, manifoldness,
units, bounding boxes, and build-volume compatibility.
"""

import json
import math
import os
import shutil
import struct
import zipfile
from collections import defaultdict
import numpy as np

import auss_parameters as P
import cad_mesh_core as cmc
import parts_external as ext
import parts_internal_pcb as ipcb
import parts_propulsion_sensors_mast as psm

ROOT = "/Users/saptarshimajumder/Desktop/AUSS/3D Models"

CATALOG = [
    # Category 02: External Fairing & Structure
    dict(pid="EXT01", name="Fairing_Nose_Cone", folder="02 - External Fairing and Structure",
         builder=ext.build_ext01_nose_cone, qty=1, mat="ASA", density=P.DENSITY_ASA, infill_frac=0.65,
         print_orient="Aft flange down (Z=0), tip up; tree support under camera/FLS ports",
         install_orient="Horizontal along vehicle +Z nose (Z=0..140 mm)",
         supports="Tree supports (touching buildplate only)", layer_h=0.20, walls=5, infill="40% Gyroid / 100% nose ring",
         fasteners="6x M3 brass heat-set inserts + M3x10 BHCS",
         priority="Priority 3 — External Structural Prototype",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="FIX03 coupon",
         remarks="Non-pressure-bearing flooded nose; Ø55 camera, 2xØ22 Lumen, Ø52 FLS cutouts"),
    dict(pid="EXT02", name="Fairing_Forward_Body", folder="02 - External Fairing and Structure",
         builder=ext.build_ext02_forward_body_correct, qty=1, mat="ASA", density=P.DENSITY_ASA, infill_frac=0.60,
         print_orient="Vertical cylinder axis along Z, male lip down with 6 mm brim",
         install_orient="Horizontal along vehicle Z=140..345 mm",
         supports="Minimal under pylon pad overhangs (>50 deg)", layer_h=0.20, walls=5, infill="40% Gyroid",
         fasteners="8x M4 heat-set inserts (pylon pads) + 6x M3x10 BHCS",
         priority="Priority 3 — External Structural Prototype",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="EXT01, THR01, EXT06",
         remarks="PCD 140 mm tie-rod clearance channels; M1/M2 bolt-on pylon pads"),
    dict(pid="EXT03", name="Fairing_Mid_Body", folder="02 - External Fairing and Structure",
         builder=ext.build_ext03_mid_body, qty=1, mat="ASA", density=P.DENSITY_ASA, infill_frac=0.60,
         print_orient="Vertical cylinder axis along Z, male lip down with 6 mm brim",
         install_orient="Horizontal along vehicle Z=345..550 mm",
         supports="Tree supports at hatch window & pylon pads", layer_h=0.20, walls=5, infill="40% Gyroid",
         fasteners="14x M4 inserts (M5/M6 pads + buoyancy rails) + 4x M3 inserts (hatch)",
         priority="Priority 3 — External Structural Prototype",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="EXT02, EXT07, SNS02, THR02",
         remarks="Houses Ø130 Al hull & Ø150 end-caps; dorsal hatch & ventral Ping2/Bar30 bays"),
    dict(pid="EXT04", name="Fairing_Aft_Body", folder="02 - External Fairing and Structure",
         builder=ext.build_ext04_aft_body, qty=1, mat="ASA", density=P.DENSITY_ASA, infill_frac=0.60,
         print_orient="Vertical cylinder axis along Z, male lip down with 6 mm brim",
         install_orient="Horizontal along vehicle Z=550..755 mm",
         supports="Minimal at mast bore & pylon pads", layer_h=0.20, walls=5, infill="40% Gyroid",
         fasteners="12x M4 inserts (M3/M4 pads + mast saddle)",
         priority="Priority 3 — External Structural Prototype",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="EXT03, THR01, MST01",
         remarks="PCD 140 mm tie-rod channels; Ø25 mm dorsal mast bore; M3/M4 pylon pads"),
    dict(pid="EXT05", name="Fairing_Tail_Cone", folder="02 - External Fairing and Structure",
         builder=ext.build_ext05_tail_cone, qty=1, mat="ASA", density=P.DENSITY_ASA, infill_frac=0.70,
         print_orient="Wide forward male flange down on Z=0, taper up",
         install_orient="Horizontal along vehicle Z=755..900 mm",
         supports="None (taper angle self-supporting)", layer_h=0.20, walls=5, infill="100% Rectilinear",
         fasteners="6x M3x10 BHCS; exposes 4x M6 nyloc tie-rod nuts on PCD 140 mm",
         priority="Priority 3 — External Structural Prototype",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="EXT04",
         remarks="4x tie-rod wrench cutouts on PCD 140 mm (ISS-PRE-01 fix); aft discharge grilles"),
    dict(pid="EXT06", name="Fairing_Coupler_Ring", folder="02 - External Fairing and Structure",
         builder=ext.build_ext06_coupler_ring, qty=4, mat="PETG-CF", density=P.DENSITY_PETG_CF, infill_frac=1.0,
         print_orient="Flat ring face on bed (Z=0)",
         install_orient="Internal joint collar concentric with Z-axis at segment seams",
         supports="None", layer_h=0.20, walls=6, infill="100% Rectilinear",
         fasteners="6x M3 brass inserts per ring + passes 4x M6 tie-rods (PCD 140 mm)",
         priority="Priority 3 — External Structural Prototype",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="FIX03 coupon",
         remarks="Reinforces stepped fairing joints; aligns tie-rods & M3 screws"),
    dict(pid="EXT07", name="Mid_Service_Access_Hatch", folder="02 - External Fairing and Structure",
         builder=ext.build_ext07_service_access_hatch, qty=1, mat="ASA", density=P.DENSITY_ASA, infill_frac=1.0,
         print_orient="Curved arc standing vertically on axial edge with 5 mm brim",
         install_orient="Dorsal top of Mid Body (Z=400..514 mm)",
         supports="Minimal under tab lips", layer_h=0.16, walls=5, infill="100% Rectilinear",
         fasteners="4x M3x10 SS BHCS",
         priority="Priority 3 — External Structural Prototype",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="EXT03",
         remarks="Quick inspection access for hull purge plug, reed switch, & VBE bladder"),
    dict(pid="EXT08", name="Buoyancy_Saddle_Pod", folder="02 - External Fairing and Structure",
         builder=ext.build_ext08_buoyancy_saddle_pod, qty=2, mat="ASA", density=P.DENSITY_ASA, infill_frac=0.55,
         print_orient="Flat mounting flange face down or nose-up vertical with brim",
         install_orient="Upper dorsal flanks (+/-42 deg) of Mid Body",
         supports="Minimal internal overhang", layer_h=0.20, walls=5, infill="35% Gyroid",
         fasteners="3x M4x14 SS SHCS per pod",
         priority="On Hold — Engineering Review Required",
         verif="Provisional", readiness="Pending mechanical review",
         provisional=True, deps="EXT03, B-21 syntactic foam sizing",
         remarks="PROVISIONAL (ISS-PRE-04): Fairing shell for external syntactic foam pods (~2 L/side) to erase -2.84 kgf deficit"),

    # Category 03: Internal Electronics Mounts
    dict(pid="INT01", name="Rack_End_Bulkhead_Ring", folder="03 - Internal Electronics Mounts",
         builder=ipcb.build_int01_rack_bulkhead_ring, qty=4, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.80,
         print_orient="Flat ring face on bed (Z=0)",
         install_orient="Transverse X-Y bulkhead inside Ø120 mm bore at Z_hull=2, 118, 206, 390 mm",
         supports="None", layer_h=0.20, walls=5, infill="60% Gyroid",
         fasteners="6x M3 inserts + 2x M4 set screws on Ø8 mm Al rails (B-17)",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="FIX03, FIX04",
         remarks="OD 117.0 mm (1.5 mm radial clearance); Ø8.2 mm rail bores at X=+/-52.0 mm"),
    dict(pid="INT02", name="Compute_Bay_Tray", folder="03 - Internal Electronics Mounts",
         builder=ipcb.build_int02_compute_bay_tray, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.65,
         print_orient="Flat tray base on bed (Z=0)",
         install_orient="Horizontal in Bay 2 (Y=-19 mm, Z_hull=120..224 mm)",
         supports="None", layer_h=0.20, walls=4, infill="40% Gyroid",
         fasteners="4x M3 standoffs (Jetson) + 4x M3x28 hex pillars (INT05 RPi4 deck)",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Provisional", readiness="Pending component measurements",
         provisional=True, deps="INT01, INT05, B-30 switch, Jetson P3768",
         remarks="PROVISIONAL mounting slots for Jetson Orin Nano (100x79) + de-cased GbE switch (B-30)"),
    dict(pid="INT03", name="Autopilot_Upper_Deck", folder="03 - Internal Electronics Mounts",
         builder=ipcb.build_int03_autopilot_upper_deck, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.65,
         print_orient="Flat deck plate on bed (Z=0)",
         install_orient="Horizontal in Bay 3 above battery (Y=+29 mm, Z_hull=208..392 mm)",
         supports="None", layer_h=0.20, walls=4, infill="40% Gyroid",
         fasteners="4x silicone dampers (Pixhawk) + M2.5 (BNO085) + 4x M3 (bulkheads)",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Provisional", readiness="Pending component measurements",
         provisional=True, deps="INT01, BAT01, MH-EVR-27 (BNO085)",
         remarks="ISS-PRE-05 fixed (92 mm width clears 101.8 mm chord); Pixhawk 6C + PM02 + BNO085 + BMS"),
    dict(pid="INT04", name="ESC_Thermal_Side_Carrier", folder="03 - Internal Electronics Mounts",
         builder=ipcb.build_int04_esc_side_carrier, qty=2, mat="PETG-CF", density=P.DENSITY_PETG_CF, infill_frac=0.80,
         print_orient="Flat back plate on bed (Z=0), divider ribs up",
         install_orient="Vertical side wings flanking battery at X=+/-45 mm, Y=-12..+10 mm",
         supports="None", layer_h=0.20, walls=5, infill="60% Gyroid",
         fasteners="4x M3x8 SS screws + Bergquist thermal gap pads to Al hull wall",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Provisional", readiness="Pending component measurements",
         provisional=True, deps="A-11 Basic ESC variant (30A vs ESC 500)",
         remarks="PROVISIONAL (MH-EVR-25): Holds 3x Basic ESCs per side; ESC 500 requires dimensional check"),
    dict(pid="INT05", name="RPi4_Upper_SubDeck", folder="03 - Internal Electronics Mounts",
         builder=ipcb.build_int05_rpi4_subdeck, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.60,
         print_orient="Flat deck plate on bed (Z=0)",
         install_orient="Horizontal in Bay 2 above Jetson (Y=+16 mm, Z_hull=124..220 mm)",
         supports="None", layer_h=0.20, walls=4, infill="40% Gyroid",
         fasteners="4x M2.5x6 standoffs (58x49 mm RPi4 pattern) + 4x M3 screws to INT02",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="INT02",
         remarks="Exact official Raspberry Pi 4 Model B 58x49 mm M2.5 pattern"),

    # Category 04: Custom PCB Mounting Structures (KiCad Rev A verified)
    dict(pid="PCB01", name="PCB01_EPDB_Carrier", folder="04 - PCB Mounting Structures",
         builder=ipcb.build_pcb01_epdb_carrier, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.65,
         print_orient="Flat tray face on bed (Z=0), standoffs up",
         install_orient="Horizontal in Bay 1 lower tier (Y=-34 mm, Z_hull=4..118 mm)",
         supports="None", layer_h=0.20, walls=4, infill="45% Gyroid",
         fasteners="4x M3x5.7 brass inserts + 4x M3x6 nylon/SS screws (85x100 mm pitch)",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="INT01, AUSS_PCB01_EPDB Rev A",
         remarks="Exact KiCad PCB-01 95x110 mm / 85x100 mm holes; clears J101..J106 connectors (MECH-01)"),
    dict(pid="PCB02", name="PCB02_CIB_Carrier", folder="04 - PCB Mounting Structures",
         builder=ipcb.build_pcb02_cib_carrier, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.65,
         print_orient="Flat tray face on bed (Z=0), standoffs up",
         install_orient="Horizontal in Bay 1 mid tier (Y=-12 mm, Z_hull=4..118 mm)",
         supports="None", layer_h=0.20, walls=4, infill="45% Gyroid",
         fasteners="4x M3x5.7 brass inserts + 4x M3x6 screws (85x100 mm pitch)",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="INT01, AUSS_PCB02_CIB Rev A",
         remarks="Exact KiCad PCB-02 95x110 mm / 85x100 mm holes; Teensy USB & J201..J206 access"),
    dict(pid="PCB03", name="PCB03_VBED_FathomX_Deck", folder="04 - PCB Mounting Structures",
         builder=ipcb.build_pcb03_vbed_fathomx_deck, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.65,
         print_orient="Flat deck face on bed (Z=0), standoffs up",
         install_orient="Horizontal in Bay 1 upper tier (Y=+16 mm, Z_hull=2..120 mm)",
         supports="None", layer_h=0.20, walls=4, infill="45% Gyroid",
         fasteners="4x M3 inserts (VBED 50x70 mm) + 4x M2.5 screws (Fathom-X)",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Provisional", readiness="Pending mechanical review",
         provisional=True, deps="INT01, SAT-EVR-07 / D-11..13 (VBED)",
         remarks="Exact KiCad PCB-03 60x80 mm / 50x70 mm pattern; VBED topology BLOCKED pending SAT-EVR-07"),

    # Category 05: Battery & Power Mounts
    dict(pid="BAT01", name="Battery_Support_Cradle", folder="05 - Battery and Power Mounts",
         builder=ipcb.build_bat01_battery_cradle, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.80,
         print_orient="Flat cradle floor on bed (Z=0), sidewalls up",
         install_orient="Lower Bay 3 (Y=-41..+27 mm, Z_hull=206..398 mm)",
         supports="None", layer_h=0.20, walls=5, infill="60% Gyroid",
         fasteners="3x 25 mm hook-and-loop retention straps + 1 mm EVA shock liner",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Provisional", readiness="Pending component measurements",
         provisional=True, deps="A-12 4S10P pack physical measurement (ISS-PRE-07)",
         remarks="PROVISIONAL (MH-EVR-07): Widened to 78.5 mm; Y-floor corrected to -41 mm to eliminate R3 hull collision"),
    dict(pid="BAT02", name="Battery_Top_Retainer_Saddle", folder="05 - Battery and Power Mounts",
         builder=ipcb.build_bat02_battery_top_retainer, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.75,
         print_orient="Flat saddle face on bed (Z=0)",
         install_orient="Atop battery pack (Y=+27 mm) under INT03 deck",
         supports="None", layer_h=0.20, walls=4, infill="50% Gyroid",
         fasteners="Shared 25 mm hook-and-loop straps",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Provisional", readiness="Pending component measurements",
         provisional=True, deps="BAT01",
         remarks="PROVISIONAL: Dielectric barrier & vertical clamp between 4S10P cells and Pixhawk deck"),
    dict(pid="PWR01", name="Main_Switch_Fuse_Holder", folder="05 - Battery and Power Mounts",
         builder=ipcb.build_pwr01_switch_fuse_holder, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.75,
         print_orient="Flat base on bed (Z=0), cradle walls up",
         install_orient="Bay 3 forward bulkhead / beside PM02",
         supports="None", layer_h=0.20, walls=4, infill="50% Gyroid",
         fasteners="4x M3x8 screws",
         priority="On Hold — Engineering Review Required",
         verif="Provisional", readiness="Pending component measurements",
         provisional=True, deps="A-16.1/16.2/B-42 fuse & SW1 selection (D-01/D-02)",
         remarks="PROVISIONAL: Non-conductive holder for SW1, F1 fuse, and B-42 branch fuse block"),

    # Category 06: Thruster Mounting Structures
    dict(pid="THR01", name="T200_Horizontal_Pylon_Bracket", folder="06 - Thruster Mounting Structures",
         builder=psm.build_thr01_horizontal_pylon, qty=4, mat="PETG-CF", density=P.DENSITY_PETG_CF, infill_frac=1.0,
         print_orient="4-bolt base flange flat on bed (Z=0), arm pointing up",
         install_orient="Port/Stbd horizontal flanks on EXT02 (M1/M2) and EXT04 (M3/M4), R=145 mm",
         supports="Minimal snug support under 45 deg tilted T200 head", layer_h=0.16, walls=8, infill="100% Rectilinear",
         fasteners="4x M4x14 SS SHCS (to fairing) + 4x M3 brass inserts + M3x16 SS (to T200)",
         priority="On Hold — Engineering Review Required",
         verif="Digitally verified for fit", readiness="Pending mechanical review",
         provisional=False, deps="FIX03 coupon, structural load review (51.5 N thrust)",
         remarks="ISS-PRE-03 fixed (R=145 mm -> 15 mm inflow clearance); exact 19.05 mm T200 bolt pattern; subject to load test"),
    dict(pid="THR02", name="T200_Vertical_Pylon_Bracket", folder="06 - Thruster Mounting Structures",
         builder=psm.build_thr02_vertical_pylon, qty=2, mat="PETG-CF", density=P.DENSITY_PETG_CF, infill_frac=1.0,
         print_orient="4-bolt base flange flat on bed (Z=0)",
         install_orient="Port/Stbd vertical heave mounts on EXT03 (M5/M6), R=145 mm",
         supports="Snug support under perpendicular T200 flange overhang", layer_h=0.16, walls=8, infill="100% Rectilinear",
         fasteners="4x M4x14 SS SHCS + 4x M3 brass inserts + M3x16 SS",
         priority="On Hold — Engineering Review Required",
         verif="Digitally verified for fit", readiness="Pending mechanical review",
         provisional=False, deps="FIX03 coupon, structural load review (51.5 N thrust)",
         remarks="ISS-PRE-03 fixed (R=145 mm -> 15 mm inflow clearance); exact 19.05 mm T200 pattern; subject to load test"),

    # Category 07: Sensor Mounts
    dict(pid="SNS01", name="Forward_Camera_Light_Rig", folder="07 - Sensor Mounts",
         builder=psm.build_sns01_camera_light_rig, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.85,
         print_orient="Flat plate on bed (Z=0), clamp collars up",
         install_orient="Inside EXT01 Nose Cone behind Ø55 mm viewport",
         supports="None", layer_h=0.20, walls=5, infill="80% Rectilinear",
         fasteners="6x M3x10 SS SHCS",
         priority="On Hold — Engineering Review Required",
         verif="Provisional", readiness="Pending component measurements",
         provisional=True, deps="ISS-PRE-08 camera dome certification, C-08 exploreHD",
         remarks="PROVISIONAL (MH-EVR-32): Holds camera + 2x Lumen LEDs spaced off optical axis"),
    dict(pid="SNS02", name="Ventral_Ping2_Bar30_Shoe", folder="07 - Sensor Mounts",
         builder=psm.build_sns02_ventral_ping2_bar30_shoe, qty=1, mat="PETG-CF", density=P.DENSITY_PETG_CF, infill_frac=0.90,
         print_orient="Flat base plate on bed (Z=0), skid rails & Ping2 collar up",
         install_orient="Ventral keel bay of EXT03 Mid Body (Z=415..511 mm)",
         supports="None", layer_h=0.20, walls=5, infill="80% Gyroid",
         fasteners="4x M3x12 SS BHCS into EXT03 keel bosses",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="EXT03, A-08.1 Ping2, B-24 PMW3901 flat port",
         remarks="Unobstructed 25 deg Ping2 cone + protective skid rails + PMW3901 flat acrylic pocket"),
    dict(pid="SNS03", name="FLS_SSS_Modular_Bracket", folder="07 - Sensor Mounts",
         builder=psm.build_sns03_fls_sss_bracket, qty=1, mat="PETG-CF", density=P.DENSITY_PETG_CF, infill_frac=0.90,
         print_orient="Flat slotted base on bed (Z=0), cradle uprights up",
         install_orient="Ventral forward chin / side flank (provisional)",
         supports="None", layer_h=0.20, walls=5, infill="80% Rectilinear",
         fasteners="4x M4x12 SS SHCS",
         priority="On Hold — Engineering Review Required",
         verif="Provisional", readiness="Pending component measurements",
         provisional=True, deps="MH-EVR-31 (Oculus M750d vs Ping360 & Omniscan 450 SS)",
         remarks="PROVISIONAL (C-04): Pending final FLS/SSS sonar selection"),

    # Category 08: Mast & Communication Supports
    dict(pid="MST01", name="Dorsal_Mast_Saddle_Clamp", folder="08 - Mast and Communication Supports",
         builder=psm.build_mst01_dorsal_mast_saddle, qty=1, mat="PETG-CF", density=P.DENSITY_PETG_CF, infill_frac=1.0,
         print_orient="Flat base flange on bed (Z=0), collar up",
         install_orient="Dorsal top of EXT04 Aft Body clamping Ø25 mm Al 6061 mast tube",
         supports="Minimal inside pinch lug bore", layer_h=0.16, walls=6, infill="100% Rectilinear",
         fasteners="4x M4x14 SS + 2x M4x20 pinch bolts",
         priority="Priority 3 — External Structural Prototype",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="EXT04, A-23 Ø25 mm Al mast tube",
         remarks="ISS-PRE-06 fix: Decouples metal mast tube from printed fairing"),
    dict(pid="MST02", name="Radome_Internals_Carrier", folder="08 - Mast and Communication Supports",
         builder=psm.build_mst02_radome_internals_carrier, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.75,
         print_orient="Base disc flat on bed (Z=0), GNSS bridge up",
         install_orient="Inside Ø70 mm ID GRP radome atop mast (RockBLOCK patch facing sky)",
         supports="Minimal under GNSS upper bridge", layer_h=0.20, walls=4, infill="50% Gyroid",
         fasteners="4x M2.5x8 nylon/SS screws (RockBLOCK) + 2x M3 SS probe rods (B-65)",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="MST03/A-21 radome, MH-EVR-17",
         remarks="Sized for MH-EVR-17 resized Ø70 ID radome; carries RockBLOCK 9603 (45x45) + 25x25 GNSS patch"),
    dict(pid="MST03", name="Radome_FitCheck_Mockup", folder="08 - Mast and Communication Supports",
         builder=psm.build_mst03_radome_fitcheck_mockup, qty=1, mat="PLA / PETG", density=P.DENSITY_PLA, infill_frac=0.80,
         print_orient="Open base rim flat on bed (Z=0), dome up",
         install_orient="Atop Al mast tube for bench fit-check ONLY",
         supports="None (internal dome overhang progressive)", layer_h=0.20, walls=4, infill="40% Gyroid",
         fasteners="Dry fit onto base closure cap",
         priority="Priority 1 — Verification and Fit Checking",
         verif="Provisional", readiness="Ready for controlled prototype printing",
         provisional=True, deps="MST02, MH-EVR-17",
         remarks="FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED. Operational unit must be qualified E-glass GRP (A-21)"),

    # Category 09: Cable Management & Accessories
    dict(pid="CBL01", name="Internal_Harness_Comb_Clip", folder="09 - Cable Management and Accessories",
         builder=psm.build_cbl01_internal_harness_comb, qty=6, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.90,
         print_orient="Flat side face on bed (Z=0)",
         install_orient="Snapped onto Ø8 mm Al rack rails inside pressure hull",
         supports="None", layer_h=0.20, walls=4, infill="100% Rectilinear",
         fasteners="Friction snap / zip-tie",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="INT01",
         remarks="Separates high-current ESC/battery leads from I2C/UART/Ethernet signal harnesses"),
    dict(pid="CBL02", name="External_Fairlead_Clip", folder="09 - Cable Management and Accessories",
         builder=psm.build_cbl02_external_fairlead_clip, qty=8, mat="ASA", density=P.DENSITY_ASA, infill_frac=0.90,
         print_orient="Flat side face on bed (Z=0)",
         install_orient="External fairing channels guiding Ø6.0 mm T200 cables",
         supports="None", layer_h=0.20, walls=4, infill="100% Rectilinear",
         fasteners="M3x8 SS screw per clip",
         priority="Priority 2 — Non-Critical Internal Mounts",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="EXT02/03/04",
         remarks="Prevents T200 PUR cable abrasion and propeller ingestion"),
    dict(pid="CBL03", name="TieRod_Isolating_Bushing", folder="09 - Cable Management and Accessories",
         builder=psm.build_cbl03_tierod_isolating_bushing, qty=8, mat="PETG / PA6", density=P.DENSITY_PETG, infill_frac=1.0,
         print_orient="Flange flat on bed (Z=0), shoulder sleeve up",
         install_orient="4x M6 tie-rod bores (PCD 140 mm) on Fwd & Aft Al end-cap flanges",
         supports="None", layer_h=0.12, walls=4, infill="100% Rectilinear",
         fasteners="M6 316L rod + washer",
         priority="Priority 1 — Verification and Fit Checking",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="FIX04",
         remarks="Galvanic isolation fit-check bushing; operational build uses machined PTFE/PA66 (B-05) + Tef-Gel"),

    # Category 10: Assembly & Testing Fixtures
    dict(pid="FIX01", name="Vehicle_Assembly_Cradle_Stand", folder="10 - Assembly and Testing Fixtures",
         builder=psm.build_fix01_vehicle_assembly_cradle, qty=2, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.50,
         print_orient="Flat side face on bed (Z=0), saddle arc opening in +Y",
         install_orient="Benchtop support under EXT02 & EXT04 Ø160 mm fairing",
         supports="None", layer_h=0.24, walls=4, infill="25% Gyroid",
         fasteners="Optional foam adhesive strip on saddle arc",
         priority="Priority 4 — Assembly and Maintenance Accessories",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="None",
         remarks="Elevates hull 40 mm clear of benchtop to protect ventral Ping2/Bar30"),
    dict(pid="FIX02", name="Internal_Rack_Bench_Jig", folder="10 - Assembly and Testing Fixtures",
         builder=psm.build_fix02_internal_rack_bench_jig, qty=2, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.50,
         print_orient="Flat side face on bed (Z=0)",
         install_orient="Benchtop cradle supporting Ø117 mm internal bulkhead rings",
         supports="None", layer_h=0.24, walls=4, infill="25% Gyroid",
         fasteners="None",
         priority="Priority 4 — Assembly and Maintenance Accessories",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="INT01",
         remarks="Supports electronics rack outside aluminum hull during dry bench testing"),
    dict(pid="FIX03", name="Tolerance_Interlock_Test_Coupon", folder="10 - Assembly and Testing Fixtures",
         builder=psm.build_fix03_tolerance_test_coupon, qty=1, mat="ASA / PETG", density=P.DENSITY_PETG, infill_frac=0.80,
         print_orient="Flat base on bed (Z=0)",
         install_orient="Benchtop metrology & fit verification coupon",
         supports="None", layer_h=0.20, walls=4, infill="50% Gyroid",
         fasteners="Test 1x M3 insert, M3/M6/Ø8 rod, T200 19.05 mm bolts",
         priority="Priority 1 — Verification and Fit Checking",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="None — PRINT FIRST",
         remarks="Mandatory Priority 1 dimensional calibration coupon before printing structural parts"),
    dict(pid="FIX04", name="Pressure_Hull_FitCheck_Sleeve", folder="10 - Assembly and Testing Fixtures",
         builder=psm.build_fix04_hull_fitcheck_sleeve, qty=1, mat="PLA / PETG", density=P.DENSITY_PLA, infill_frac=0.50,
         print_orient="Ø150 mm flange flat on bed (Z=0), tube stub up",
         install_orient="Benchtop fit-check ONLY for rack insertion & PCD 140 mm tie-rod check",
         supports="None", layer_h=0.24, walls=4, infill="30% Gyroid",
         fasteners="4x M6 rods (fit-check)",
         priority="Priority 1 — Verification and Fit Checking",
         verif="Digitally verified for fit", readiness="Ready for controlled prototype printing",
         provisional=False, deps="FIX03 coupon",
         remarks="FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED. Validates ISS-PRE-01/02 & rack clearance pre-CNC"),

    # Category 17: Provisional Models
    dict(pid="PRV01", name="VBE_Reservoir_Pump_Bracket", folder="17 - Provisional Models - Review Required",
         builder=psm.build_prv01_vbe_reservoir_pump_bracket, qty=1, mat="PETG", density=P.DENSITY_PETG, infill_frac=0.70,
         print_orient="Flat base on bed (Z=0), saddle ribs up",
         install_orient="Auxiliary VBE pod OR extended hull bay (does NOT fit 400 mm hull)",
         supports="None", layer_h=0.20, walls=4, infill="50% Gyroid",
         fasteners="4x M3 screws + retaining straps",
         priority="On Hold — Engineering Review Required",
         verif="Provisional", readiness="Pending mechanical review",
         provisional=True, deps="D-11, D-12, D-13, SAT-EVR-07, hull length decision",
         remarks="PROVISIONAL / ON HOLD: 0.8-1.0 L reservoir cannot fit inside 400 mm hull with electronics+battery"),
]


def verify_stl_file(stl_path):
    size = os.path.getsize(stl_path)
    with open(stl_path, 'rb') as f:
        hdr = f.read(80)
        n_tris = struct.unpack('<I', f.read(4))[0]
        if size != 84 + 50 * n_tris:
            return dict(ok=False, error="Invalid binary STL byte size")
        verts = []
        tris = []
        for idx in range(n_tris):
            f.read(12)  # normal
            v0 = struct.unpack('<3f', f.read(12))
            v1 = struct.unpack('<3f', f.read(12))
            v2 = struct.unpack('<3f', f.read(12))
            f.read(2)
            base = len(verts)
            verts.extend([v0, v1, v2])
            tris.append((base, base + 1, base + 2))
    m = cmc.SolidMesh(verts, tris)
    watertight, boundary, nonman, nt, vol = m.check_manifold()
    mn, mx, dims = m.bounding_box()
    return dict(
        ok=bool(watertight),
        n_tris=int(n_tris),
        welded_tris=int(nt),
        boundary_edges=int(boundary),
        nonmanifold_edges=int(nonman),
        volume_mm3=float(vol),
        bbox_min=[round(float(x), 3) for x in mn],
        bbox_max=[round(float(x), 3) for x in mx],
        dims_mm=[round(float(x), 2) for x in dims],
    )


def verify_step_file(step_path):
    txt = open(step_path, 'r', encoding='utf-8').read()
    has_iso = txt.startswith("ISO-10303-21;") and "END-ISO-10303-21;" in txt
    has_brep = ("FACETED_BREP" in txt or "MANIFOLD_SOLID_BREP" in txt) and "CLOSED_SHELL" in txt
    n_faces = txt.count("ADVANCED_FACE(")
    return dict(ok=(has_iso and has_brep and n_faces > 0), n_faces=n_faces, bytes=len(txt))


def verify_3mf_file(mf_path):
    with zipfile.ZipFile(mf_path, 'r') as zf:
        names = zf.namelist()
        ok = '3D/3dmodel.model' in names and '[Content_Types].xml' in names
        xml = zf.read('3D/3dmodel.model').decode('utf-8')
        ok = ok and ('unit="millimeter"' in xml) and ('<triangle ' in xml)
        return dict(ok=ok, bytes=os.path.getsize(mf_path))


def check_envelope(dims):
    sx, sy, sz = sorted(dims)
    # Fits flat on 300x300x300 (ref) and 250x220x250 (conservative) allowing XY rotation on bed
    fits_ref = (dims[0] <= P.PRINTER_REF_X and dims[1] <= P.PRINTER_REF_Y and dims[2] <= P.PRINTER_REF_Z)
    fits_cons_xy = (
        (dims[0] <= P.PRINTER_CONSERVATIVE_X and dims[1] <= P.PRINTER_CONSERVATIVE_Y) or
        (dims[1] <= P.PRINTER_CONSERVATIVE_X and dims[0] <= P.PRINTER_CONSERVATIVE_Y)
    ) and dims[2] <= P.PRINTER_CONSERVATIVE_Z
    return fits_ref, fits_cons_xy


def main():
    stl_dir = os.path.join(ROOT, "11 - Print Ready STL Files")
    mf_dir = os.path.join(stl_dir, "3MF")
    step_dir = os.path.join(ROOT, "12 - STEP Files")
    prov_dir = os.path.join(ROOT, "17 - Provisional Models - Review Required")
    ver_dir = os.path.join(ROOT, "16 - Design Verification")

    results = []
    for item in CATALOG:
        pid = item["pid"]
        base_name = f"AUSS_3DP_{pid}_{item['name']}_R31"
        mesh = item["builder"]()

        # Primary STL, 3MF, STEP paths
        stl_path = os.path.join(stl_dir, f"{base_name}.stl")
        mf_path = os.path.join(mf_dir, f"{base_name}.3mf")
        step_path = os.path.join(step_dir, f"{base_name}.step")
        cat_stl_path = os.path.join(ROOT, item["folder"], f"{base_name}.stl")
        cat_step_path = os.path.join(ROOT, item["folder"], f"{base_name}.step")

        cmc.export_stl_binary(mesh, stl_path, header_text=base_name)
        cmc.export_3mf(mesh, mf_path, part_name=base_name)
        cmc.export_step_ap214(mesh, step_path, product_name=base_name)

        # Copy into functional category folder as well
        if os.path.abspath(cat_stl_path) != os.path.abspath(stl_path):
            shutil.copy2(stl_path, cat_stl_path)
            shutil.copy2(step_path, cat_step_path)

        # Copy provisional parts into folder 17 if not already in folder 17
        if item["provisional"] and item["folder"] != "17 - Provisional Models - Review Required":
            shutil.copy2(stl_path, os.path.join(prov_dir, f"{base_name}.stl"))
            shutil.copy2(step_path, os.path.join(prov_dir, f"{base_name}.step"))

        # Re-import verification
        v_stl = verify_stl_file(stl_path)
        v_step = verify_step_file(step_path)
        v_3mf = verify_3mf_file(mf_path)
        fits_ref, fits_cons = check_envelope(v_stl["dims_mm"])

        # Analytical filament mass estimate: solid volume * infill_factor * filament_density
        est_mass_g = round((v_stl["volume_mm3"] * item["infill_frac"]) * item["density"], 1)
        # Rough print time estimate (~12 cm^3 / hour at 0.2 mm layer, 0.4 nozzle + setup)
        est_vol_cm3 = (v_stl["volume_mm3"] * item["infill_frac"]) / 1000.0
        est_time_hr = round(max(0.2, est_vol_cm3 / 11.5), 2)

        rec = {
            "part_id": pid,
            "base_name": base_name,
            "name": item["name"].replace("_", " "),
            "folder": item["folder"],
            "qty": item["qty"],
            "material": item["mat"],
            "provisional": item["provisional"],
            "priority": item["priority"],
            "verification_status": item["verif"],
            "readiness": item["readiness"],
            "dims_mm": v_stl["dims_mm"],
            "fits_300x300x300": fits_ref,
            "fits_250x220x250": fits_cons,
            "volume_cm3_solid": round(v_stl["volume_mm3"] / 1000.0, 2),
            "est_filament_g_unit": est_mass_g,
            "est_filament_g_total": round(est_mass_g * item["qty"], 1),
            "est_print_hr_unit": est_time_hr,
            "print_orient": item["print_orient"],
            "install_orient": item["install_orient"],
            "supports": item["supports"],
            "layer_h": item["layer_h"],
            "walls": item["walls"],
            "infill": item["infill"],
            "fasteners": item["fasteners"],
            "deps": item["deps"],
            "remarks": item["remarks"],
            "stl_check": v_stl,
            "step_check": v_step,
            "threemf_check": v_3mf,
        }
        results.append(rec)
        status_str = "PASS" if (v_stl["ok"] and v_step["ok"] and v_3mf["ok"] and fits_ref) else "FAIL"
        print(f"[{status_str}] {base_name:44s} | tris={v_stl['n_tris']:5d} | {v_stl['dims_mm']} mm | "
              f"vol={rec['volume_cm3_solid']:6.1f} cm3 | est={est_mass_g:5.1f}g | 250bed={fits_cons}")

    out_json = os.path.join(ver_dir, "auss_cad_verification_manifest.json")
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
    print(f"\nGenerated & verified {len(results)} parts -> {out_json}")
    n_fail = sum(1 for r in results if not (r["stl_check"]["ok"] and r["step_check"]["ok"] and r["threemf_check"]["ok"] and r["fits_300x300x300"]))
    print(f"Total mesh/export/envelope failures: {n_fail}")


if __name__ == "__main__":
    main()
