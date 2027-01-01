# -*- coding: utf-8 -*-
"""Deliverable 05: Formula-driven Budget & Fund Utilisation (.xlsx + .pdf)."""
import os, sys, shutil
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, PieChart, Reference
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
)
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    SRC_BOM_XLSX, DIR_UPLOAD, DIR_EDITABLE, PROJECT, FINANCE,
    UPGRADE_ITEMS, BUDGET_CATEGORIES_3L,
    CH_BUDGET_COMP, CH_BUDGET_DONUT, CH_BRIDGE,
    fmt_inr, register_fonts, build_styles,
    C_NAVY, C_OCEAN, C_TEAL, C_CYAN, C_SKY, C_GOLD, C_GOLD_BG,
    C_GREEN, C_GREEN_BG, C_YELLOW, C_YELLOW_BG, C_RED, C_RED_BG,
    C_TEXT, C_MUTED, C_BORDER, C_PANEL, C_WHITE,
    HEX_NAVY, HEX_OCEAN, HEX_TEAL, HEX_GOLD, HEX_GREEN, HEX_YELLOW, HEX_RED,
    SectionBar, callout_box, kpi_strip, styled_table, make_header_footer, image_fit
)

def load_source_bom():
    wb = openpyxl.load_workbook(SRC_BOM_XLSX, data_only=True)
    ws = wb["Complete verified BOM"]
    rows = []
    for r in range(5, ws.max_row + 1):
        bid = ws.cell(r, 2).value
        if not bid:
            continue
        prio = str(ws.cell(r, 16).value or "")
        qty = float(ws.cell(r, 19).value or 0)
        unit = float(ws.cell(r, 20).value or 0)
        cash = float(ws.cell(r, 21).value or 0)
        ex_sca = qty * unit
        imp_sca = round(cash - ex_sca, 2)
        orig_ex = float(ws.cell(r, 8).value or 0)
        orig_imp = float(ws.cell(r, 9).value or 0)
        rows.append({
            "bom_id": str(bid).strip(),
            "subsystem": str(ws.cell(r, 3).value or "").strip(),
            "orig_name": str(ws.cell(r, 4).value or "").strip(),
            "orig_qty": float(ws.cell(r, 5).value or 0),
            "unit_lbl": str(ws.cell(r, 6).value or "pc").strip(),
            "orig_ex": orig_ex,
            "orig_imp": orig_imp,
            "orig_tot": round(orig_ex + orig_imp, 2),
            "origin": str(ws.cell(r, 11).value or "").strip(),
            "prio": prio,
            "stage": str(ws.cell(r, 17).value or "").strip(),
            "opt_name": str(ws.cell(r, 18).value or ws.cell(r, 4).value or "").strip(),
            "sca_qty": qty,
            "sca_unit": unit,
            "sca_ex": round(ex_sca, 2),
            "sca_imp": imp_sca,
            "sca_tot": round(cash, 2),
            "notes": str(ws.cell(r, 23).value or "").strip(),
        })
    return rows

def _thin_border():
    s = Side(border_style="thin", color="CBD5E1")
    return Border(left=s, right=s, top=s, bottom=s)

def _style_header(ws, row, ncols, fill_hex="0B1F3A", fg_hex="FFFFFF", height=24):
    fill = PatternFill("solid", fgColor=fill_hex)
    font = Font(name="Calibri", size=9.5, bold=True, color=fg_hex)
    al = Alignment(horizontal="center", vertical="center", wrap_text=True)
    b = _thin_border()
    for c in range(1, ncols + 1):
        cell = ws.cell(row, c)
        cell.fill = fill; cell.font = font; cell.alignment = al; cell.border = b
    ws.row_dimensions[row].height = height

def _title_banner(ws, title, subtitle, ncols):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncols)
    c1 = ws.cell(1, 1, title)
    c1.font = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
    c1.fill = PatternFill("solid", fgColor="0B1F3A")
    c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 28
    c2 = ws.cell(2, 1, subtitle)
    c2.font = Font(name="Calibri", size=9.5, italic=True, color="E6F4F8")
    c2.fill = PatternFill("solid", fgColor="123B66")
    c2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 19

def _set_col_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

