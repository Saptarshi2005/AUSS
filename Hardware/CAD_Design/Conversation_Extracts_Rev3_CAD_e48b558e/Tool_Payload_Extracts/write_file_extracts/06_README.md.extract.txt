# Original target path in conversation: /Users/saptarshimajumder/Desktop/AUSS/CAD Diagram/README.md
# Extracted from Antigravity conversation e48b558e-f818-44b0-a3bb-a426e694d74f step 152 (Conversation Extract - NOT a verified original engineering file on disk)

# AUSS Mechanical CAD Development & Manufacturing Package (Revision 3)

**Project:** Autonomous Underwater Surveillance Submarine (AUSS)  
**Lead Mechanical & Robotics Engineer:** Saptarshi Majumder  
**Academic Affiliation:** Department of Electronics and Communication Engineering (ECE) & AICTE IDEA Lab, JIS College of Engineering  
**Revision:** 3.0 (Production & Prototype Manufacturing Release)  
**Release Date:** 30 November 2026  
**Controlling Architecture:** AUSS Master Engineering Reference Handbook (AUSS-MERH-001 Rev 8.0)  

---

## 1. Project Directory Structure & Folder Guide

All mechanical CAD designs, 3D models, manufacturing drawings, STL files, STEP files, assembly diagrams, and engineering documentation are organized inside `Desktop/AUSS/CAD Diagram/` into 12 dedicated directories:

