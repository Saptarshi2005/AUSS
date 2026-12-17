"""
AUSS Revision R3.1 — Master Excel Workbooks Generator
Generates:
  1. 00 - Master Documentation/AUSS_Master_3D_Printing_BOM.xlsx
  2. 15 - 3D Printing Instructions/AUSS_3D_Printing_Priority_and_Sequence.xlsx
  3. 00 - Master Documentation/AUSS_Non_Printable_and_CNC_Components_Register.xlsx
  4. 16 - Design Verification/AUSS_Design_Assumptions_and_Issues_Register.xlsx
"""

import json
import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT = "/Users/saptarshimajumder/Desktop/AUSS/3D Models"

HDR_FILL = PatternFill("solid", fgColor="0D3B66")
SUB_FILL = PatternFill("solid", fgColor="D6EAF8")
PASS_FILL = PatternFill("solid", fgColor="D5F5E3")
WARN_FILL = PatternFill("solid", fgColor="FCF3CF")
HOLD_FILL = PatternFill("solid", fgColor="FADBD8")
ZEBRA_FILL = PatternFill("solid", fgColor="F8F9F9")

HDR_FONT = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
TITLE_FONT = Font(name="Calibri", size=14, bold=True, color="0D3B66")
SUB_FONT = Font(name="Calibri", size=10, italic=True, color="34495E")
CELL_FONT = Font(name="Calibri", size=9.5, color="1B2631")
BOLD_FONT = Font(name="Calibri", size=9.5, bold=True, color="1B2631")

THIN_SIDE = Side(style="thin", color="BDC3C7")
BORDER = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)