def build_xlsx(bom_rows):
    wb = openpyxl.Workbook()
    INR_FMT = '₹#,##0.00'
    INR_INT = '₹#,##0'
    PCT_FMT = '0.0%'
    FILL_G = PatternFill("solid", fgColor="E6F4EC")
    FILL_Y = PatternFill("solid", fgColor="FEF5E1")
    FILL_R = PatternFill("solid", fgColor="FDEAEA")
    FILL_STRIPE = PatternFill("solid", fgColor="F8FAFC")
    FILL_TOT = PatternFill("solid", fgColor="E6F4F8")
    FILL_GOLD = PatternFill("solid", fgColor="FEF5E7")
    F_NORM = Font(name="Calibri", size=9, color="1E293B")
    F_BOLD = Font(name="Calibri", size=9, bold=True, color="0B1F3A")
    F_G = Font(name="Calibri", size=8.5, bold=True, color="1B7A43")
    F_Y = Font(name="Calibri", size=8.5, bold=True, color="B7791F")
    F_R = Font(name="Calibri", size=8.5, bold=True, color="B83232")
    BDR = _thin_border()

    green = [r for r in bom_rows if r["prio"].startswith("Green")]
    yellow = [r for r in bom_rows if r["prio"].startswith("Yellow")]
    borrow = [r for r in bom_rows if "Borrow" in r["prio"]]
    excluded = [r for r in bom_rows if r["prio"].startswith("Red") and "Borrow" not in r["prio"]]

    # ------------------------------------------------------------------
    # SHEET 1: Executive Dashboard
    # ------------------------------------------------------------------
    ws1 = wb.active
    ws1.title = "1_Executive_Dashboard"
    ws1.views.sheetView[0].showGridLines = True
    _title_banner(
        ws1,
        "AUSS — MADE IN JIS BUDGET & FUND UTILISATION DASHBOARD (₹3,00,000)",
        "JIS College of Engineering, Kalyani · Dept. of ECE · Lead: Saptarshi Majumder · Guide: Dr. Moumita Pal · Prepared 19 Dec 2026",
        7
    )
    # KPI strip rows 4-5
    kpis = [
        ("MADE IN JIS REQUEST", 300000, INR_INT, "0E7C86"),
        ("SCENARIO A BASE", "=SUM('2_Essential_GREEN_ScB_3L'!G5:G84)*1.05", INR_INT, "123B66"),
        ("UPGRADES (+ScA→ScB)", "=C5-D5", INR_INT, "D9822B"),
        ("PRE-CONTINGENCY (ScB)", "='3_Bridge_230k_to_300k'!D13", INR_INT, "0B1F3A"),
        ("CONTINGENCY & RESERVE", "=C5-E5", INR_INT, "B7791F"),
        ("BORROWED LAB ASSETS", "=SUM('6_Reusable_Lab_Assets'!D5:D21)", INR_INT, "1B7A43"),
        ("SPENT TO DATE", 0, INR_INT, "B83232"),
    ]
    # Put clean labeled KPI block across cols A-G
    ws1.row_dimensions[3].height = 8
    labels = [
        "Made in JIS Request (₹)", "Scenario A Core (5% Cont.)", "Incremental vs ScA (₹)",
        "ScB Pre-Contingency (₹)", "Contingency & Reserve (₹)", "Lab Assets Borrowed (@₹0)", "Spent to Date (₹)"
    ]
    formulas = [
        "='3_Bridge_230k_to_300k'!D16",
        "='3_Bridge_230k_to_300k'!C16",
        "=A5-B5",
        "='3_Bridge_230k_to_300k'!D13",
        "=A5-D5",
        "=SUM('6_Reusable_Lab_Assets'!D5:D21)",
        0,
    ]
    kcols = ["0E7C86", "123B66", "D9822B", "0B1F3A", "B7791F", "1B7A43", "B83232"]
    for i in range(7):
        cl = ws1.cell(4, i+1, labels[i])
        cl.font = Font(name="Calibri", size=8, bold=True, color="FFFFFF")
        cl.fill = PatternFill("solid", fgColor=kcols[i])
        cl.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cl.border = BDR
        cv = ws1.cell(5, i+1, formulas[i])
        cv.font = Font(name="Calibri", size=12, bold=True, color=kcols[i])
        cv.fill = PatternFill("solid", fgColor="F1F5F9")
        cv.alignment = Alignment(horizontal="center", vertical="center")
        cv.number_format = INR_INT
        cv.border = BDR
    ws1.row_dimensions[4].height = 24
    ws1.row_dimensions[5].height = 28

    # Category summary table (Rows 7-20)
    ws1.cell(7, 1, "FUNCTIONAL EXPENDITURE BREAKDOWN — ₹3,00,000 EXACT (SCENARIO B)").font = Font(name="Calibri", size=10.5, bold=True, color="0B1F3A")
    hdrs1 = ["Category", "Allocated (₹)", "% of Total", "Budget Classification", "Priority Colour", "Procurement Wave", "Key Scope"]
    for i, h in enumerate(hdrs1, 1):
        ws1.cell(8, i, h)
    _style_header(ws1, 8, 7, "123B66")

    cat_meta = [
        ("Direct Cash — Hardware", "GREEN", "Wave 1", "Pixhawk 6C, RPi 4, Teensy 4.1, microSDs, PJRC Eth."),
        ("Direct Cash — Hardware", "GREEN", "Wave 1→2", "6× IP68 BLDC (3 CW + 3 CCW), 6× 40A ESC, mounts"),
        ("Direct Cash — Hardware", "GREEN", "Wave 2", "4S6P 35E (26 cells), 60A BMS, PDB, SW1, fuses, cables"),
        ("Direct Cash — Mfg/Elec", "GREEN", "Wave 1→2", "4L EPDB+CIB fab (Indian), INA228, eFuse, MG 422B"),
        ("Direct Cash — Mfg", "GREEN", "Wave 2", "6061-T6 tube, end-caps, CNC lathe/mill, Type III anod."),
        ("Direct Cash — Hardware", "GREEN", "Wave 1→2", "Bar30 depth, BNO085 AHRS, BR D-01 HD cam, LED"),
        ("Direct Cash — Sealing", "GREEN", "Wave 2", "4× WetLink M10, 10× potted M10, O-rings, E-30CL, rods"),
        ("Direct Cash — Fab", "GREEN", "Wave 2", "4 kg ASA/PETG/PETG-CF, flooded fairing, foam, SS frame"),
        ("Direct Cash — Comms", "GREEN", "Wave 1→2", "30 m Cat6 STP tether, patch leads, QGC gamepad"),
        ("Direct Cash — Safety/Test", "GREEN", "Wave 1→3", "Vacuum + hydro test pump, 150 m proof, BME280, leak, spares"),
        ("Direct Cash — Duties", "GREEN", "Wave 1→2", "~44.08% import duty/freight/IGST on Bar30, D-01, WetLink, PJRC"),
        ("Reserve / Contingency", "YELLOW", "Wave 0–3", "5% contingency (₹14,268.26) + iteration buffer (₹366.63)"),
    ]
    for idx, ((cn, amt, _), (cls, prio, wave, note)) in enumerate(zip(BUDGET_CATEGORIES_3L, cat_meta), 9):
        ws1.cell(idx, 1, cn).font = F_NORM
        ca = ws1.cell(idx, 2, amt); ca.number_format = INR_FMT; ca.font = F_BOLD
        cp = ws1.cell(idx, 3, f"=B{idx}/$B$21"); cp.number_format = PCT_FMT; cp.font = F_NORM
        ws1.cell(idx, 4, cls).font = F_NORM
        cp_col = ws1.cell(idx, 5, prio)
        cp_col.fill = FILL_G if prio == "GREEN" else FILL_Y
        cp_col.font = F_G if prio == "GREEN" else F_Y
        cp_col.alignment = Alignment(horizontal="center")
        ws1.cell(idx, 6, wave).font = F_NORM
        ws1.cell(idx, 6).alignment = Alignment(horizontal="center")
        ws1.cell(idx, 7, note).font = F_NORM
        for c in range(1, 8):
            ws1.cell(idx, c).border = BDR
            if c != 5 and idx % 2 == 0:
                ws1.cell(idx, c).fill = FILL_STRIPE
        ws1.row_dimensions[idx].height = 17

    # Total row 21
    ws1.cell(21, 1, "TOTAL MADE IN JIS FUNDING REQUEST").font = F_BOLD
    ct = ws1.cell(21, 2, "=SUM(B9:B20)"); ct.number_format = INR_FMT; ct.font = F_BOLD
    cp = ws1.cell(21, 3, "=SUM(C9:C20)"); cp.number_format = PCT_FMT; cp.font = F_BOLD
    ws1.cell(21, 4, "100% Reconciled").font = F_BOLD
    ws1.cell(21, 5, "VERIFIED").font = F_G
    ws1.cell(21, 6, "24 Weeks").font = F_BOLD
    ws1.cell(21, 7, "Exact match to Scenario B Enhanced Prototype (+₹65.9k lab loan excluded)").font = F_BOLD
    for c in range(1, 8):
        ws1.cell(21, c).fill = FILL_TOT
        ws1.cell(21, c).border = BDR
        if c in (3, 5, 6): ws1.cell(21, c).alignment = Alignment(horizontal="center")
    ws1.row_dimensions[21].height = 20

    # Priority legend
    ws1.cell(23, 1, "COLOUR-CODING LEGEND:").font = F_BOLD
    lg = [("GREEN — Essential / Immediate Core Build", FILL_G, F_G),
          ("YELLOW — Medium Priority / Deferred Stage-2", FILL_Y, F_Y),
          ("RED — Optional / Excluded / Lab Borrowed (₹0)", FILL_R, F_R)]
    for i, (txt, fl, fn) in enumerate(lg):
        ws1.merge_cells(start_row=23, start_column=2+i*2, end_row=23, end_column=3+i*2)
        c = ws1.cell(23, 2+i*2, txt)
        c.fill = fl; c.font = fn; c.alignment = Alignment(horizontal="center", vertical="center"); c.border = BDR
        ws1.cell(23, 3+i*2).border = BDR
    ws1.row_dimensions[23].height = 19

    # Native Excel Bar Chart
    bar = BarChart()
    bar.type = "bar"
    bar.title = "AUSS ₹3,00,000 Category Allocation"
    bar.y_axis.title = None
    bar.x_axis.title = "Amount (₹)"
    bar.legend = None
    data_ref = Reference(ws1, min_col=2, min_row=8, max_row=20)
    cats_ref = Reference(ws1, min_col=1, min_row=9, max_row=20)
    bar.add_data(data_ref, titles_from_data=True)
    bar.set_categories(cats_ref)
    bar.width = 18.5; bar.height = 10.5
    bar.series[0].graphicalProperties.solidFill = "0E7C86"
    ws1.add_chart(bar, "A25")

    # Native Excel Pie Chart
    pie = PieChart()
    pie.title = "Share of ₹3,00,000 Request"
    pie.add_data(data_ref, titles_from_data=True)
    pie.set_categories(cats_ref)
    pie.width = 14.5; pie.height = 10.5
    ws1.add_chart(pie, "E25")

    _set_col_widths(ws1, [31, 15, 11, 21, 13, 13, 42])

    # ------------------------------------------------------------------
    # SHEET 2: Essential GREEN (Scenario A 80 lines + 7 ScB upgrades)
    # ------------------------------------------------------------------
    ws2 = wb.create_sheet("2_Essential_GREEN_ScB_3L")
    _title_banner(
        ws2,
        "PRIORITY GREEN — ESSENTIAL COMPONENTS FOR ₹3,00,000 ENHANCED PROTOTYPE (SCENARIO B)",
        "80 Core Scenario A Lines + Scenario B Upgrades (Exact Mathematical Reconciliation via Formulas)",
        11
    )
    h2 = ["BOM ID", "Subsystem", "Component Name & Specification", "Qty", "Unit", "Unit Cost (₹)", "Ex-Imp (₹)", "Import/IGST (₹)", "Total Cash (₹)", "Priority", "Procurement Stage / Wave"]
    for i, h in enumerate(h2, 1):
        ws2.cell(4, i, h)
    _style_header(ws2, 4, 11, "1B7A43")

    r_idx = 5
    for it in green:
        ws2.cell(r_idx, 1, it["bom_id"]).alignment = Alignment(horizontal="center")
        ws2.cell(r_idx, 2, it["subsystem"])
        ws2.cell(r_idx, 3, it["opt_name"])
        ws2.cell(r_idx, 4, it["sca_qty"]).alignment = Alignment(horizontal="center")
        ws2.cell(r_idx, 5, it["unit_lbl"]).alignment = Alignment(horizontal="center")
        cu = ws2.cell(r_idx, 6, it["sca_unit"]); cu.number_format = INR_FMT
        ce = ws2.cell(r_idx, 7, f"=D{r_idx}*F{r_idx}"); ce.number_format = INR_FMT
        ci = ws2.cell(r_idx, 8, it["sca_imp"]); ci.number_format = INR_FMT
        ct = ws2.cell(r_idx, 9, f"=G{r_idx}+H{r_idx}"); ct.number_format = INR_FMT
        cp = ws2.cell(r_idx, 10, "GREEN"); cp.fill = FILL_G; cp.font = F_G; cp.alignment = Alignment(horizontal="center")
        ws2.cell(r_idx, 11, it["stage"])
        for c in range(1, 12):
            ws2.cell(r_idx, c).border = BDR
            if c != 10:
                ws2.cell(r_idx, c).font = F_NORM
                if r_idx % 2 == 0:
                    ws2.cell(r_idx, c).fill = FILL_STRIPE
        ws2.row_dimensions[r_idx].height = 17
        r_idx += 1

    sca_end = r_idx - 1  # row 84 for 80 items
    # Subtotal ScA
    ws2.cell(r_idx, 3, "SUBTOTAL — SCENARIO A CORE (80 GREEN LINES, PRE-CONTINGENCY)").font = F_BOLD
    ws2.cell(r_idx, 7, f"=SUM(G5:G{sca_end})").number_format = INR_FMT
    ws2.cell(r_idx, 8, f"=SUM(H5:H{sca_end})").number_format = INR_FMT
    ws2.cell(r_idx, 9, f"=SUM(I5:I{sca_end})").number_format = INR_FMT
    for c in range(1, 12):
        ws2.cell(r_idx, c).fill = FILL_TOT; ws2.cell(r_idx, c).border = BDR
        if c in (7, 8, 9): ws2.cell(r_idx, c).font = F_BOLD
    ws2.row_dimensions[r_idx].height = 19
    sca_sub_row = r_idx
    r_idx += 1

    # Scenario B Upgrade lines header
    ws2.merge_cells(start_row=r_idx, start_column=1, end_row=r_idx, end_column=11)
    uh = ws2.cell(r_idx, 1, "SCENARIO B ENHANCED PROTOTYPE UPGRADES (+₹67,425.59 PRE-CONTINGENCY — INCLUDED IN ₹3,00,000 REQUEST)")
    uh.fill = PatternFill("solid", fgColor="123B66"); uh.font = Font(name="Calibri", size=9, bold=True, color="FFFFFF")
    uh.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws2.row_dimensions[r_idx].height = 20
    r_idx += 1

    up_start = r_idx
    up_ids = ["UPG-01", "UPG-02", "UPG-03", "UPG-04", "UPG-05", "UPG-06", "UPG-07"]
    for uid, (nm, rsn, ex, imp, tot) in zip(up_ids, UPGRADE_ITEMS[:7]):
        ws2.cell(r_idx, 1, uid).alignment = Alignment(horizontal="center")
        ws2.cell(r_idx, 2, "Scenario B Upgrade")
        ws2.cell(r_idx, 3, f"{nm} — {rsn}")
        ws2.cell(r_idx, 4, 1).alignment = Alignment(horizontal="center")
        ws2.cell(r_idx, 5, "lot").alignment = Alignment(horizontal="center")
        ws2.cell(r_idx, 6, ex).number_format = INR_FMT
        ws2.cell(r_idx, 7, f"=D{r_idx}*F{r_idx}").number_format = INR_FMT
        ws2.cell(r_idx, 8, imp).number_format = INR_FMT
        ws2.cell(r_idx, 9, f"=G{r_idx}+H{r_idx}").number_format = INR_FMT
        cp = ws2.cell(r_idx, 10, "GREEN"); cp.fill = FILL_G; cp.font = F_G; cp.alignment = Alignment(horizontal="center")
        ws2.cell(r_idx, 11, "Wave 1–2 (Enhanced Build)")
        for c in range(1, 12):
            ws2.cell(r_idx, c).border = BDR
            if c != 10: ws2.cell(r_idx, c).font = F_NORM; ws2.cell(r_idx, c).fill = PatternFill("solid", fgColor="E6F4F8")
        ws2.row_dimensions[r_idx].height = 19
        r_idx += 1
    up_end = r_idx - 1

    # Subtotal Upgrades
    ws2.cell(r_idx, 3, "SUBTOTAL — SCENARIO B UPGRADES (EX-CONTINGENCY)").font = F_BOLD
    ws2.cell(r_idx, 7, f"=SUM(G{up_start}:G{up_end})").number_format = INR_FMT
    ws2.cell(r_idx, 8, f"=SUM(H{up_start}:H{up_end})").number_format = INR_FMT
    ws2.cell(r_idx, 9, f"=SUM(I{up_start}:I{up_end})").number_format = INR_FMT
    for c in range(1, 12):
        ws2.cell(r_idx, c).fill = FILL_TOT; ws2.cell(r_idx, c).border = BDR
        if c in (7, 8, 9): ws2.cell(r_idx, c).font = F_BOLD
    up_sub_row = r_idx
    r_idx += 1

    # Pre-contingency combined
    ws2.cell(r_idx, 3, "TOTAL PRE-CONTINGENCY CASH OUTLAY (SCENARIO B)").font = F_BOLD
    ws2.cell(r_idx, 7, f"=G{sca_sub_row}+G{up_sub_row}").number_format = INR_FMT
    ws2.cell(r_idx, 8, f"=H{sca_sub_row}+H{up_sub_row}").number_format = INR_FMT
    ws2.cell(r_idx, 9, f"=I{sca_sub_row}+I{up_sub_row}").number_format = INR_FMT
    for c in range(1, 12):
        ws2.cell(r_idx, c).fill = FILL_GOLD; ws2.cell(r_idx, c).border = BDR
        if c in (7, 8, 9): ws2.cell(r_idx, c).font = F_BOLD
    pre_row = r_idx
    r_idx += 1

    # Contingency 5% + Rounding buffer
    ws2.cell(r_idx, 3, "Contingency Reserve (5% of Pre-Contingency)").font = F_NORM
    ws2.cell(r_idx, 9, f"=ROUND(I{pre_row}*0.05, 2)").number_format = INR_FMT
    ws2.cell(r_idx, 10, "YELLOW").fill = FILL_Y; ws2.cell(r_idx, 10).font = F_Y; ws2.cell(r_idx, 10).alignment = Alignment(horizontal="center")
    ws2.cell(r_idx, 11, "Price/shipping/rework reserve")
    for c in range(1, 12): ws2.cell(r_idx, c).border = BDR
    cont_row = r_idx
    r_idx += 1

    ws2.cell(r_idx, 3, "Prototype Iteration & Rounding Buffer (to Exact ₹3,00,000)").font = F_NORM
    ws2.cell(r_idx, 9, 366.63).number_format = INR_FMT
    ws2.cell(r_idx, 10, "YELLOW").fill = FILL_Y; ws2.cell(r_idx, 10).font = F_Y; ws2.cell(r_idx, 10).alignment = Alignment(horizontal="center")
    ws2.cell(r_idx, 11, "Minor fasteners / rounding")
    for c in range(1, 12): ws2.cell(r_idx, c).border = BDR
    buf_row = r_idx
    r_idx += 1

    ws2.cell(r_idx, 3, "GRAND TOTAL MADE IN JIS FUNDING REQUEST").font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    gt = ws2.cell(r_idx, 9, f"=I{pre_row}+I{cont_row}+I{buf_row}")
    gt.number_format = INR_FMT; gt.font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    for c in range(1, 12):
        ws2.cell(r_idx, c).fill = PatternFill("solid", fgColor="0B1F3A"); ws2.cell(r_idx, c).border = BDR
    ws2.row_dimensions[r_idx].height = 22
    ws2.freeze_panes = "A5"
    _set_col_widths(ws2, [9, 22, 46, 6, 7, 13, 13, 13, 14, 10, 28])

    # ------------------------------------------------------------------
    # SHEET 3: Bridge ₹2.30L → ₹3.00L
    # ------------------------------------------------------------------
    ws3 = wb.create_sheet("3_Bridge_230k_to_300k")
    _title_banner(ws3, "BUDGET BRIDGE: SCENARIO A (~₹2.30L) → MADE IN JIS REQUEST (₹3,00,000)",
                  "Exact justification of the additional ₹70,000 (+₹71,163.50 vs. exact Scenario A ₹2,28,836.50)", 6)
    h3 = ["Cost Line / Engineering Upgrade", "Category", "Scenario A (₹)", "Made in JIS / ScB (₹)", "Delta (₹)", "Engineering Justification"]
    for i, h in enumerate(h3, 1): ws3.cell(4, i, h)
    _style_header(ws3, 4, 6, "0B1F3A")

    bridge_rows = [
        ("Hardware & Electronics (Ex-Imp)", "Core + Upgrades", 185671.00, 234736.00, "Pixhawk 6C, D-01 cam, PCB ICs, 4× WetLink, 4S6P, PJRC"),
        ("CNC Machining & Type III Anodising", "Hull Mfg", 16500.00, 16500.00, "6061-T6 hull tube & dual O-ring end-caps (local Kalyani/Howrah)"),
        ("Custom 4-Layer PCB Fabrication (Indian Fab)", "Electronics Mfg", 0.00, 11000.00, "PCB-01 EPDB & PCB-02 CIB 4L 2oz/1oz Cu domestic fabrication"),
        ("Hydrostatic & Vacuum Proof Testing", "Testing/Safety", 11500.00, 11500.00, "150 m proof vessel, hydro pump, vacuum pump & calibrated gauge"),
        ("Import Charges, Freight & IGST (~44.08%)", "Logistics/Tax", 4268.52, 11629.11, "Bar30 + M10 vent (ScA) + D-01 + WetLink + PJRC (ScB)"),
    ]
    for i, (nm, cat, a, b, j) in enumerate(bridge_rows, 5):
        ws3.cell(i, 1, nm).font = F_BOLD
        ws3.cell(i, 2, cat).font = F_NORM
        ws3.cell(i, 3, a).number_format = INR_FMT
        ws3.cell(i, 4, b).number_format = INR_FMT
        ws3.cell(i, 5, f"=D{i}-C{i}").number_format = INR_FMT
        ws3.cell(i, 6, j).font = F_NORM
        for c in range(1, 7): ws3.cell(i, c).border = BDR
        ws3.row_dimensions[i].height = 18

    # blank spacer to keep row 13 pre-cont matching Dashboard ref!
    for r_pad in range(10, 13):
        ws3.row_dimensions[r_pad].height = 6

    ws3.cell(13, 1, "SUBTOTAL — PRE-CONTINGENCY").font = F_BOLD
    ws3.cell(13, 3, "=SUM(C5:C9)").number_format = INR_FMT
    ws3.cell(13, 4, "=SUM(D5:D9)").number_format = INR_FMT
    ws3.cell(13, 5, "=D13-C13").number_format = INR_FMT
    ws3.cell(13, 6, "Direct hardware, manufacturing, testing & import outlay").font = F_BOLD
    for c in range(1, 7): ws3.cell(13, c).fill = FILL_TOT; ws3.cell(13, c).border = BDR; ws3.cell(13, c).font = F_BOLD

    ws3.cell(14, 1, "Contingency Reserve (5%)").font = F_NORM
    ws3.cell(14, 3, "=ROUND(C13*0.05, 2)").number_format = INR_FMT
    ws3.cell(14, 4, "=ROUND(D13*0.05, 2)").number_format = INR_FMT
    ws3.cell(14, 5, "=D14-C14").number_format = INR_FMT
    ws3.cell(14, 6, "Price variance, shipping & minor rework contingency").font = F_NORM
    for c in range(1, 7): ws3.cell(14, c).border = BDR

    ws3.cell(15, 1, "Iteration & Rounding Buffer").font = F_NORM
    ws3.cell(15, 3, 0.00).number_format = INR_FMT
    ws3.cell(15, 4, 366.63).number_format = INR_FMT
    ws3.cell(15, 5, "=D15-C15").number_format = INR_FMT
    ws3.cell(15, 6, "Rounds exact ScB ₹2,99,633.37 cleanly to ₹3,00,000.00").font = F_NORM
    for c in range(1, 7): ws3.cell(15, c).border = BDR

    ws3.cell(16, 1, "GRAND TOTAL CASH BUDGET").font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    ws3.cell(16, 3, "=C13+C14+C15").number_format = INR_FMT
    ws3.cell(16, 4, "=D13+D14+D15").number_format = INR_FMT
    ws3.cell(16, 5, "=D16-C16").number_format = INR_FMT
    ws3.cell(16, 6, "Requested: ₹3,00,000 (+₹70,000 vs. ~₹2.30L historical baseline)").font = Font(name="Calibri", size=9, bold=True, color="FFFFFF")
    for c in range(1, 7):
        ws3.cell(16, c).fill = PatternFill("solid", fgColor="0B1F3A")
        ws3.cell(16, c).font = Font(name="Calibri", size=9.5, bold=True, color="FFFFFF")
        ws3.cell(16, c).border = BDR
    ws3.row_dimensions[16].height = 22

    # Detailed itemized upgrade sub-table
    ws3.cell(18, 1, "ITEMIZED ₹71,163.50 UPGRADE TABLE (SCENARIO A → SCENARIO B / ₹3,00,000)").font = F_BOLD
    for i, h in enumerate(["Upgrade Item", "Ex-Imp (₹)", "Import (₹)", "Total Delta (₹)", "Priority", "Rationale"], 1):
        ws3.cell(19, i, h)
    _style_header(ws3, 19, 6, "0E7C86")
    for idx, (nm, rsn, ex, imp, tot) in enumerate(UPGRADE_ITEMS, 20):
        ws3.cell(idx, 1, nm).font = F_NORM
        ws3.cell(idx, 2, ex).number_format = INR_FMT
        ws3.cell(idx, 3, imp).number_format = INR_FMT
        ws3.cell(idx, 4, tot if idx == 27 else f"=B{idx}+C{idx}").number_format = INR_FMT
        p = ws3.cell(idx, 5, "YELLOW" if idx == 27 else "GREEN")
        p.fill = FILL_Y if idx == 27 else FILL_G; p.font = F_Y if idx == 27 else F_G; p.alignment = Alignment(horizontal="center")
        ws3.cell(idx, 6, rsn).font = F_NORM
        for c in range(1, 7): ws3.cell(idx, c).border = BDR
        ws3.row_dimensions[idx].height = 18
    ws3.cell(28, 1, "TOTAL DELTA (ScA → Made in JIS ₹3,00,000)").font = F_BOLD
    ws3.cell(28, 2, "=SUM(B20:B27)").number_format = INR_FMT
    ws3.cell(28, 3, "=SUM(C20:C27)").number_format = INR_FMT
    ws3.cell(28, 4, "=SUM(D20:D27)").number_format = INR_FMT
    ws3.cell(28, 5, "CHECK").alignment = Alignment(horizontal="center")
    ws3.cell(28, 6, "=IF(ABS(D28-E16)<0.02, \"OK — Reconciles EXACTLY\", \"CHECK\")").font = F_G
    for c in range(1, 7): ws3.cell(28, c).fill = FILL_G; ws3.cell(28, c).border = BDR; ws3.cell(28, c).font = F_BOLD
    _set_col_widths(ws3, [38, 18, 15, 18, 15, 48])

    # ------------------------------------------------------------------
    # SHEET 4: Deferred YELLOW
    # ------------------------------------------------------------------
    ws4 = wb.create_sheet("4_Deferred_YELLOW_Later")
    _title_banner(ws4, "PRIORITY YELLOW — MEDIUM-PRIORITY / LATER-STAGE & STAGE-2 ITEMS (EXCLUDED FROM ₹3,00,000)",
                  "Includes Jetson Orin Nano 8 GB (Stage-2 Rev C), Ping2, Fathom-X, VBE, DoT-gated RockBLOCK 9603 & Defense-Grade Sonars", 8)
    for i, h in enumerate(["BOM ID", "Subsystem", "Component Name", "Orig Qty", "Orig Ex-Imp (₹)", "Orig Import (₹)", "Orig Total (₹)", "Deferred Reason / Note"], 1):
        ws4.cell(4, i, h)
    _style_header(ws4, 4, 8, "B7791F")
    r_idx = 5
    for it in yellow:
        ws4.cell(r_idx, 1, it["bom_id"]).alignment = Alignment(horizontal="center")
        ws4.cell(r_idx, 2, it["subsystem"])
        ws4.cell(r_idx, 3, it["orig_name"])
        ws4.cell(r_idx, 4, it["orig_qty"]).alignment = Alignment(horizontal="center")
        ws4.cell(r_idx, 5, it["orig_ex"]).number_format = INR_FMT
        ws4.cell(r_idx, 6, it["orig_imp"]).number_format = INR_FMT
        ws4.cell(r_idx, 7, f"=E{r_idx}+F{r_idx}").number_format = INR_FMT
        ws4.cell(r_idx, 8, it["notes"])
        for c in range(1, 9):
            ws4.cell(r_idx, c).border = BDR; ws4.cell(r_idx, c).font = F_NORM
            if r_idx % 2 == 0: ws4.cell(r_idx, c).fill = FILL_Y
        r_idx += 1
    ws4.cell(r_idx, 3, "TOTAL HISTORICAL DEFERRED SCOPE (INFORMATIONAL — NOT IN ₹3,00,000 REQUEST)").font = F_BOLD
    ws4.cell(r_idx, 5, f"=SUM(E5:E{r_idx-1})").number_format = INR_FMT
    ws4.cell(r_idx, 6, f"=SUM(F5:F{r_idx-1})").number_format = INR_FMT
    ws4.cell(r_idx, 7, f"=SUM(G5:G{r_idx-1})").number_format = INR_FMT
    for c in range(1, 9): ws4.cell(r_idx, c).fill = FILL_Y; ws4.cell(r_idx, c).border = BDR; ws4.cell(r_idx, c).font = F_BOLD
    ws4.freeze_panes = "A5"
    _set_col_widths(ws4, [9, 22, 42, 8, 14, 14, 14, 48])

    # ------------------------------------------------------------------
    # SHEET 5: Optional RED Excluded
    # ------------------------------------------------------------------
    ws5 = wb.create_sheet("5_Optional_RED_Excluded")
    _title_banner(ws5, "PRIORITY RED — OPTIONAL, DUPLICATE OR EXCLUDED ITEMS (₹0 IN ₹3,00,000 REQUEST)",
                  "Duplicates, superseded options, out-of-scope WPT docking & non-essential items excluded from active grant request", 6)
    for i, h in enumerate(["BOM ID", "Subsystem", "Component Name", "Orig Total (₹)", "Priority", "Exclusion Reason"], 1):
        ws5.cell(4, i, h)
    _style_header(ws5, 4, 6, "B83232")
    r_idx = 5
    for it in excluded:
        ws5.cell(r_idx, 1, it["bom_id"]).alignment = Alignment(horizontal="center")
        ws5.cell(r_idx, 2, it["subsystem"])
        ws5.cell(r_idx, 3, it["orig_name"])
        ws5.cell(r_idx, 4, it["orig_tot"]).number_format = INR_FMT
        cp = ws5.cell(r_idx, 5, "RED"); cp.fill = FILL_R; cp.font = F_R; cp.alignment = Alignment(horizontal="center")
        ws5.cell(r_idx, 6, it["notes"])
        for c in range(1, 7):
            ws5.cell(r_idx, c).border = BDR
            if c != 5: ws5.cell(r_idx, c).font = F_NORM
        r_idx += 1
    ws5.freeze_panes = "A5"
    _set_col_widths(ws5, [9, 22, 44, 15, 10, 50])

    # ------------------------------------------------------------------
    # SHEET 6: Reusable Institutional Lab Assets (17 items, ₹65,900)
    # ------------------------------------------------------------------
    ws6 = wb.create_sheet("6_Reusable_Lab_Assets")
    _title_banner(ws6, "REUSABLE INSTITUTIONAL & TEAM LAB EQUIPMENT (17 ASSETS — ₹0 CASH OUTLAY)",
                  "In-kind non-cash institutional contribution from AICTE IDEA Lab JISCE, Dept. of ECE Labs & Team", 6)
    for i, h in enumerate(["BOM ID", "Asset Name", "Source / Owner", "Est. Market Value (₹)", "Cash Outlay (₹)", "Purpose in AUSS Build"], 1):
        ws6.cell(4, i, h)
    _style_header(ws6, 4, 6, "123B66")
    r_idx = 5
    for it in borrow:
        ws6.cell(r_idx, 1, it["bom_id"]).alignment = Alignment(horizontal="center")
        ws6.cell(r_idx, 2, it["orig_name"])
        ws6.cell(r_idx, 3, "AICTE IDEA Lab / ECE Lab / Team")
        ws6.cell(r_idx, 4, it["orig_tot"]).number_format = INR_FMT
        ws6.cell(r_idx, 5, 0).number_format = INR_FMT
        ws6.cell(r_idx, 6, "Reused bench / fab / calibration tool (not purchased)")
        for c in range(1, 7):
            ws6.cell(r_idx, c).border = BDR; ws6.cell(r_idx, c).font = F_NORM
            if r_idx % 2 == 0: ws6.cell(r_idx, c).fill = FILL_STRIPE
        r_idx += 1
    ws6.cell(r_idx, 2, "TOTAL INSTITUTIONAL IN-KIND CONTRIBUTION").font = F_BOLD
    ws6.cell(r_idx, 4, f"=SUM(D5:D{r_idx-1})").number_format = INR_FMT
    ws6.cell(r_idx, 5, f"=SUM(E5:E{r_idx-1})").number_format = INR_FMT
    for c in range(1, 7): ws6.cell(r_idx, c).fill = FILL_G; ws6.cell(r_idx, c).border = BDR; ws6.cell(r_idx, c).font = F_BOLD
    _set_col_widths(ws6, [10, 38, 30, 19, 15, 38])

    # ------------------------------------------------------------------
    # SHEET 7: Tranche Utilisation Plan
    # ------------------------------------------------------------------
    ws7 = wb.create_sheet("7_Tranche_Utilisation_Plan")
    _title_banner(ws7, "FUNDING-LINKED TRANCHE DISBURSEMENT & PROCUREMENT ROADMAP",
                  "Milestone-gated release protects institutional funds and enforces safety verification before high-value purchases", 6)
    for i, h in enumerate(["Tranche", "Share", "Amount (₹)", "Release Trigger", "Weeks", "Key Funded Activities"], 1):
        ws7.cell(4, i, h)
    _style_header(ws7, 4, 6, "0E7C86")
    tranches = [
        ("Tranche 1 — Wave 1 Bench & PCBs", 0.40, "=300000*B5", "Grant Sanction (W0) & R3.1 / GNIT review start", "W0–W8", "Pixhawk 6C, RPi 4, Teensy 4.1 + PJRC, Bar30, BNO085, 1× thruster/ESC M3 test unit, 4L EPDB/CIB fab + ICs, safety tools"),
        ("Tranche 2 — Wave 2 Propulsion & Hull", 0.40, "=300000*B6", "Pass M3 Gate (1× thruster thermal/current ≤55 A)", "W8–W16", "5× remaining thrusters/ESCs, 4S6P battery + 60A BMS, 6061-T6 hull CNC & hard anodising, WetLink + potted seals, ASA 3D printing"),
        ("Tranche 3 — Proof, Trials & Closeout", 0.20, "=300000*B7", "Pass M4 Gate (150 m hydro proof & −50 kPa vacuum)", "W16–W24", "D-01 optics/tether finalisation, full integration, ballast trim, controlled tank trials, spares, final thesis/paper & reserve"),
    ]
    for idx, row in enumerate(tranches, 5):
        ws7.cell(idx, 1, row[0]).font = F_BOLD
        cp = ws7.cell(idx, 2, row[1]); cp.number_format = PCT_FMT; cp.alignment = Alignment(horizontal="center")
        ca = ws7.cell(idx, 3, row[2]); ca.number_format = INR_FMT; ca.font = F_BOLD
        ws7.cell(idx, 4, row[3]); ws7.cell(idx, 5, row[4]).alignment = Alignment(horizontal="center"); ws7.cell(idx, 6, row[5])
        for c in range(1, 7): ws7.cell(idx, c).border = BDR
        ws7.row_dimensions[idx].height = 30
    ws7.cell(8, 1, "TOTAL").font = F_BOLD
    ws7.cell(8, 2, "=SUM(B5:B7)").number_format = PCT_FMT
    ws7.cell(8, 3, "=SUM(C5:C7)").number_format = INR_FMT
    for c in range(1, 7): ws7.cell(8, c).fill = FILL_TOT; ws7.cell(8, c).border = BDR; ws7.cell(8, c).font = F_BOLD
    _set_col_widths(ws7, [30, 9, 14, 34, 10, 48])

    # ------------------------------------------------------------------
    # SHEET 8: Historical Comparison & Exclusions
    # ------------------------------------------------------------------
    ws8 = wb.create_sheet("8_Historical_Comparison")
    _title_banner(ws8, "HISTORICAL BUDGET RECONCILIATION & EXPLICIT EXCLUSIONS",
                  "Preserves historical records faithfully while explaining why ₹20L BOM & unrelated DPRs are excluded from this application", 5)
    for i, h in enumerate(["Baseline / Document", "Amount (₹)", "Delta vs. ₹3.00L", "Classification", "Audit Explanation"], 1):
        ws8.cell(4, i, h)
    _style_header(ws8, 4, 5, "0B1F3A")
    hist = [
        ("Made in JIS Request (Scenario B — ACTIVE)", 300000.00, "ACTIVE REQUEST", "Complete 6-DOF prototype w/ Pixhawk 6C, D-01, 4L PCBs, WetLink, 4S6P + 5.1% reserve"),
        ("Scenario A Core B.Tech Build (17 Dec Audit)", 228836.50, "PRIOR BASELINE", "Domestic 6-DOF prototype w/ 5% contingency; omits 4L PCBs & Pixhawk 6C"),
        ("Old Cat A ('≈ ₹2.30L' Rounded Label)", 234860.22, "HISTORICAL NOTE", "54 bench lines ONLY — 0 thrusters, 0 hull, 0 battery (incomplete as vehicle)"),
        ("Optional Stage-2 Rev C (Jetson 8GB + 4S10P)", 374702.22, "FUTURE UPGRADE", "Deferred outside this grant (+₹74,702); topside laptop runs YOLOv8 in ScB"),
        ("Old Master BOM Rev B (Pre-Cont. A+B+C+G)", 2008295.48, "EXCLUDED (RED)", "Defense-grade wish-list (₹11.2L sonar + ₹5.3L import); NOT B.Tech scope"),
        ("Old Master BOM Rev B (Incl. 15% Cont.)", 2309539.81, "EXCLUDED (RED)", "Inflated ceiling including unsuited defense sonars & DoT-held SATCOM"),
        ("Legacy AUSD Proposal (Feb 2026)", 39800.00, "EXCLUDED (RED)", "Superseded predecessor hobby concept; different team & PVC hull"),
    ]
    for idx, (nm, amt, cls, exp) in enumerate(hist, 5):
        ws8.cell(idx, 1, nm).font = F_BOLD if idx == 5 else F_NORM
        ws8.cell(idx, 2, amt).number_format = INR_FMT
        ws8.cell(idx, 3, f"=B{idx}-300000").number_format = INR_FMT
        cc = ws8.cell(idx, 4, cls); cc.alignment = Alignment(horizontal="center")
        if "ACTIVE" in cls: cc.fill = FILL_G; cc.font = F_G
        elif "EXCLUDED" in cls: cc.fill = FILL_R; cc.font = F_R
        else: cc.fill = FILL_Y; cc.font = F_Y
        ws8.cell(idx, 5, exp).font = F_NORM
        for c in range(1, 6): ws8.cell(idx, c).border = BDR
        ws8.row_dimensions[idx].height = 20
    _set_col_widths(ws8, [38, 16, 16, 18, 56])

    out_xlsx = os.path.join(DIR_UPLOAD, "05_AUSS_Budget_and_Fund_Utilisation.xlsx")
    wb.save(out_xlsx)
    shutil.copy2(out_xlsx, os.path.join(DIR_EDITABLE, "05_AUSS_Budget_and_Fund_Utilisation.xlsx"))
    return out_xlsx