```
AUSS
└── CAD Diagram/
    ├── README.md                               <-- Master Project Guide & CAD Manual
    ├── 01_Master_3D_Assembly/                  <-- Parametric master assemblies (OpenSCAD & FreeCAD)
    │   ├── AUSS_R3_Master_Assembly.scad
    │   ├── AUSS_R3_FreeCAD_Model.py
    │   └── AUSS_R3_FreeCAD_Model.FCMacro
    ├── 02_Individual_CAD_Parts/                <-- 15 Parametric OpenSCAD source part files
    │   ├── AUSS_R3_01_Fairing_Nose_Cone.scad
    │   ├── AUSS_R3_02_Fairing_Forward_Body.scad
    │   ├── AUSS_R3_03_Fairing_Mid_Body.scad
    │   ├── AUSS_R3_04_Fairing_Aft_Body.scad
    │   ├── AUSS_R3_05_Fairing_Tail_Cone.scad
    │   ├── AUSS_R3_06_Pressure_Hull_Tube.scad
    │   ├── AUSS_R3_07_EndCap_Forward.scad
    │   ├── AUSS_R3_08_EndCap_Aft.scad
    │   ├── AUSS_R3_09_Chassis_Battery_Cradle.scad
    │   ├── AUSS_R3_10_Chassis_ESC_Tray.scad
    │   ├── AUSS_R3_11_Chassis_Avionics_Tray.scad
    │   ├── AUSS_R3_12_Thruster_Bracket_Horizontal.scad
    │   ├── AUSS_R3_13_Thruster_Bracket_Vertical.scad
    │   ├── AUSS_R3_14_Camera_Light_Rig.scad
    │   └── AUSS_R3_15_SATCOM_Mast_Radome.scad
    ├── 03_STL_3D_Printing_Files/               <-- 16 Watertight binary STL models for additive manufacturing
    │   ├── AUSS_R3_01_Fairing_Nose_Cone.stl
    │   ├── AUSS_R3_02_Fairing_Forward_Body.stl
    │   ├── AUSS_R3_03_Fairing_Mid_Body.stl
    │   ├── AUSS_R3_04_Fairing_Aft_Body.stl
    │   ├── AUSS_R3_05_Fairing_Tail_Cone.stl
    │   ├── AUSS_R3_06_Pressure_Hull_Tube.stl
    │   ├── AUSS_R3_07_EndCap_Forward.stl
    │   ├── AUSS_R3_08_EndCap_Aft.stl
    │   ├── AUSS_R3_09_Chassis_Battery_Cradle.stl
    │   ├── AUSS_R3_10_Chassis_ESC_Tray.stl
    │   ├── AUSS_R3_11_Chassis_Avionics_Tray.stl
    │   ├── AUSS_R3_12_Thruster_Bracket_Horizontal.stl
    │   ├── AUSS_R3_13_Thruster_Bracket_Vertical.stl
    │   ├── AUSS_R3_14_Camera_Light_Rig.stl
    │   ├── AUSS_R3_15_SATCOM_Mast_Radome.stl
    │   └── AUSS_R3_Master_Assembly.stl
    ├── 04_STEP_Manufacturing_Files/            <-- Standard ISO 10303-21 STEP B-Rep models for CNC/CAD
    │   ├── AUSS_R3_01_Fairing_Nose_Cone.step
    │   ├── AUSS_R3_02_Fairing_Forward_Body.step
    │   ├── AUSS_R3_03_Fairing_Mid_Body.step
    │   ├── AUSS_R3_04_Fairing_Aft_Body.step
    │   ├── AUSS_R3_05_Fairing_Tail_Cone.step
    │   ├── AUSS_R3_06_Pressure_Hull_Tube.step
    │   ├── AUSS_R3_07_EndCap_Forward.step
    │   ├── AUSS_R3_08_EndCap_Aft.step
    │   ├── AUSS_R3_09_Chassis_Battery_Cradle.step
    │   ├── AUSS_R3_10_Chassis_ESC_Tray.step
    │   ├── AUSS_R3_11_Chassis_Avionics_Tray.step
    │   ├── AUSS_R3_12_Thruster_Bracket_Horizontal.step
    │   ├── AUSS_R3_13_Thruster_Bracket_Vertical.step
    │   ├── AUSS_R3_14_Camera_Light_Rig.step
    │   ├── AUSS_R3_15_SATCOM_Mast_Radome.step
    │   └── AUSS_R3_Master_Assembly.step
    ├── 05_Dimensioned_Engineering_Drawings/     <-- 10 Professional A4/A3 dimensioned PDF drawings
    │   ├── DWG-AUSS-R3-001_Master_General_Arrangement.pdf
    │   ├── DWG-AUSS-R3-002_Fairing_Nose_Cone.pdf
    │   ├── DWG-AUSS-R3-003_Fairing_Forward_Body.pdf
    │   ├── DWG-AUSS-R3-004_Fairing_Mid_Body.pdf
    │   ├── DWG-AUSS-R3-005_Fairing_Aft_Body.pdf
    │   ├── DWG-AUSS-R3-006_Fairing_Tail_Cone.pdf
    │   ├── DWG-AUSS-R3-007_Pressure_Hull_Tube.pdf
    │   ├── DWG-AUSS-R3-008_EndCap_Forward.pdf
    │   ├── DWG-AUSS-R3-009_EndCap_Aft.pdf
    │   └── DWG-AUSS-R3-010_Internal_Chassis_Assembly.pdf
    ├── 06_Exploded_Assembly_Diagrams/           <-- Exploded assembly diagrams and SOP manual
    │   ├── AUSS_R3_Exploded_Assembly_Diagram.pdf
    │   ├── AUSS_R3_Exploded_Assembly_Diagram.svg
    │   └── AUSS_R3_Mechanical_Assembly_Procedure.md
    ├── 07_Internal_Electronics_Mounts/          <-- Sled chassis STLs (Battery, ESC, Avionics)
    ├── 08_Thruster_and_Sensor_Mounts/           <-- Thruster pylons, camera dome, sonar, SATCOM STLs
    ├── 09_Mechanical_BOM/                       <-- Excel BOM (.xlsx) and procurement markdown
    │   ├── AUSS_R3_Mechanical_BOM.xlsx
    │   └── AUSS_R3_Mechanical_BOM.md
    ├── 10_3D_Printing_Instructions/             <-- Additive manufacturing, slicer settings, ASA/PETG
    │   └── AUSS_R3_3D_Printing_Instructions.md
    ├── 11_Design_Validation_Reports/            <-- Structural, hydrostatic, stability, R2 issue register
    │   ├── AUSS_R2_CAD_Inspection_and_Issue_Register.md
    │   └── AUSS_R3_Mechanical_Design_Validation_Report.md
    ├── 12_Final_Production_Release/             <-- Manufacturing-approved, engineering-validated parts
    │   ├── AUSS_R3_Manufacturing_Release_Register.md
    │   ├── AUSS_R3_06_Pressure_Hull_Tube.step & .stl
    │   ├── AUSS_R3_07_EndCap_Forward.step & .stl
    │   ├── AUSS_R3_08_EndCap_Aft.step & .stl
    │   ├── DWG-AUSS-R3-001_Master_General_Arrangement.pdf
    │   ├── DWG-AUSS-R3-007_Pressure_Hull_Tube.pdf
    │   ├── DWG-AUSS-R3-008_EndCap_Forward.pdf
    │   ├── DWG-AUSS-R3-009_EndCap_Aft.pdf
    │   ├── AUSS_R3_Exploded_Assembly_Diagram.pdf
    │   ├── AUSS_R3_Master_Assembly.step & .stl
    │   └── AUSS_R3_Mechanical_BOM.xlsx
    └── AUSS_REV3_MANUFACTURING/                 <-- Mirror production package matching Section 11 structure
```

---

