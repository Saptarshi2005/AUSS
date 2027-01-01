# -*- coding: utf-8 -*-
"""
Single source of truth for all AUSS Made in JIS Funding Submission deliverables.
All figures, names, roll numbers, specifications, and financial reconciliations are
verified against authoritative workspace files as of 19 December 2026.
"""
import os
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import Table, TableStyle, Paragraph, Spacer, Flowable

# ---------------------------------------------------------------------------
# PATHS
# ---------------------------------------------------------------------------
AUSS_ROOT = "/Users/saptarshimajumder/Desktop/AUSS"
SUB_ROOT = os.path.join(AUSS_ROOT, "Made_in_JIS_Funding_Submission")
DIR_ONLINE = os.path.join(SUB_ROOT, "01_Online_Application")
DIR_UPLOAD = os.path.join(SUB_ROOT, "02_Final_Upload_Ready_Documents")
DIR_EDITABLE = os.path.join(SUB_ROOT, "03_Editable_Source_Files")
DIR_EVIDENCE = os.path.join(SUB_ROOT, "04_Supporting_Evidence")
DIR_CHECKLIST = os.path.join(SUB_ROOT, "05_Verification_and_Submission_Checklist")

SCRATCH = "/Users/saptarshimajumder/.gemini/antigravity/brain/29240072-79ef-49e5-9b4a-66c67a2bda08/scratch"
CHART_DIR = os.path.join(SCRATCH, "charts")
QA_DIR = os.path.join(SCRATCH, "qa")
os.makedirs(CHART_DIR, exist_ok=True)
os.makedirs(QA_DIR, exist_ok=True)

# Verified source asset paths (read-only)
SRC_BOM_XLSX = os.path.join(AUSS_ROOT, "Budget Audit and Cost Optimization/AUSS_Final_Verified_Procurement_BOM.xlsx")
SRC_REV_C_XLSX = os.path.join(AUSS_ROOT, "Electrical Diagram Verification and Final Procurement/05_AUSS_Final_Verified_Hardware_Procurement_List.xlsx")
SRC_3DP_BOM = os.path.join(AUSS_ROOT, "3D Models/00 - Master Documentation/AUSS_Master_3D_Printing_BOM.xlsx")

IMG_CAD_COMPLETE = os.path.join(AUSS_ROOT, "3D Models/01 - Complete AUSS Assembly/AUSS_Complete_Assembly_Preview_R31.png")
IMG_CAD_EXPLODED = os.path.join(AUSS_ROOT, "3D Models/01 - Complete AUSS Assembly/AUSS_Exploded_Assembly_Preview_R31.png")
IMG_CAD_PACKAGING = os.path.join(AUSS_ROOT, "3D Models/01 - Complete AUSS Assembly/AUSS_Internal_Hull_Packaging_Diagram_R31.png")
IMG_WIRING = os.path.join(AUSS_ROOT, "Electrical Diagram Verification and Final Procurement/03_AUSS_Corrected_Master_Electrical_Wiring_Diagram.png")
IMG_PCB_SUB = os.path.join(AUSS_ROOT, "Electrical Diagram Verification and Final Procurement/03b_AUSS_PCB_Power_and_Grounding_Subsystem.png")
IMG_ARCH = os.path.join(AUSS_ROOT, "Paper/AUSS_LaTeX_Source_Project/figures/diagrams/d01_architecture.png")
IMG_MECH = os.path.join(AUSS_ROOT, "Paper/AUSS_LaTeX_Source_Project/figures/diagrams/d02_mechanical.png")
IMG_CTRL = os.path.join(AUSS_ROOT, "Paper/AUSS_LaTeX_Source_Project/figures/diagrams/d04_controllers.png")
IMG_NAV = os.path.join(AUSS_ROOT, "Paper/AUSS_LaTeX_Source_Project/figures/diagrams/d06_navigation.png")
IMG_FSM = os.path.join(AUSS_ROOT, "Paper/AUSS_LaTeX_Source_Project/figures/diagrams/d09_fsm.png")
IMG_G01_HULL = os.path.join(AUSS_ROOT, "Paper/AUSS_LaTeX_Source_Project/figures/graphs/g01_hull.png")
IMG_G03_PWR = os.path.join(AUSS_ROOT, "Paper/AUSS_LaTeX_Source_Project/figures/graphs/g03_power_endurance.png")
IMG_G06_NAV = os.path.join(AUSS_ROOT, "Paper/AUSS_LaTeX_Source_Project/figures/graphs/g06_nav_sbd.png")