def build_pdf(bom_rows):
    register_fonts()
    S = build_styles()
    out_pdf = os.path.join(DIR_UPLOAD, "05_AUSS_Budget_and_Fund_Utilisation.pdf")
    W, H = A4
    lm, rm = 34, 34
    cw = W - lm - rm
    doc = SimpleDocTemplate(
        out_pdf, pagesize=A4,
        leftMargin=lm, rightMargin=rm, topMargin=38, bottomMargin=38,
        title="AUSS — Detailed Budget and Fund Utilisation Plan",
        author="Saptarshi Majumder | JIS College of Engineering",
    )
    story = []

    # Cover header banner on page 1
    banner = Table([[Paragraph(
        f'<font name="DVB" size="7.5" color="#29B6D1">DELIVERABLE 05  ·  MADE IN JIS FINANCIAL PLAN</font><br/>'
        f'<font name="DVB" size="16" color="#FFFFFF">Detailed Budget &amp; Fund Utilisation</font><br/>'
        f'<font name="DV" size="8.2" color="#CBD5E1">AUSS — Autonomous Underwater Surveillance Submarine  |  '
        f'Reconciled ₹3,00,000 Plan (Scenario B Enhanced Research Prototype)</font>',
        ParagraphStyle("bn", leading=16)
    )]], colWidths=[cw])
    banner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_NAVY),
        ("LINEBELOW", (0, 0), (-1, 0), 3, C_GOLD),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(banner)
    story.append(Spacer(1, 8))

    story.append(kpi_strip([
        ("₹3,00,000", "FUNDING REQUEST", "Exact Made in JIS Ask", HEX_TEAL),
        ("₹2,28,837", "SCENARIO A BASE", "Prior ~₹2.30L Benchmark", HEX_OCEAN),
        ("+₹71,164", "UPGRADE DELTA", "+₹70k vs. ~₹2.30L", HEX_GOLD),
        ("₹65,900", "LAB ASSETS (@₹0)", "17 Institutional Tools", HEX_GREEN),
        ("₹0", "SPENT TO DATE", "Pre-Procurement Stage", HEX_RED),
    ], cw))
    story.append(Spacer(1, 8))

    story.append(callout_box(
        "<b>Key Financial Integrity Statement:</b> Every figure reconciles directly to the audited 166-line "
        "<i>AUSS_Final_Verified_Procurement_BOM.xlsx</i> (17 Dec 2026). The superseded ₹20,08,295.48 defense-sonar BOM "
        "(₹23.10L w/ 15% cont.) and unrelated corporate DPRs are <b>explicitly excluded</b>. Contingency is shown "
        "transparently as <b>₹14,268.26 (5.0% of pre-contingency)</b> + <b>₹366.63 rounding/iteration buffer</b> = "
        "<b>₹14,634.89</b> (5.13% of pre-contingency / 4.88% of total ₹3,00,000).",
        cw, bg=C_SKY, border=C_TEAL, pad=6
    ))
    story.append(Spacer(1, 6))

    story.append(SectionBar("1", "EXPENDITURE DISTRIBUTION (₹3,00,000 EXACT)", cw))
    story.append(Spacer(1, 4))
    story.append(image_fit(CH_BUDGET_DONUT, cw, 210))
    story.append(Spacer(1, 6))

    cat_rows = [[Paragraph("Functional Category", S["th"]), Paragraph("Amount (₹)", S["th_r"]),
                 Paragraph("% Share", S["th_r"]), Paragraph("Priority", S["th_c"])]]
    for cn, amt, _ in BUDGET_CATEGORIES_3L:
        prio = "YELLOW" if "Reserve" in cn else "GREEN"
        cat_rows.append([Paragraph(cn, S["td"]), Paragraph(fmt_inr(amt, 2), S["td_r"]),
                         Paragraph(f"{amt/300000*100:.1f}%", S["td_r"]),
                         Paragraph(f"<b>{prio}</b>", ParagraphStyle("pc", parent=S["td_c"],
                                   textColor=C_YELLOW if prio=="YELLOW" else C_GREEN))])
    cat_rows.append([Paragraph("<b>TOTAL MADE IN JIS REQUEST</b>", S["td_b"]),
                     Paragraph("<b>₹3,00,000.00</b>", S["td_rb"]),
                     Paragraph("<b>100.0%</b>", S["td_rb"]),
                     Paragraph("<b>VERIFIED</b>", ParagraphStyle("pv", parent=S["td_c"], textColor=C_GREEN))])
    ex_st = [("BACKGROUND", (0, len(cat_rows)-1), (-1, len(cat_rows)-1), C_SKY)]
    for i in range(1, len(cat_rows)-1):
        ex_st.append(("BACKGROUND", (3, i), (3, i), C_YELLOW_BG if i == len(cat_rows)-2 else C_GREEN_BG))
    story.append(styled_table(cat_rows, [cw*0.52, cw*0.18, cw*0.13, cw*0.17], font_size=7.0, pad_v=3.0, extra_styles=ex_st))

    # Page 2: Bridge & Comparison
    story.append(PageBreak())
    story.append(SectionBar("2", "JUSTIFICATION OF ADDITIONAL ₹70,000 (₹2.30L → ₹3.00L)", cw, C_GOLD))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "The earlier rounded project budget was <b>~₹2,30,000</b> (Scenario A verified total: <b>₹2,28,836.50</b>). "
        "Increasing the Made in JIS request to <b>₹3,00,000</b> (+₹70,000 vs. ₹2.30L shorthand; <b>+₹71,163.50</b> vs. exact Scenario A) "
        "upgrades AUSS from a minimal domestic-substitution build to a <b>research-grade, maintainable, safety-instrumented prototype</b> "
        "with zero artificially inflated prices.",
        S["body_sm"]
    ))
    story.append(Spacer(1, 4))
    story.append(image_fit(CH_BRIDGE, cw, 200))
    story.append(Spacer(1, 5))

    up_rows = [[Paragraph("Upgrade Item (ScA → ScB)", S["th"]), Paragraph("Ex-Imp (₹)", S["th_r"]),
                Paragraph("Import (₹)", S["th_r"]), Paragraph("Total (₹)", S["th_r"]), Paragraph("Engineering Rationale", S["th"])]]
    for nm, rsn, ex, imp, tot in UPGRADE_ITEMS:
        up_rows.append([Paragraph(f"<b>{nm}</b>", S["td"]), Paragraph(fmt_inr(ex, 0), S["td_r"]),
                        Paragraph(fmt_inr(imp, 2) if imp else "—", S["td_r"]),
                        Paragraph(f"<b>+{fmt_inr(tot, 2)}</b>", S["td_rb"]),
                        Paragraph(rsn, S["td"])])
    up_rows.append([Paragraph("<b>TOTAL INCREMENTAL DELTA</b>", S["td_b"]), Paragraph("<b>₹60,065</b>", S["td_rb"]),
                    Paragraph("<b>₹7,360.59</b>", S["td_rb"]), Paragraph("<b>+₹71,163.50</b>", S["td_rb"]),
                    Paragraph("Exact bridge: ₹2,28,836.50 + ₹71,163.50 = <b>₹3,00,000.00</b>", S["td_b"])])
    story.append(styled_table(up_rows, [cw*0.26, cw*0.11, cw*0.11, cw*0.13, cw*0.39], font_size=6.5, pad_v=3.0,
                              extra_styles=[("BACKGROUND", (0, len(up_rows)-1), (-1, len(up_rows)-1), C_GREEN_BG)]))
    story.append(Spacer(1, 8))

    story.append(SectionBar("3", "COMPARISON WITH HISTORICAL & ALTERNATIVE BASELINES", cw, C_OCEAN))
    story.append(Spacer(1, 4))
    story.append(image_fit(CH_BUDGET_COMP, cw, 200))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<b>Optional Stage-2 Upgrade Disclosure (Proposed Rev C — ₹3,74,702):</b> Adding an onboard <i>NVIDIA Jetson Orin Nano Super 8 GB</i> "
        "ecosystem (NVMe SSD, GbE switch, thermal bracket) and upgrading from 4S6P to 4S10P adds ₹74,702 above the ₹3,00,000 Made in JIS ceiling. "
        "Within this grant, YOLOv8 object detection runs cleanly on the topside laptop over the 30 m Cat6 Ethernet tether.",
        S["body_sm"]
    ))

    # Page 3: Essential Green BOM Summary (All 80 lines compact!)
    story.append(PageBreak())
    story.append(SectionBar("4", "ESSENTIAL GREEN-PRIORITY PROCUREMENT SCHEDULE (SCENARIO A CORE: 80 LINES)", cw, C_GREEN))
    story.append(Spacer(1, 3))
    story.append(Paragraph(
        "All 80 core GREEN lines from <i>AUSS_Final_Verified_Procurement_BOM.xlsx</i> (plus the 7 Scenario B upgrades on Page 2) "
        "are required for a safe, watertight, 6-DOF, proof-tested prototype. Colours: "
        "<font color='#1B7A43'><b>GREEN</b></font> = Essential · "
        "<font color='#B7791F'><b>YELLOW</b></font> = Later/Deferred · "
        "<font color='#B83232'><b>RED</b></font> = Optional/Excluded.",
        S["body_sm"]
    ))
    story.append(Spacer(1, 3))

    green_lines = [r for r in bom_rows if r["prio"].startswith("Green")]
    g_tbl = [[Paragraph("ID", S["th_c"]), Paragraph("Component (Verified / Optimized)", S["th"]),
              Paragraph("Qty", S["th_c"]), Paragraph("Total (₹)", S["th_r"]), Paragraph("Stage", S["th"])]]
    for it in green_lines[:40]:
        g_tbl.append([
            Paragraph(it["bom_id"], S["td_c"]),
            Paragraph(it["opt_name"][:62], S["td"]),
            Paragraph(f"{it['sca_qty']:g}", S["td_c"]),
            Paragraph(fmt_inr(it["sca_tot"], 2 if it["sca_imp"] else 0), S["td_r"]),
            Paragraph(it["stage"].replace("Wave ", "W")[:26], S["td"]),
        ])
    story.append(styled_table(g_tbl, [cw*0.08, cw*0.48, cw*0.06, cw*0.14, cw*0.24], font_size=6.1, pad_v=2.0, pad_h=3.5, header_bg=C_GREEN))

    story.append(PageBreak())
    story.append(SectionBar("4B", "ESSENTIAL GREEN-PRIORITY SCHEDULE (CONT. — LINES 41–80)", cw, C_GREEN))
    story.append(Spacer(1, 3))
    g_tbl2 = [[Paragraph("ID", S["th_c"]), Paragraph("Component (Verified / Optimized)", S["th"]),
               Paragraph("Qty", S["th_c"]), Paragraph("Total (₹)", S["th_r"]), Paragraph("Stage", S["th"])]]
    for it in green_lines[40:]:
        g_tbl2.append([
            Paragraph(it["bom_id"], S["td_c"]),
            Paragraph(it["opt_name"][:62], S["td"]),
            Paragraph(f"{it['sca_qty']:g}", S["td_c"]),
            Paragraph(fmt_inr(it["sca_tot"], 2 if it["sca_imp"] else 0), S["td_r"]),
            Paragraph(it["stage"].replace("Wave ", "W")[:26], S["td"]),
        ])
    g_tbl2.append([Paragraph("—", S["td_c"]), Paragraph("<b>SCENARIO A CORE SUBTOTAL (80 LINES, EX-CONT.)</b>", S["td_b"]),
                   Paragraph("80", S["td_c"]), Paragraph("<b>₹2,17,939.52</b>", S["td_rb"]), Paragraph("Incl. ₹4,268.52 import", S["td"])])
    story.append(styled_table(g_tbl2, [cw*0.08, cw*0.48, cw*0.06, cw*0.14, cw*0.24], font_size=6.1, pad_v=2.0, pad_h=3.5, header_bg=C_GREEN,
                              extra_styles=[("BACKGROUND", (0, len(g_tbl2)-1), (-1, len(g_tbl2)-1), C_SKY)]))
    story.append(Spacer(1, 6))

    # Tranche plan on bottom of page 4
    story.append(SectionBar("5", "MILESTONE-LINKED FUNDING TRANCHE PLAN (₹3,00,000)", cw, C_NAVY))
    story.append(Spacer(1, 4))
    tr_rows = [
        [Paragraph("Tranche", S["th"]), Paragraph("Amount (₹)", S["th_r"]), Paragraph("Release Gate", S["th"]), Paragraph("Funded Deliverables", S["th"])],
        [Paragraph("<b>Tranche 1 (40%)</b>", S["td_b"]), Paragraph("<b>₹1,20,000</b>", S["td_rb"]),
         Paragraph("Grant Sanction (W0)", S["td"]), Paragraph("Wave 1 bench stack, Pixhawk 6C, RPi 4, Teensy+PJRC, Bar30, BNO085, 1× M3 test thruster, 4L PCB fab & ICs", S["td"])],
        [Paragraph("<b>Tranche 2 (40%)</b>", S["td_b"]), Paragraph("<b>₹1,20,000</b>", S["td_rb"]),
         Paragraph("Pass M3 Gate (≤55 A)", S["td"]), Paragraph("5× thrusters/ESCs, 4S6P pack + 60A BMS, 6061-T6 CNC hull & anodising, WetLink + potted seals, ASA 3D print", S["td"])],
        [Paragraph("<b>Tranche 3 (20%)</b>", S["td_b"]), Paragraph("<b>₹60,000</b>", S["td_rb"]),
         Paragraph("Pass M4 Proof (150 m)", S["td"]), Paragraph("BR D-01 optics, tether integration, controlled tank trials, spares, documentation & contingency balance", S["td"])],
    ]
    story.append(styled_table(tr_rows, [cw*0.18, cw*0.14, cw*0.20, cw*0.48], font_size=6.8, pad_v=3.5))

    # Page 5: Deferred, Excluded, Reusable Lab Assets & Governance
    story.append(PageBreak())
    story.append(SectionBar("6", "BORROWED INSTITUTIONAL LAB ASSETS (17 TOOLS — ₹0 CASH OUTLAY)", cw, C_OCEAN))
    story.append(Spacer(1, 3))
    borrow = [r for r in bom_rows if "Borrow" in r["prio"]]
    b_rows = [[Paragraph("ID", S["th_c"]), Paragraph("Reusable Equipment / Tool", S["th"]), Paragraph("Est. Value (₹)", S["th_r"]), Paragraph("Cash (₹)", S["th_r"])]]
    for it in borrow:
        b_rows.append([Paragraph(it["bom_id"], S["td_c"]), Paragraph(it["orig_name"], S["td"]),
                       Paragraph(fmt_inr(it["orig_tot"], 0), S["td_r"]), Paragraph("₹0", S["td_r"])])
    b_rows.append([Paragraph("—", S["td_c"]), Paragraph("<b>TOTAL IN-KIND INSTITUTIONAL CONTRIBUTION (AICTE IDEA LAB / ECE LAB)</b>", S["td_b"]),
                   Paragraph("<b>₹65,900</b>", S["td_rb"]), Paragraph("<b>₹0</b>", S["td_rb"])])
    story.append(styled_table(b_rows, [cw*0.11, cw*0.58, cw*0.18, cw*0.13], font_size=6.6, pad_v=2.3,
                              extra_styles=[("BACKGROUND", (0, len(b_rows)-1), (-1, len(b_rows)-1), C_GREEN_BG)]))
    story.append(Spacer(1, 8))

    story.append(SectionBar("7", "PRIORITY SEPARATION — DEFERRED (YELLOW) & EXCLUDED (RED) SUMMARY", cw, C_YELLOW))
    story.append(Spacer(1, 4))
    sep_rows = [
        [Paragraph("Priority Class", S["th"]), Paragraph("Lines", S["th_c"]), Paragraph("Included in ₹3L?", S["th_c"]), Paragraph("Representative Items & Rationale", S["th"])],
        [Paragraph("<b>GREEN — Essential Core + ScB</b>", ParagraphStyle("g", parent=S["td_b"], textColor=C_GREEN)),
         Paragraph("80 + 7", S["td_c"]), Paragraph("<b>YES (₹2,85,365)</b>", S["td_c"]),
         Paragraph("Complete 6-DOF vehicle: Pixhawk 6C, RPi 4, Teensy 4.1, 6× thrusters/ESCs, Bar30, BNO085, D-01 cam, 4L PCBs, 4S6P, CNC 6061-T6 hull, WetLink, 150 m proof, Cat6 tether.", S["td"])],
        [Paragraph("<b>YELLOW — Deferred / Later</b>", ParagraphStyle("y", parent=S["td_b"], textColor=C_YELLOW)),
         Paragraph("56*", S["td_c"]), Paragraph("NO (₹0)", S["td_c"]),
         Paragraph("Jetson Orin Nano 8 GB (Stage-2 Rev C), Ping2 altimeter, PMW3901 flow, Fathom-X, VBE hydraulics, DoT-held RockBLOCK 9603, Ping360 & Omniscan 450 SS sonars. *(Includes ScB items shown separately above.)", S["td"])],
        [Paragraph("<b>RED — Excluded / Duplicates</b>", ParagraphStyle("r", parent=S["td_b"], textColor=C_RED)),
         Paragraph("13", S["td_c"]), Paragraph("NO (₹0)", S["td_c"]),
         Paragraph("Duplicate fittings, spare MCUs/ESCs, superseded camera alt., out-of-scope WPT docking hardware.", S["td"])],
        [Paragraph("<b>RED — Borrowed Lab Tools</b>", ParagraphStyle("rb", parent=S["td_b"], textColor=C_OCEAN)),
         Paragraph("17", S["td_c"]), Paragraph("In-Kind (₹65.9k)", S["td_c"]),
         Paragraph("Oscilloscope, bench PSU, hot-air/soldering stations, spot welder, DMM, crimpers, 3D printer, calipers.", S["td"])],
    ]
    story.append(styled_table(sep_rows, [cw*0.27, cw*0.09, cw*0.16, cw*0.48], font_size=6.8, pad_v=3.5,
                              extra_styles=[
                                  ("BACKGROUND", (0, 1), (0, 1), C_GREEN_BG),
                                  ("BACKGROUND", (0, 2), (0, 2), C_YELLOW_BG),
                                  ("BACKGROUND", (0, 3), (0, 3), C_RED_BG),
                                  ("BACKGROUND", (0, 4), (0, 4), C_SKY),
                              ]))
    story.append(Spacer(1, 6))
    story.append(callout_box(
        "<b>Procurement Governance:</b> Every purchase will be backed by competitive domestic quotations (Robu.in, Evelta, Robocraze, LionCircuits/PCBPower, local Kalyani/Howrah CNC), "
        "GST tax invoices, and supervisor sign-off by <b>Dr. Moumita Pal</b>. No Wave 2 hull/thruster batch purchase occurs until Wave 1 M3 single-thruster current/thermal tests pass.",
        cw, bg=C_GOLD_BG, border=C_GOLD, pad=6
    ))

    hf = make_header_footer("Budget & Fund Utilisation", "AUSS-MIJ-2026-D05", skip_first=True)
    doc.build(story, onFirstPage=hf, onLaterPages=hf)
    return out_pdf

if __name__ == "__main__":
    rows = load_source_bom()
    print(f"Loaded {len(rows)} BOM lines from authoritative workbook.")
    print("Wrote:", build_xlsx(rows))
    print("Wrote:", build_pdf(rows))
