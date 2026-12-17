# AUSS Physical Assembly Quick Sequence Checklist

## 1. Identification of Individual Printed Components
Match every printed part physically against its Part ID in `AUSS_Modular_Mechanical_Components_and_3D_Printing_Catalogue.pdf`. Approved parts carry clear mounting lugs, empty pockets, and relief slots; provisional parts (Folder 21) remain locked behind measurement/review gates.

## 2. Preliminary Inspection of Printed Parts
Before assembly: (a) Print Priority 1 coupon **FIX03** and test-sleeve **FIX04**; (b) Confirm zero layer delamination, clean brims/supports, install knurled M3 brass heat-set inserts flush into EXT01/02/03/04/06 & THR01/02 bosses; (c) Verify Ø8.2 mm rail bores & Ø6.6 mm M6 tie-rod channels with digital calipers.

## 3. Mechanical Framework Assembly (Internal Rack)
On bench jig **FIX02**, pass the two purchased Ø8 x 396 mm Al 6061-T6 guide rails through **INT01_End_Frame_Fwd** (Z_hull=0..4.5 mm), thread on Bay 1 backbone **PCB02_CIB_Carrier**, Bay 2 backbone **INT02** (if released after B-32 check), and Bay 3 **BAT01** cradle yokes, capping with **INT01_End_Frame_Aft**.

## 4. Installation of Removable Mounting Structures
Stack **PCB01** below and **PCB03** above **PCB02** using 4x M3 hex standoffs; bolt **INT05** above **INT02** using 4x M3x38 mm standoffs; mount **INT04** ESC carriers below the Ø8 mm rails (`Y = -26..-5.5 mm`, clearing the rails by 1.5 mm!) and cap battery pack with **BAT02** + **INT03**.

## 5. Identification of Hardware Installation Spaces
Verify every hardware pocket remains open: Bay 1 receives EPDB (95x110), CIB (95x110), and VBED (60x80) prior to sliding; Bay 2 receives Jetson Orin Nano (100x79) + GbE Switch + RPi 4; Bay 3 receives 4S10P pack (75x68x185), Pixhawk 6C, PM02, Fathom-X & 6x Basic ESCs; Nose cone receives SNS01 camera rig (Z=80 mm).

## 6. Installation of Separately Purchased Hardware (Assembly C Reference)
Wire internal harnesses using snap-on **CBL01** combs BEFORE sliding the 3-bay rack into the **CNC 6061-T6 Pressure Hull** (`NP-01`). Lubricate dual AS568-246 O-rings on both Ø150 mm CNC End-Caps (`NP-02`), close hull, pass 4x M6 tie-rods through **CBL03** bushings, torque to 4.5 Nm, and pull -50 kPa vacuum for 30 min.

## 7. External Structural Fairing & Attachment Assembly
On vehicle cradle stand **FIX01**, slide **EXT02**, **EXT03**, **EXT04** over internal **EXT06** coupler rings & tie-rods; bolt 8x M3 seam screws per ring; bolt ventral shoe **SNS02** & dorsal split mast clamp **MST01** + Al mast + GRP radome (`NP-07`); snap T200 leads into exterior **CBL02** fairleads; close tail **EXT05** & nose **EXT01**.

## 8. Access & Maintenance Provisions
Unfastening 4x M3 SHCS lifts **EXT07_Mid_Service_Access_Hatch** on top of EXT03 to reach M10 penetrators & purge valve without fairing tear-down. Removing 4 aft M6 nuts & sliding off EXT05/EXT04 exposes the Aft End-Cap for full rack extraction onto FIX02.

## 9. Final Mechanical Inspection Checklist
Check: (a) 900.0 +/- 1.0 mm overall fairing length; (b) min 15.0 mm T200 duct inflow gap (R=172 H / R=145 V); (c) free propeller rotation; (d) SNS01 clear inside EXT01 nose (`19.2 mm` wall margin); (e) zero wire pinch inside Bay 1/2/3 or CBL02 clips; (f) vacuum decay pass.

## 10. Outstanding Engineering Approval Requirements
Do NOT print Folder 21 items for wet trials until: (1) **R31-NEW-03 VBE volume conflict** is decided (extend hull +100 mm vs external VBE pod for PRV01); (2) Physical 4S10P pack, Teensy 4.1, camera & sonar dimensions are measured; (3) THR01/02 pass 75 N static bending review; (4) Exact lab 3D printer model & hardened nozzle verified.