# Generated charts
CH_BUDGET_COMP = os.path.join(CHART_DIR, "chart_budget_comparison.png")
CH_BUDGET_DONUT = os.path.join(CHART_DIR, "chart_budget_donut.png")
CH_BRIDGE = os.path.join(CHART_DIR, "chart_bridge_230_to_300.png")
CH_GANTT = os.path.join(CHART_DIR, "chart_gantt_roadmap.png")
CH_PROGRESS = os.path.join(CHART_DIR, "chart_progress_matrix.png")
CH_ENDURANCE = os.path.join(CHART_DIR, "chart_endurance_scenarios.png")

# ---------------------------------------------------------------------------
# FONTS (Unicode DejaVuSans supports ₹ U+20B9, ≤, →, ×, Ø, °, ±)
# ---------------------------------------------------------------------------
_FONT_DIR = "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/matplotlib/mpl-data/fonts/ttf"
_FONTS_REGISTERED = False

def register_fonts():
    global _FONTS_REGISTERED
    if _FONTS_REGISTERED:
        return
    pdfmetrics.registerFont(TTFont("DV", os.path.join(_FONT_DIR, "DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("DVB", os.path.join(_FONT_DIR, "DejaVuSans-Bold.ttf")))
    pdfmetrics.registerFont(TTFont("DVI", os.path.join(_FONT_DIR, "DejaVuSans-Oblique.ttf")))
    pdfmetrics.registerFont(TTFont("DVBI", os.path.join(_FONT_DIR, "DejaVuSans-BoldOblique.ttf")))
    registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVBI")
    _FONTS_REGISTERED = True

# ---------------------------------------------------------------------------
# COLOUR PALETTE — DEEP OCEAN ENGINEERING IDENTITY
# ---------------------------------------------------------------------------
HEX_NAVY = "#0B1F3A"
HEX_OCEAN = "#123B66"
HEX_TEAL = "#0E7C86"
HEX_CYAN = "#29B6D1"
HEX_SKY = "#E6F4F8"
HEX_GOLD = "#D9822B"
HEX_AMBER = "#F5B041"
HEX_GOLD_BG = "#FEF5E7"

HEX_GREEN = "#1B7A43"
HEX_GREEN_BG = "#E6F4EC"
HEX_YELLOW = "#B7791F"
HEX_YELLOW_BG = "#FEF5E1"
HEX_RED = "#B83232"
HEX_RED_BG = "#FDEAEA"

HEX_TEXT = "#1E293B"
HEX_MUTED = "#5B6B7F"
HEX_BORDER = "#CBD5E1"
HEX_PANEL = "#F1F5F9"
HEX_WHITE = "#FFFFFF"

C_NAVY = colors.HexColor(HEX_NAVY)
C_OCEAN = colors.HexColor(HEX_OCEAN)
C_TEAL = colors.HexColor(HEX_TEAL)
C_CYAN = colors.HexColor(HEX_CYAN)
C_SKY = colors.HexColor(HEX_SKY)
C_GOLD = colors.HexColor(HEX_GOLD)
C_AMBER = colors.HexColor(HEX_AMBER)
C_GOLD_BG = colors.HexColor(HEX_GOLD_BG)
C_GREEN = colors.HexColor(HEX_GREEN)
C_GREEN_BG = colors.HexColor(HEX_GREEN_BG)
C_YELLOW = colors.HexColor(HEX_YELLOW)
C_YELLOW_BG = colors.HexColor(HEX_YELLOW_BG)
C_RED = colors.HexColor(HEX_RED)
C_RED_BG = colors.HexColor(HEX_RED_BG)
C_TEXT = colors.HexColor(HEX_TEXT)
C_MUTED = colors.HexColor(HEX_MUTED)
C_BORDER = colors.HexColor(HEX_BORDER)
C_PANEL = colors.HexColor(HEX_PANEL)
C_WHITE = colors.white

# ---------------------------------------------------------------------------
# AUTHORITATIVE PROJECT METADATA
# ---------------------------------------------------------------------------
PROJECT = {
    "short_name": "AUSS",
    "name": "AUSS — Autonomous Underwater Surveillance Submarine",
    "official_title": "AUSS: Development and Evaluation of an Autonomous Underwater Surveillance Submarine",
    "idea_title": "AUSS: Modular Autonomous Underwater Surveillance Submarine for Smart Inspection & Environmental Monitoring",
    "one_liner": "An indigenous, modular, 6-DOF underwater robotic platform engineered for affordable harbour inspection, underwater infrastructure assessment, environmental monitoring, and research.",
    "institution": "JIS College of Engineering, Kalyani (JIS Group)",
    "institution_detail": "Autonomous Institute · Affiliated to MAKAUT · West Bengal, India",
    "department": "Department of Electronics and Communication Engineering (ECE)",
    "programme": "B.Tech in ECE (Batch 2023–2027) · Academic Session 2026–2027",
    "platform": "Made in JIS Innovation & Funding Platform",
    "team_lead": "Saptarshi Majumder",
    "team_lead_roll": "123231202072",
    "supervisor": "Dr. Moumita Pal",
    "supervisor_title": "Associate Professor & Head of the Department, ECE",
    "team_size": 5,
    "date_prepared": "19 December 2026",
    "stage_notice": "Preliminary Design, Analytical Verification, R3.1 CAD, KiCad 7 PCB & PC-Software Stage — Zero Physical Hardware Procured or Wet-Tested (₹0 Spent to Date)",
    "funding_request": 300000.00,
    "funding_request_str": "₹3,00,000",
    "prev_budget_str": "₹2,30,000",
    "nominal_voltage": "14.4 V DC (4S Samsung INR18650-35E at 3.6 V/cell; full charge 16.8 V; operating band 11.2–16.8 V)",
    "voltage_note": "Some earlier handbook tables and PCB Rev A documents use the generic 4S notation of 14.8 V (3.7 V/cell nominal); both refer to the same 4S Li-ion battery bus.",
    "endurance_target": "5–8 hours (analytical hotel/electronics-only estimate on 4S10P 504 Wh pack; 1.36–5.07 h incl. propulsion; target pending tank validation)",
    "hull_spec": "6061-T6 Aluminium, Ø130 mm OD / Ø120 mm ID × 5 mm wall × 400 mm internal length (100 m conditional design / 150 m proof)",
    "fairing_spec": "Flooded segmented ASA fairing, 900 mm L × Ø160 mm OD (CAD Rev R3.1: 35 printable part families / 68 pcs, 84-part assembly)",
    "propulsion_spec": "6-DOF vectored propulsion (3 CW + 3 CCW, ArduSub SUB_FRAME_VECTORED)",
    "doc_code_prefix": "AUSS-MIJ-2026",
}

TEAM = [
    ("1", "Saptarshi Majumder", "123231202072", "Project Team Leader", "Systems Architecture, Mechanical CAD (R3.1), KiCad PCB, Technical Documentation; Student Ambassador, AICTE IDEA Lab JISCE"),
    ("2", "Sneha Kumari Shaw", "123231202080", "Team Member", "Embedded Systems, Autopilot Firmware (ArduSub) & Sensor Integration"),
    ("3", "Samridhya Das", "123231202069", "Team Member", "Mission Control Dashboard Software, MAVLink/ROS 2 & Navigation"),
    ("4", "Debanjan Biswas", "123231202019", "Team Member", "Power Electronics, Battery Safety, BOM Audit & Testing Protocol"),
    ("5", "Ayantika Biswas", "123241202204", "Team Member", "Communications Architecture, Acoustic/AI Survey & Documentation"),
]

# ---------------------------------------------------------------------------
# AUTHORITATIVE FINANCIAL RECONCILIATION (EXACT TO THE PAISA)
# Source: AUSS_Final_Verified_Procurement_BOM.xlsx (17 Dec 2026)
# ---------------------------------------------------------------------------
FINANCE = {
    # Historical / Comparison baselines
    "old_bom_rev_b_pre": 2008295.48,
    "old_bom_rev_b_total_15pct": 2309539.81,
    "old_cat_a_shorthand": 234860.22,
    "historical_approx": 230000.00,
    "borrowed_lab_value": 65900.00,
    "borrowed_lab_count": 17,
    "spent_to_date": 0.00,
    "sanctioned_to_date": 0.00,

    # Scenario A — Core B.Tech Functional Prototype
    "sca_hw_ex_imp": 185671.00,
    "sca_mfg": 16500.00,
    "sca_testing": 11500.00,
    "sca_import": 4268.52,
    "sca_pre_cont": 217939.52,
    "sca_cont_5pct": 10896.98,
    "sca_total": 228836.50,

    # Scenario B — Enhanced Research Prototype (Made in JIS ₹3,00,000 Basis)
    "scb_hw_ex_imp": 234736.00,        # ScA 185,671 + 49,065 upgrades
    "scb_mfg": 27500.00,               # ScA 16,500 + 11,000 (4L PCB Fab)
    "scb_testing": 11500.00,           # Hydrostatic & vacuum proof testing
    "scb_import": 11629.11,            # ScA 4,268.52 + 7,360.59 (D-01, WetLink, PJRC)
    "scb_pre_cont": 285365.11,
    "scb_cont_5pct": 14268.26,
    "scb_calculated_total": 299633.37,
    "scb_rounding_reserve": 366.63,    # Micro-iteration & rounding buffer to exact ₹3,00,000
    "mij_total_request": 300000.00,
    "mij_total_reserve": 14634.89,     # 14,268.26 + 366.63 (5.13% of pre-cont)

    # Deltas
    "delta_vs_230k": 70000.00,
    "delta_vs_sca": 71163.50,

    # Optional Stage-2 Upgrade (Proposed Rev C with Jetson Orin Nano 8GB + 4S10P)
    "revc_pre_cont": 356859.26,
    "revc_cont_5pct": 17842.96,
    "revc_total": 374702.22,
    "revc_gap_vs_mij": 74702.22,
}

# Exact breakdown of the ₹70,000 / ₹71,163.50 incremental investment (ScA → ScB / Made in JIS ₹3L)
UPGRADE_ITEMS = [
    ("Pixhawk 6C (FMUv6C) + PM02 V3", "Upgrade from Matek H743 / Pixhawk 4 to industrial ArduSub standard with redundant IMUs", 20674.00, 0.00, 20674.00),
    ("Blue Robotics Low-Light HD Camera (D-01)", "Subsea-grade USB camera replacing base IMX322 sensor credit; includes 44.08% import", 7213.00, 5021.81, 12234.81),
    ("Custom 4-Layer PCB Fabrication (Indian Fab)", "PCB-01 EPDB (95×110 mm, 2/1/1/2 oz) & PCB-02 CIB (95×110 mm, 1 oz) via domestic vendor", 11000.00, 0.00, 11000.00),
    ("PCB Components, Monitoring & Coating", "INA228/226 + shunt, TPS54560 buck, LM74700 ideal diode, TVS, isolators & MG 422B coat", 10680.00, 0.00, 10680.00),
    ("4× WetLink M10 Penetrators (B-11)", "Factory-engineered compression seals for critical main power & tether hull penetrations", 4936.00, 2175.69, 7111.69),
    ("4S6P Samsung INR18650-35E Upgrade", "+8 cells (24 active + 2 spare = 26 cells; 21 Ah / 302.4 Wh nom., 48 A cont. margin)", 5192.00, 0.00, 5192.00),
    ("Teensy 4.1 PJRC Ethernet Kit (A-05)", "Deterministic UDP micro-ROS link to onboard network & Mission Control telemetry", 370.00, 163.09, 533.09),
    ("Contingency & Iteration Reserve Delta", "5% contingency on upgrades (+₹3,371.28) + rounding/rework reserve (+₹366.63)", 0.00, 0.00, 3737.91),
]
# Note check: 20674+7213+11000+10680+4936+5192+370 = 60065 (= 49065 HW + 11000 PCB Fab)
# Import: 5021.81+2175.69+163.09 = 7360.59
# Pre-cont delta = 67425.59; + 3737.91 = 71163.50 => 228836.50 + 71163.50 = 300000.00 EXACT!

# Functional Expenditure Grouping for Charts & Summary Tables (sums EXACTLY to ₹3,00,000.00)
BUDGET_CATEGORIES_3L = [
    ("Computing, Autopilot & AI Control", 56221.00, "#0B1F3A"),
    ("Propulsion & Vectored ESCs (6-DOF)", 40120.00, "#0E7C86"),
    ("Battery Pack, BMS & Power Dist.", 41492.00, "#123B66"),
    ("Custom 4L PCBs & Electronic Comp.", 21680.00, "#1F6E8C"),
    ("Pressure Hull, CNC & Anodising", 25500.00, "#29B6D1"),
    ("Sensors, Camera & Lighting", 24237.00, "#2E8B57"),
    ("Sealing, Penetrators & Fasteners", 23286.00, "#4A6FA5"),
    ("3D Printing, Fairing & Frame", 12100.00, "#5F9EA0"),
    ("Tether, Network & Ground Control", 8770.00, "#708090"),
    ("Safety, Testing & Hydro Proof", 20330.00, "#D9822B"),
    ("Import Freight, Duties & IGST", 11629.11, "#8B5A2B"),
    ("Contingency & Iteration Reserve", 14634.89, "#B7791F"),
]

def fmt_inr(amount, decimals=0):
    """Indian numbering format: ₹3,00,000 or ₹2,85,365.11"""
    neg = amount < 0
    val = abs(amount)
    if decimals == 0:
        s = f"{round(val):.0f}"
        dec = ""
    else:
        s_full = f"{val:.{decimals}f}"
        s, dec = s_full.split(".")
        dec = "." + dec
    if len(s) > 3:
        last3 = s[-3:]
        rest = s[:-3]
        groups = []
        while len(rest) > 2:
            groups.insert(0, rest[-2:])
            rest = rest[:-2]
        if rest:
            groups.insert(0, rest)
        s = ",".join(groups) + "," + last3
    return ("-" if neg else "") + "₹" + s + dec

# ---------------------------------------------------------------------------
# REPORTLAB SHARED STYLES & COMPONENTS
# ---------------------------------------------------------------------------
def build_styles():
    register_fonts()
    S = {}
    S["body"] = ParagraphStyle("body", fontName="DV", fontSize=8.7, leading=13, textColor=C_TEXT, alignment=TA_LEFT, spaceAfter=4)
    S["body_j"] = ParagraphStyle("body_j", parent=S["body"], alignment=TA_JUSTIFY, spaceAfter=5)
    S["body_sm"] = ParagraphStyle("body_sm", fontName="DV", fontSize=7.6, leading=10.5, textColor=C_TEXT, alignment=TA_LEFT)
    S["bullet"] = ParagraphStyle("bullet", fontName="DV", fontSize=8.4, leading=12.2, textColor=C_TEXT, leftIndent=12, firstLineIndent=-8, spaceAfter=2.5)
    S["h1"] = ParagraphStyle("h1", fontName="DVB", fontSize=14, leading=18, textColor=C_NAVY, spaceBefore=10, spaceAfter=5, keepWithNext=True)
    S["h2"] = ParagraphStyle("h2", fontName="DVB", fontSize=10.5, leading=14, textColor=C_OCEAN, spaceBefore=8, spaceAfter=3.5, keepWithNext=True)
    S["h3"] = ParagraphStyle("h3", fontName="DVB", fontSize=9.0, leading=12, textColor=C_TEAL, spaceBefore=5, spaceAfter=2, keepWithNext=True)
    S["caption"] = ParagraphStyle("caption", fontName="DVI", fontSize=7.3, leading=9.8, textColor=C_MUTED, alignment=TA_CENTER, spaceBefore=2, spaceAfter=6)
    S["th"] = ParagraphStyle("th", fontName="DVB", fontSize=7.4, leading=9.5, textColor=C_WHITE, alignment=TA_LEFT)
    S["th_r"] = ParagraphStyle("th_r", parent=S["th"], alignment=TA_RIGHT)
    S["th_c"] = ParagraphStyle("th_c", parent=S["th"], alignment=TA_CENTER)
    S["td"] = ParagraphStyle("td", fontName="DV", fontSize=7.3, leading=9.6, textColor=C_TEXT, alignment=TA_LEFT)
    S["td_b"] = ParagraphStyle("td_b", fontName="DVB", fontSize=7.3, leading=9.6, textColor=C_NAVY, alignment=TA_LEFT)
    S["td_r"] = ParagraphStyle("td_r", parent=S["td"], alignment=TA_RIGHT)
    S["td_rb"] = ParagraphStyle("td_rb", parent=S["td_b"], alignment=TA_RIGHT)
    S["td_c"] = ParagraphStyle("td_c", parent=S["td"], alignment=TA_CENTER)
    S["callout"] = ParagraphStyle("callout", fontName="DV", fontSize=8.2, leading=11.8, textColor=C_NAVY)
    S["tag"] = ParagraphStyle("tag", fontName="DVB", fontSize=7.2, leading=9, textColor=C_TEAL, spaceAfter=2)
    return S

class SectionBar(Flowable):
    """Sleek navy/teal section header banner with number badge."""
    def __init__(self, num, title, width, accent=C_TEAL):
        super().__init__()
        self.num = str(num)
        self.title = title
        self.width = width
        self.height = 24
        self.accent = accent

    def draw(self):
        c = self.canv
        c.setFillColor(C_PANEL)
        c.roundRect(0, 0, self.width, self.height, 3, stroke=0, fill=1)
        c.setFillColor(self.accent)
        c.roundRect(0, 0, 26, self.height, 3, stroke=0, fill=1)
        c.rect(20, 0, 6, self.height, stroke=0, fill=1)
        c.setFillColor(C_WHITE)
        c.setFont("DVB", 10)
        c.drawCentredString(13, 8, self.num)
        c.setFillColor(C_NAVY)
        c.setFont("DVB", 10.5)
        c.drawString(34, 8, self.title)
        c.setStrokeColor(self.accent)
        c.setLineWidth(1.2)
        c.line(0, 0, self.width, 0)

def callout_box(html_text, width, bg=C_SKY, border=C_TEAL, pad=8, style=None):
    if style is None:
        style = ParagraphStyle("cb", fontName="DV", fontSize=8.0, leading=11.5, textColor=C_TEXT)
    t = Table([[Paragraph(html_text, style)]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.2, border),
        ("BOX", (0, 0), (-1, -1), 0.4, C_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), pad + 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), pad - 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad - 1),
    ]))
    return t