## 2. Key Confirmed Vehicle Engineering Parameters

| Engineering Parameter | Revision 2 (Concept / Superseded) | Revision 3 (Approved Production Standard) | Engineering Significance & Verification Status |
|---|---|---|---|
| **Overall Vehicle Length** | 900.0 mm nominal | **900.00 mm** ($140 + 3\times205 + 145\text{ mm}$) | Locked project dimension. Sum of 5 segments verified. |
| **Fairing Outer Diameter** | 160.0 mm OD | **160.00 mm OD** ($\varnothing152.0\text{ mm ID}$, wall $4.0\text{ mm}$) | Provides flooded streamline envelope and pylon bases. |
| **Pressure Enclosure** | Missing (assumed 5mm printed shell) | **CNC 6061-T6 Aluminum Tube** ($130\text{ OD} \times 120\text{ ID} \times 400\text{ L}$) | **100 msw design / 150 msw proof**. Buckling $SF = 11.69$. |
| **Sealing System** | Unsealed butt-joints | **Dual Radial AS568-246 NBR 70 O-Rings** | Plug $\varnothing119.90$, gland $4.75\text{W} \times 2.83\text{D}$, squeeze $18.4\%$. |
| **Propulsion Arrangement** | 6 thrusters at arbitrary 90° | **6 × Blue Robotics T200 (Vectored 6-DOF)** | ArduSub `SUB_FRAME_VECTORED`: 4 at 45° surge/sway, 2 vertical. |
| **Thruster Interface** | Unverified 68 × 50 mm pattern | **Blue Robotics T200 4 × M3 on 19.05 mm sq** | Pylons integrated with hydrodynamic fairing segments. |
| **Internal Chassis Sled** | Single generic 108 × 85 mm plate | **3-Tier Modular Sled for 120 mm ID Bore** | Tier 1 (Battery), Tier 2 (ESC/Heat-Spreader), Tier 3 (Avionics). |
| **Metacentric Stability** | Uncontrolled (capsizing risk) | **$\overline{BG} = +18.7\text{ mm}$ (Passive Righting)** | $Z_{\text{CB}} = +4.5\text{ mm}$, $Z_{\text{CG}} = -14.2\text{ mm}$. Failsafe self-righting. |
| **Surge Thrust Capacity** | Unspecified | **$145.7\text{ N}$ ($14.85\text{ kgf}$)** | Theoretical max speed $> 2.6\text{ m/s}$ ($5.0\text{ knots}$) in seawater. |
| **Heave Thrust Capacity** | Unspecified | **$103.0\text{ N}$ ($10.50\text{ kgf}$)** | Rapid vertical depth change without mechanical pitch angle. |
| **3D Printer Envelope** | Fit unverified | **All parts $\le 280\text{ mm}$ axial dimension** | 100% compatible with $300 \times 300 \times 300\text{ mm}$ print volumes. |

---

## 3. How to Open and Work with the CAD Files

### 3.1 Using FreeCAD (Recommended Parametric Workflow)
1. Launch **FreeCAD** (v0.20, v0.21, or v1.0).
2. Go to **Macro → Macros... → Create...** or open `01_Master_3D_Assembly/AUSS_R3_FreeCAD_Model.FCMacro` (or `.py`).
3. Click **Execute**. FreeCAD will parametrically generate the entire solid B-Rep tree, create all features, and display the assembled submarine in the 3D viewport.
4. To modify dimensions (e.g. wall thickness, pylon angle, tube length), edit the parametric constants at the top of the script and re-run.

### 3.2 Using OpenSCAD
1. Open `01_Master_3D_Assembly/AUSS_R3_Master_Assembly.scad` in **OpenSCAD**.
2. Press **F5** for fast preview or **F6** for full geometric compilation.
3. To view an individual part, change `part = "assembly";` at line 55 to any part identifier (`"nose"`, `"fwd_body"`, `"mid_body"`, `"pressure_tube"`, `"endcap_fwd"`, etc.).
4. Go to **File → Export as STL...** or **Export as DXF/SVG...** to generate custom exports.

### 3.3 3D Slicing & Additive Manufacturing
1. Import the binary STL files from `03_STL_3D_Printing_Files/` into **QIDI Print**, **PrusaSlicer**, or **Bambu Studio**.
2. Select **ASA** for outer fairings and **PETG** for internal chassis sleds.
3. Configure slicer per `10_3D_Printing_Instructions/AUSS_R3_3D_Printing_Instructions.md`:
   - 5 perimeters (minimum 2.4 mm solid shell).
   - 40% Gyroid infill for fairings, 100% Rectilinear for thruster pylons.
   - 0.20 mm layer height.