def style_sheet(ws, n_cols, header_row, wrap_cols=()):
    ws.views.sheetView[0].showGridLines = True
    ws.freeze_panes = f"A{header_row + 1}"
    for col in range(1, n_cols + 1):
        c = ws.cell(header_row, col)
        c.fill = HDR_FILL
        c.font = HDR_FONT
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[header_row].height = 30

    for r in range(header_row + 1, ws.max_row + 1):
        max_lines = 1
        for col in range(1, n_cols + 1):
            c = ws.cell(r, col)
            c.border = BORDER
            if not c.font or c.font == Font():
                c.font = CELL_FONT
            c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=(col in wrap_cols or True))
            val_str = str(c.value or "")
            max_lines = max(max_lines, min(5, 1 + len(val_str) // 36))
        ws.row_dimensions[r].height = max(20, max_lines * 14)

    for col in range(1, n_cols + 1):
        col_letter = get_column_letter(col)
        max_w = 12
        for r in range(header_row, ws.max_row + 1):
            v = str(ws.cell(r, col).value or "")
            if v.startswith("="):
                max_w = max(max_w, 14)
            else:
                max_w = max(max_w, min(42, len(v) + 3))
        ws.column_dimensions[col_letter].width = max_w


def build_master_bom(manifest):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Master_3D_Printing_BOM"

    ws.merge_cells("A1:Y1")
    ws["A1"] = "AUSS — MASTER 3D PRINTING BILL OF MATERIALS (REV R3.1)"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A2:Y2")
    ws["A2"] = "Controlling Baseline: AUSS-MERH-001 Rev 8.0 | BOM Rev B | PCB Rev A | Pre-Fab Corrections ISS-PRE-01..10 | Filament/time values are analytical mesh estimates (not physical slicer G-code)."
    ws["A2"].font = SUB_FONT

    headers = [
        "Sl. No.", "Part ID", "Component Name", "Purpose", "Subsystem",
        "Qty Req.", "CAD Rev", "Overall Dimensions (X x Y x Z, mm)", "Recommended Material",
        "Est. Unit Filament (g) [Analytical]", "Est. Total Filament (g) [Formula]",
        "Est. Unit Print Time (hr) [Analytical]", "Est. Total Print Time (hr) [Formula]",
        "Recommended Print Orientation", "Installed Orientation in AUSS",
        "Support Requirements", "Post-Processing Requirements",
        "Fasteners & Accessories Required", "Associated CAD / STEP Filename",
        "Associated STL / 3MF Filename", "Associated Engineering Drawing",
        "Dimensional Verification Status", "Manufacturing Readiness",
        "Dependencies", "Remarks"
    ]
    ws.append([])
    ws.append(headers)
    hrow = 4

    for idx, r in enumerate(manifest, 1):
        bname = r["base_name"]
        d = r["dims_mm"]
        dim_str = f"{d[0]:.1f} x {d[1]:.1f} x {d[2]:.1f}"
        post_proc = (
            "Remove brim/supports; acetone vapor smooth or seal outer surface w/ marine epoxy; install M3 brass heat-set inserts at 245 C"
            if "ASA" in r["material"] and "EXT" in r["part_id"]
            else "Deburr edges; clean insert bores; test-fit fasteners & check critical dimensions with 0.01 mm caliper"
        )
        row_idx = hrow + idx
        row_vals = [
            idx, r["part_id"], r["name"], r["remarks"].split(";")[0], r["folder"].split(" - ")[1],
            r["qty"], "R3.1", dim_str, r["material"],
            r["est_filament_g_unit"], f"=F{row_idx}*J{row_idx}",
            r["est_print_hr_unit"], f"=F{row_idx}*L{row_idx}",
            r["print_orient"], r["install_orient"],
            r["supports"], post_proc,
            r["fasteners"], f"{bname}.py / .scad / .step",
            f"{bname}.stl / .3mf", f"DWG_{bname}.pdf",
            r["verification_status"], r["readiness"],
            r["deps"], r["remarks"]
        ]
        ws.append(row_vals)
        # Status color coding
        c_ver = ws.cell(row_idx, 22)
        c_rdy = ws.cell(row_idx, 23)
        if "Digitally verified" in r["verification_status"]:
            c_ver.fill = PASS_FILL
        else:
            c_ver.fill = WARN_FILL
        if "Ready for controlled" in r["readiness"]:
            c_rdy.fill = PASS_FILL
        elif "Pending mechanical review" in r["readiness"]:
            c_rdy.fill = HOLD_FILL
        else:
            c_rdy.fill = WARN_FILL

    # Totals row
    tot_r = hrow + len(manifest) + 1
    ws.cell(tot_r, 3, "TOTAL (ALL 35 UNIQUE CUSTOM PARTS)").font = BOLD_FONT
    ws.cell(tot_r, 6, f"=SUM(F5:F{tot_r-1})").font = BOLD_FONT
    ws.cell(tot_r, 11, f"=SUM(K5:K{tot_r-1})").font = BOLD_FONT
    ws.cell(tot_r, 13, f"=SUM(M5:M{tot_r-1})").font = BOLD_FONT
    ws.cell(tot_r, 11).number_format = "#,##0.0"
    ws.cell(tot_r, 13).number_format = "#,##0.0"

    style_sheet(ws, len(headers), hrow)

    # Sheet 2: Filament & Slicer Summary
    ws2 = wb.create_sheet("Material_and_Slicer_Summary")
    ws2["A1"] = "AUSS R3.1 — MATERIAL CONSUMPTION & PRELIMINARY SLICER PROFILE MATRIX"
    ws2["A1"].font = TITLE_FONT
    ws2.append([])
    ws2.append(["Material", "Total Parts (pcs)", "Est. Total Filament (g)", "Est. Total Print Time (hr)",
                "Layer Height", "Perimeters", "Infill", "Nozzle Temp", "Bed Temp", "Chamber / Notes"])
    mats = [
        ("ASA", "0.20 mm", "5 walls", "40–100% Gyroid/Rect", "255–265 C", "95–105 C", "Enclosed chamber 50–60 C; UV/seawater resistant fairings"),
        ("PETG", "0.20 mm", "4–5 walls", "40–80% Gyroid", "240–250 C", "75–80 C", "Internal racks, PCB carriers, battery cradle, assembly cradles"),
        ("PETG-CF", "0.16–0.20 mm", "6–8 walls", "80–100% Rectilinear", "250–260 C", "80–85 C", "Hardened steel nozzle mandatory; thruster pylons, couplers, mast saddle"),
        ("PLA / PETG", "0.20–0.24 mm", "4 walls", "30–50% Gyroid", "210 / 245 C", "60 / 80 C", "FIT-CHECK MOCK-UPS & TEST COUPONS ONLY (Never submerge PLA)"),
        ("ASA / PETG", "0.20 mm", "4 walls", "50% Gyroid", "Per filament", "Per filament", "Priority 1 tolerance test coupons"),
        ("PETG / PA6", "0.12 mm", "4 walls", "100% Solid", "245 / 270 C", "80 C", "Tie-rod isolating bushings (operational build uses machined PTFE/PA66)"),
    ]
    for idx, (mname, lh, wl, inf, nt, bt, note) in enumerate(mats, 4):
        ws2.append([
            mname,
            f"=SUMIF(Master_3D_Printing_BOM!I5:I{tot_r-1}, A{idx}, Master_3D_Printing_BOM!F5:F{tot_r-1})",
            f"=SUMIF(Master_3D_Printing_BOM!I5:I{tot_r-1}, A{idx}, Master_3D_Printing_BOM!K5:K{tot_r-1})",
            f"=SUMIF(Master_3D_Printing_BOM!I5:I{tot_r-1}, A{idx}, Master_3D_Printing_BOM!M5:M{tot_r-1})",
            lh, wl, inf, nt, bt, note
        ])
    ws2.append(["GRAND TOTAL", f"=SUM(B4:B9)", f"=SUM(C4:C9)", f"=SUM(D4:D9)", "—", "—", "—", "—", "—",
                "Add +15% filament purge/support/test allowance before ordering spools"])
    style_sheet(ws2, 10, 3)

    out_path = os.path.join(ROOT, "00 - Master Documentation", "AUSS_Master_3D_Printing_BOM.xlsx")
    wb.save(out_path)
    print("Saved:", out_path)


def build_priority_sequence(manifest):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Printing_Priority_Sequence"

    ws.merge_cells("A1:K1")
    ws["A1"] = "AUSS — 3D PRINTING PRIORITY & SEQUENCED EXECUTION PLAN (REV R3.1)"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A2:K2")
    ws["A2"] = "RULE: Complete Priority 1 coupons & fit-checks BEFORE printing Priority 2/3 production parts. Do NOT print On-Hold items until engineering blockers close."
    ws["A2"].font = SUB_FONT

    headers = [
        "Sequence #", "Priority Tier", "Part ID", "Component Name", "Qty", "Material",
        "Dimensions (mm)", "Est. Filament (g)", "Gate / Entry Prerequisite", "Verification Acceptance Test", "Remarks"
    ]
    ws.append([])
    ws.append(headers)

    order_map = {
        "Priority 1 — Verification and Fit Checking": 1,
        "Priority 2 — Non-Critical Internal Mounts": 2,
        "Priority 3 — External Structural Prototype": 3,
        "Priority 4 — Assembly and Maintenance Accessories": 4,
        "On Hold — Engineering Review Required": 5,
    }
    sorted_m = sorted(manifest, key=lambda r: (order_map.get(r["priority"], 9), r["provisional"], r["part_id"]))

    for seq, r in enumerate(sorted_m, 1):
        d = r["dims_mm"]
        if "Priority 1" in r["priority"]:
            gate = "START IMMEDIATELY — Printer calibrated"
            acc = "Verify M3 insert pull-out, 0.20 mm interlock slip fit, Ø8.2 mm rail & Ø6.6 mm rod fit with calipers"
        elif "Priority 2" in r["priority"]:
            gate = "Pass FIX03 coupon" + (" + Measure physical COTS hardware" if r["provisional"] else "")
            acc = "Dry-fit PCB/compute boards & slide into FIX04 hull sleeve without binding"
        elif "Priority 3" in r["priority"]:
            gate = "Pass FIX03 coupon & confirm printer bed >= 205 mm Z"
            acc = "Dry-assemble 5 fairing segments + coupler rings; confirm 900.0 +/-0.5 mm L & PCD 140 mm rod pass-through"
        elif "Priority 4" in r["priority"]:
            gate = "Print alongside/after Priority 1 for bench support"
            acc = "Verify Ø160 mm fairing & Ø117 mm rack seat stably without tipping"
        else:
            gate = "HOLD — Resolve engineering/structural review & missing datasheets"
            acc = "Requires static load test / buoyancy balance / datasheet freeze prior to printing"

        ws.append([
            seq, r["priority"], r["part_id"], r["name"], r["qty"], r["material"],
            f"{d[0]:.1f} x {d[1]:.1f} x {d[2]:.1f}", r["est_filament_g_total"], gate, acc, r["remarks"]
        ])
        row_idx = 4 + seq
        c_p = ws.cell(row_idx, 2)
        if "Priority 1" in r["priority"]:
            c_p.fill = PASS_FILL
        elif "On Hold" in r["priority"]:
            c_p.fill = HOLD_FILL
        elif r["provisional"]:
            c_p.fill = WARN_FILL

    style_sheet(ws, len(headers), 4)
    out_path = os.path.join(ROOT, "15 - 3D Printing Instructions", "AUSS_3D_Printing_Priority_and_Sequence.xlsx")
    wb.save(out_path)
    print("Saved:", out_path)


def build_non_printable_register():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Non_Printable_CNC_COTS"

    ws.merge_cells("A1:H1")
    ws["A1"] = "AUSS — COMPONENTS REQUIRING CNC MACHINING, METAL FAB, OR COMMERCIAL PROCUREMENT (DO NOT 3D PRINT)"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A2:H2")
    ws["A2"] = "Ordinary FDM plastics are NOT pressure-rated and MUST NEVER replace metallic pressure vessels, sealing glands, penetrators, or GRP radomes."
    ws["A2"].font = SUB_FONT

    headers = ["Item ID", "Component Name", "BOM Ref", "Required Fabrication / Source", "Material / Rating",
               "Critical Dimensions (mm)", "Why FDM 3D Printing Is Prohibited", "Required Pre-Use Verification"]
    ws.append([])
    ws.append(headers)

    rows = [
        ("NP-01", "Main Pressure Hull Tube", "A-32 / B-01 / B-02", "CNC Lathe Turning, Bore Honing & Hard Anodising", "Al 6061-T6 Type III Hard Anodised", "OD 130.0 / ID 120.00 / L 444 (400 clear)", "FDM polymers creep, absorb water, & buckle at < 20 m; 150 m proof requires 6061-T6 (P_cr = 17.65 MPa)", "Bore ID Ra 0.4 um check; 150 m (1.51 MPa) hydrostatic proof test"),
        ("NP-02", "Forward & Aft Dual O-Ring End-Caps (Rev R3.1)", "A-33 / B-01 / B-02", "4-Axis CNC Turning & Milling + Hard Anodising", "Al 6061-T6 Type III Hard Anodised", "Flange OD 150.0 / Plug OD 119.90 / PCD 140.0", "Must hold 1.51 MPa external load & razor-smooth O-ring gland surfaces without layer-line leak paths", "Update DWG-008/009 to R3.1; gland inspect + -50 kPa vacuum + 150 m proof"),
        ("NP-03", "Longitudinal Tie-Rods & Isolating Hardware", "B-04 / B-05 / B-06", "Commercial Procurement + Lathe Cut", "316L Stainless Steel + PTFE/PA66 + Tef-Gel", "4x M6 x ~470 mm on PCD 140.0 mm", "High tensile preload & marine corrosion resistance against internal pressure / handling shock", "Torque to 4.5 Nm; dielectric isolation continuity check"),
        ("NP-04", "Radial End-Cap O-Rings (AS568-246)", "B-03", "Commercial Precision Elastomer (Parker/equiv)", "NBR 70 Shore A (lubricated w/ Molykote 111)", "CS 3.53 x ID ~113.89 mm (Qty 4)", "FDM TPU/flexibles cannot achieve impermeable elastomer compression set at 15 bar", "2-5% stretch check; visual 10x inspection; vacuum decay test"),
        ("NP-05", "Potted & WetLink M10 Cable Penetrators", "B-08 / B-09 / B-10 / B-11", "CNC Hollow Al Bolts + Epoxy / Blue Robotics COTS", "Anodised 6061 + Loctite E-30CL / WetLink JPT", "M10 x 1.5 thread + 14.5 mm face-seal", "Water wicks through microscopic gaps; unpotted/printed threads leak catastrophically", "Hydrostatic proof test each potted penetrator with cable to 1.51 MPa"),
        ("NP-06", "M10 Vacuum Purge Plug & Blanking Plugs", "B-12 / B-13", "Blue Robotics COTS / CNC Anodised Al", "Anodised Al 6061 + Dual NBR O-rings", "M10 x 1.5", "Pressure boundary seal integrity & vacuum test port sealing", "Vacuum hold -50 kPa 30 min (< 0.5 kPa rise)"),
        ("NP-07", "GRP RF-Transparent SATCOM Radome", "A-21 / A-22", "Hand-Laid E-Glass/Epoxy Composite or Qualified COTS", "E-glass / Epoxy GRP (wall >= 6–7 mm)", "ID >= 70.0 mm / OD ~84.0 mm x 85 mm H (MH-EVR-17)", "FDM prints have interlaminar micro-voids that weep water under 10-15 bar and fail buckling", "150 m (1.51 MPa) dry hydrostatic proof test prior to RockBLOCK fitment"),
        ("NP-08", "SATCOM Surfacing Mast Tube & Nylon Collar", "A-23 / A-24", "Extruded Al Tube + CNC PA6/PA66 Collar", "Hard-Anodised 6061-T6 + PA6/PA66", "OD 25.0 x 3.0 mm wall x 320 mm L", "Must resist 50 kPa wave slam bending loads without fatigue fracture", "Wave-slam bending load check; galvanic break verification"),
        ("NP-09", "VBE Hydraulic Plumbing, Pump, Valve & Bladder", "A-27..30 / B-14 / B-15", "Commercial >= 15-20 bar Hydraulic Hardware", "316 SS / Brass 1/8\" BSP + NBR/PU Bladder", "0.8-1.0 L displacement capacity", "15 bar hydraulic oil containment; FDM bursts & swells in mineral oil", "Closed-circuit 20 bar hydrostatic bench pressure test; Z=0 return test"),
        ("NP-10", "Optical Camera Dome / Flat Viewport", "B-24 / C-08", "Commercial Cast Acrylic / Qualified Housing", "DWE exploreHD 3.0 (400 m) or >= 6 mm PMMA", "Ø55 mm dome or flat 32x32 mm port", "FDM transparent filaments scatter light & implode under 1.0-1.5 MPa", "Pressure-test optical port to 150 msw in chamber"),
        ("NP-11", "Syntactic Buoyancy Foam Blocks & Trim Ballast", "B-21 / B-22", "Commercial Deep-Sea Microsphere Foam + Brass/SS", "Epoxy-Glass Microspheres (~450-575 kg/m3)", "~6.4 L internal + ~4.0 L external saddle", "Ordinary FDM infill crushes/floods at 10-15 bar, causing permanent buoyancy loss", "1.51 MPa chamber water-uptake & crush test before wet trials"),
        ("NP-12", "Internal Rack Guide Rails & Thermal Spreaders", "B-17 / B-32", "Cut Al 6061 Rod + CNC/Waterjet 6061 Plate", "6061-T6 Aluminium (Ø8 mm rods; 3-5 mm plate)", "2x Ø8x396 mm rods; 100x80x5 mm plate", "Conductive thermal path from Jetson (15 W) & 6x ESCs (15 W) to hull wall", "Dry thermal soak test (< 85 C Jetson junction)"),
        ("NP-13", "Custom 4-Layer PCBs & All COTS Electronics", "PCB-01/02/03, A-01..20", "Commercial PCB Fab (JLCPCB/PCBWay) & OEM COTS", "FR4 4L ENIG + T200s, Pixhawk, Jetson, Pi 4, 4S10P", "Per BOM Rev B & PCB Pkg Rev A", "Electronic assemblies, BLDC thrusters, Li-ion cells, & sensors", "ERC/DRC + Bring_Up bench tests + DoT clearance (RockBLOCK)"),
    ]
    for r in rows:
        ws.append(list(r))
    style_sheet(ws, len(headers), 4)
    out_path = os.path.join(ROOT, "00 - Master Documentation", "AUSS_Non_Printable_and_CNC_Components_Register.xlsx")
    wb.save(out_path)
    print("Saved:", out_path)


def build_issues_assumptions_register(collision_report):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Issues_and_Assumptions"

    ws.merge_cells("A1:G1")
    ws["A1"] = "AUSS REV R3.1 — DESIGN ASSUMPTIONS, CAD CORRECTIONS & UNRESOLVED ISSUES REGISTER"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A2:G2")
    ws["A2"] = "Consolidates Pre-Fab Issues (ISS-PRE-01..10), PCB Blockers (MECH-01..), and Newly Identified R3 Geometric/Volumetric Findings."
    ws["A2"].font = SUB_FONT

    headers = ["Issue / Assumption ID", "Severity", "Category", "Finding / Discrepancy",
               "Resolution in R3.1 CAD Package", "Residual Open Action / Approval Needed", "Status"]
    ws.append([])
    ws.append(headers)

    entries = [
        ("ISS-PRE-01", "CRITICAL", "Pressure Hull", "R3 tie-rod PCD 131.0 mm collided with Ø130.0 mm tube wall by 2.5 mm.",
         "Increased PCD to 140.0 mm across EXT02/03/04/05/06, CBL03, FIX04 & Ref End-Caps (2.0 mm radial gap confirmed).",
         "Update DWG-008/009 CNC drawings prior to machining.", "RESOLVED IN R3.1 CAD"),
        ("ISS-PRE-02", "CRITICAL", "Pressure Hull", "R3 end-cap flange OD 136.0 mm too small for PCD 140.0 mm.",
         "Enlarged flange OD to 150.0 mm (clears Ø152.0 mm fairing bore; 5.0 mm edge margin around M6 holes).",
         "CNC machine shop release review.", "RESOLVED IN R3.1 CAD"),
        ("ISS-PRE-03 + R31-NEW-01", "CRITICAL", "Propulsion", "R3 standoff R=125 mm collided with hull; further, 3D audit revealed R=145 mm still clips fairing by 10.3 mm for 45°-canted 113 mm T200s!",
         "Set horizontal M1-M4 standoff R = 172.0 mm (THR01, >= 16.7 mm true 3D water gap); vertical M5-M6 R = 145.0 mm (THR02, 15.0 mm gap).",
         "Structural load validation of PETG-CF pylons at 51.5 N thrust (or CNC 6061 upgrade).", "CAD FIXED — REVIEW REQ."),
        ("ISS-PRE-04", "CRITICAL", "Naval Architecture", "R3 dry mass (16.05 kg) exceeded max internal displacement (13.21 kgf) by -2.84 kgf.",
         "Added EXT08 streamlined external dorsal syntactic foam saddle pods (~2.0 L/side = ~4.0 L) on Mid Body.",
         "Verify exact B-21 foam density & 150 m hydrostatic crush test.", "PROVISIONAL — REVIEW REQ."),
        ("ISS-PRE-05", "MAJOR", "Internal Rack", "R3 avionics deck (106 mm @ Y=+28) had 0.05 mm bore clearance (binding).",
         "Narrowed INT03 upper deck to 92.0 mm width (R_max = 55.6 mm <= 58.5 mm bore envelope).",
         "Verify fit inside FIX04 sleeve.", "RESOLVED IN R3.1 CAD"),
        ("ISS-PRE-06 + MH-EVR-17", "MAJOR", "SATCOM Mast", "R3 monolithic 400 mm mast exceeded 300 mm Z bed; Ø65 radome too small for RockBLOCK (63.6 mm diag).",
         "Split into Ø25x320 mm Al 6061 mast + MST01 saddle + MST02 carrier + MST03 resized Ø70 ID / Ø84 OD radome mock-up.",
         "Procure/test hand-laid GRP radome (A-21) to 150 m; DoT clearance (MH-EVR-33).", "RESOLVED IN R3.1 CAD"),
        ("ISS-PRE-07 + R31-NEW-02", "CRITICAL", "Battery Packaging", "R3 pocket 76.0 mm too tight; PLUS 3D check proved R3 Y=-35 battery floor protruded 11 mm through Ø120 mm hull wall!",
         "Widened BAT01 pocket to 78.5 mm AND raised floor to Y=-41.0 mm so 75x68 mm pack clears bore (r_max=55.6 mm).",
         "Measure actual spot-welded 4S10P Samsung 35E pack before final print.", "PROVISIONAL — MEASURE PACK"),
        ("ISS-PRE-08", "MAJOR", "Optical Viewport", "Forward Ø55 mm camera dome unrated for 100 m / 150 m proof.",
         "SNS01 carrier sized for DWE exploreHD 3.0 (C-08, 400 m) or certified port; 2x Lumen LEDs spaced off-axis.",
         "Confirm final camera MPN (MH-EVR-32).", "PROVISIONAL — COTS TBD"),
        ("ISS-PRE-09 / ISS-PRE-10", "MINOR", "CAD Completeness", "R3 internal STLs were 12-triangle boxes; drawings lacked R3.1 updates.",
         "All 35 custom parts rebuilt with full bolt holes, slots, ribs, cutouts; 38 PDF drawings (35 part + 3 assembly) generated.",
         "Approve R3.1 package for Priority 1 coupon printing.", "RESOLVED IN R3.1 CAD"),
        ("MECH-01 (PCB Rev A)", "HIGH", "Custom PCBs", "PCB-01 EPDB (95x110), PCB-02 CIB (95x110), PCB-03 VBED (60x80) omitted from R3 CAD.",
         "Designed dedicated PCB01, PCB02, PCB03 carriers matching exact KiCad Rev A hole patterns & connectors.",
         "PCB Rev A external review (GNIT) & VBED SAT-EVR-07 decision.", "RESOLVED IN CAD — PCB REV."),
        ("R31-NEW-03 (VBE Volume)", "CRITICAL", "Volumetric Budget", "Full 3D packaging proves 4S10P battery + 3 PCBs + Jetson + Pi4 + Pixhawk + 6xESCs + switch + Fathom-X consume ~395 mm of the 400 mm clear internal bore; 0.8-1.0 L VBE reservoir + pump + valve CANNOT fit internally!",
         "Documented exact interference; created PRV01 provisional VBE bracket for auxiliary VBE pod or extended hull (+100 mm).",
         "Project decision required: extend hull to 500 mm OR add dedicated external VBE pressure pod.", "OPEN — ARCHITECTURE DEC."),
        ("R31-NEW-04 (Printer Bed)", "MEDIUM", "Additive Mfg", "Handbook cites 300x300 mm bed; local QIDI X-MAX is 300x250x300; March .3mf was 250x220 mm; exact lab machine unverified.",
         "Segmented all 35 parts so 100% fit <= 205 mm axial & even 250x220x250 mm conservative beds.",
         "Confirm exact AICTE IDEA Lab printer model, nozzle, & filament before slicing G-code.", "PROVISIONAL — LAB VERIFY"),
    ]
    for e in entries:
        ws.append(list(e))
        row_idx = ws.max_row
        sev = e[1]
        st = e[6]
        ws.cell(row_idx, 2).fill = HOLD_FILL if sev == "CRITICAL" else WARN_FILL
        ws.cell(row_idx, 7).fill = PASS_FILL if "RESOLVED" in st else (HOLD_FILL if "OPEN" in st else WARN_FILL)

    style_sheet(ws, len(headers), 4)
    out_path = os.path.join(ROOT, "16 - Design Verification", "AUSS_Design_Assumptions_and_Issues_Register.xlsx")
    wb.save(out_path)
    print("Saved:", out_path)


def main():
    manifest = json.load(open(os.path.join(ROOT, "16 - Design Verification", "auss_cad_verification_manifest.json")))
    collisions = json.load(open(os.path.join(ROOT, "16 - Design Verification", "auss_assembly_collision_report.json")))
    build_master_bom(manifest)
    build_priority_sequence(manifest)
    build_non_printable_register()
    build_issues_assumptions_register(collisions)


if __name__ == "__main__":
    main()