def kpi_strip(items, width):
    """items: list of (value, label, sublabel, accent_color)"""
    col_w = width / len(items)
    cells = []
    for val, lbl, sub, col in items:
        html = (
            f'<font name="DVB" size="13" color="{col}">{val}</font><br/>'
            f'<font name="DVB" size="7.2" color="{HEX_NAVY}">{lbl}</font><br/>'
            f'<font name="DV" size="6.4" color="{HEX_MUTED}">{sub}</font>'
        )
        cells.append(Paragraph(html, ParagraphStyle("kpi", alignment=TA_CENTER, leading=11.5)))
    t = Table([cells], colWidths=[col_w] * len(items))
    ts = [
        ("BACKGROUND", (0, 0), (-1, -1), C_PANEL),
        ("BOX", (0, 0), (-1, -1), 0.6, C_BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.6, C_WHITE),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]
    for i, (_, _, _, col) in enumerate(items):
        ts.append(("LINEABOVE", (i, 0), (i, 0), 2.5, colors.HexColor(col)))
    t.setStyle(TableStyle(ts))
    return t

def styled_table(data, col_widths, header_bg=C_NAVY, stripe=C_PANEL, font_size=7.3,
                 pad_v=4, pad_h=5, extra_styles=None):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    ts = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), C_WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "DVB"),
        ("FONTSIZE", (0, 0), (-1, 0), font_size),
        ("FONTNAME", (0, 1), (-1, -1), "DV"),
        ("FONTSIZE", (0, 1), (-1, -1), font_size),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), pad_v),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad_v),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_h),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_h),
        ("LINEBELOW", (0, 0), (-1, 0), 1.2, C_TEAL),
        ("GRID", (0, 0), (-1, -1), 0.35, C_BORDER),
    ]
    for r in range(1, len(data)):
        if r % 2 == 0:
            ts.append(("BACKGROUND", (0, r), (-1, r), stripe))
    if extra_styles:
        ts.extend(extra_styles)
    t.setStyle(TableStyle(ts))
    return t

def make_header_footer(doc_title, doc_code, skip_first=True):
    """Returns onPage callback for A4 documents."""
    def draw_hf(canvas, doc):
        canvas.saveState()
        w, h = doc.pagesize
        if doc.page == 1 and skip_first:
            canvas.restoreState()
            return
        # Top rule
        canvas.setFillColor(C_NAVY)
        canvas.rect(0, h - 24, w, 24, stroke=0, fill=1)
        canvas.setFillColor(C_CYAN)
        canvas.rect(0, h - 25.5, w, 1.5, stroke=0, fill=1)
        canvas.setFillColor(C_WHITE)
        canvas.setFont("DVB", 7.3)
        canvas.drawString(doc.leftMargin, h - 15.5, f"AUSS — {doc_title}")
        canvas.setFont("DV", 6.9)
        canvas.drawRightString(w - doc.rightMargin, h - 15.5, f"Made in JIS Funding Application  |  {doc_code}")
        # Bottom footer
        canvas.setStrokeColor(C_BORDER)
        canvas.setLineWidth(0.5)
        canvas.line(doc.leftMargin, 28, w - doc.rightMargin, 28)
        canvas.setFillColor(C_MUTED)
        canvas.setFont("DV", 6.6)
        canvas.drawString(doc.leftMargin, 17, "JIS College of Engineering, Kalyani (JIS Group) · Dept. of ECE · Lead: Saptarshi Majumder · Guide: Dr. Moumita Pal")
        canvas.setFont("DVB", 6.9)
        canvas.setFillColor(C_NAVY)
        canvas.drawRightString(w - doc.rightMargin, 17, f"Page {doc.page}")
        canvas.restoreState()
    return draw_hf

def image_fit(path, max_w, max_h):
    """Return ReportLab Image preserving exact aspect ratio."""
    from PIL import Image as PILImage
    from reportlab.platypus import Image as RLImage
    with PILImage.open(path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    return RLImage(path, width=iw * ratio, height=ih * ratio)
