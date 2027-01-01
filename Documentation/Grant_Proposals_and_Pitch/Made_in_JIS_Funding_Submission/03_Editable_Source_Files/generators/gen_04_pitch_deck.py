# -*- coding: utf-8 -*-
"""
Deliverable 04: 12-Slide Widescreen (16:9) Funding Pitch Deck.
Produces BOTH:
  - 04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pptx (editable native PowerPoint)
  - 04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pdf  (pixel-aligned 16:9 ReportLab PDF)
"""
import os, sys, shutil
from PIL import Image as PILImage

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib import colors as rl_colors

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    DIR_UPLOAD, DIR_EDITABLE, PROJECT, TEAM, FINANCE, UPGRADE_ITEMS,
    BUDGET_CATEGORIES_3L,
    IMG_CAD_COMPLETE, IMG_CAD_EXPLODED, IMG_CAD_PACKAGING,
    IMG_WIRING, IMG_ARCH, IMG_MECH, IMG_G01_HULL,
    CH_BUDGET_DONUT, CH_BRIDGE, CH_GANTT, CH_PROGRESS, CH_ENDURANCE,
    fmt_inr, register_fonts,
    HEX_NAVY, HEX_OCEAN, HEX_TEAL, HEX_CYAN, HEX_GOLD, HEX_AMBER,
    HEX_GREEN, HEX_YELLOW, HEX_RED, HEX_TEXT, HEX_MUTED, HEX_BORDER, HEX_PANEL
)

def rgb(hx):
    h = hx.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

def rlc(hx):
    return rl_colors.HexColor(hx)

def fit_box(img_path, x, y, max_w, max_h):
    with PILImage.open(img_path) as im:
        iw, ih = im.size
    r = min(max_w / iw, max_h / ih)
    nw, nh = iw * r, ih * r
    return x + (max_w - nw) / 2, y + (max_h - nh) / 2, nw, nh

# Slide canvas dimensions in inches (16:9 widescreen: 13.333 × 7.5 in)
SW, SH = 13.333, 7.5
PT_PER_IN = 72.0

class DualDeck:
    """Simultaneously draws identical layout to python-pptx AND ReportLab 16:9 PDF."""
    def __init__(self, out_pptx, out_pdf):
        register_fonts()
        self.out_pptx = out_pptx
        self.out_pdf = out_pdf
        self.prs = Presentation()
        self.prs.slide_width = Inches(SW)
        self.prs.slide_height = Inches(SH)
        self.blank = self.prs.slide_layouts[6]
        self.pdf = rl_canvas.Canvas(out_pdf, pagesize=(SW * PT_PER_IN, SH * PT_PER_IN))
        self.pdf.setTitle("AUSS — Made in JIS Funding Pitch Deck")
        self.pdf.setAuthor("Saptarshi Majumder | JIS College of Engineering")
        self.slide = None
        self.snum = 0

    def new_slide(self, bg_hex="#FFFFFF"):
        if self.snum > 0:
            self.pdf.showPage()
        self.snum += 1
        self.slide = self.prs.slides.add_slide(self.blank)
        fill = self.slide.background.fill
        fill.solid()
        fill.fore_color.rgb = rgb(bg_hex)
        # PDF bg
        self.pdf.setFillColor(rlc(bg_hex))
        self.pdf.rect(0, 0, SW * PT_PER_IN, SH * PT_PER_IN, stroke=0, fill=1)

    def _ry(self, y_in, h_in):
        return (SH - y_in - h_in) * PT_PER_IN

    def rect(self, x, y, w, h, fill_hex, line_hex=None, line_pt=0.75, radius=0.0):
        shp_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius > 0 else MSO_SHAPE.RECTANGLE
        sh = self.slide.shapes.add_shape(shp_type, Inches(x), Inches(y), Inches(w), Inches(h))
        if radius > 0:
            sh.adjustments[0] = min(0.25, radius)
        if fill_hex:
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill_hex)
        else:
            sh.fill.background()
        if line_hex:
            sh.line.color.rgb = rgb(line_hex); sh.line.width = Pt(line_pt)
        else:
            sh.line.fill.background()
        # PDF
        self.pdf.setFillColor(rlc(fill_hex)) if fill_hex else None
        self.pdf.setStrokeColor(rlc(line_hex)) if line_hex else None
        self.pdf.setLineWidth(line_pt)
        rx, ry, rw, rh = x*PT_PER_IN, self._ry(y, h), w*PT_PER_IN, h*PT_PER_IN
        if radius > 0:
            rad = min(rw, rh) * min(0.22, radius)
            self.pdf.roundRect(rx, ry, rw, rh, rad, stroke=1 if line_hex else 0, fill=1 if fill_hex else 0)
        else:
            self.pdf.rect(rx, ry, rw, rh, stroke=1 if line_hex else 0, fill=1 if fill_hex else 0)

    def text(self, x, y, w, h, txt, size=11, color_hex=HEX_TEXT, bold=False, italic=False,
             align="left", valign="top", line_spacing=1.22):
        tb = self.slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.02)
        tf.margin_top = tf.margin_bottom = Inches(0.01)
        tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}[valign]
        lines = txt.split("\n")
        for i, ln in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}[align]
            r = p.add_run(); r.text = ln
            r.font.name = "DejaVu Sans"; r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
            r.font.color.rgb = rgb(color_hex)
            p.line_spacing = line_spacing

        # PDF wrapped rendering
        fn = "DVBI" if (bold and italic) else ("DVB" if bold else ("DVI" if italic else "DV"))
        self.pdf.setFont(fn, size)
        self.pdf.setFillColor(rlc(color_hex))
        max_px = (w - 0.04) * PT_PER_IN
        wrapped = []
        for raw_ln in lines:
            if not raw_ln.strip():
                wrapped.append("")
                continue
            words = raw_ln.split(" ")
            cur = ""
            for wd in words:
                cand = (cur + " " + wd).strip()
                if self.pdf.stringWidth(cand, fn, size) <= max_px:
                    cur = cand
                else:
                    if cur: wrapped.append(cur)
                    cur = wd
            if cur: wrapped.append(cur)

        lh = size * line_spacing
        total_h = len(wrapped) * lh
        box_h = h * PT_PER_IN
        if valign == "middle":
            start_y = self._ry(y, h) + (box_h + total_h) / 2 - size * 0.85
        elif valign == "bottom":
            start_y = self._ry(y, h) + total_h - size * 0.85
        else:
            start_y = self._ry(y, h) + box_h - size * 0.95

        for i, wl in enumerate(wrapped):
            py = start_y - i * lh
            if align == "center":
                self.pdf.drawCentredString((x + w/2) * PT_PER_IN, py, wl)
            elif align == "right":
                self.pdf.drawRightString((x + w - 0.02) * PT_PER_IN, py, wl)
            else:
                self.pdf.drawString((x + 0.02) * PT_PER_IN, py, wl)

    def image(self, path, x, y, max_w, max_h, border_hex=None):
        fx, fy, fw, fh = fit_box(path, x, y, max_w, max_h)
        if border_hex:
            self.rect(fx - 0.03, fy - 0.03, fw + 0.06, fh + 0.06, "#FFFFFF", border_hex, 0.9)
        self.slide.shapes.add_picture(path, Inches(fx), Inches(fy), width=Inches(fw), height=Inches(fh))
        self.pdf.drawImage(ImageReader(path), fx*PT_PER_IN, self._ry(fy, fh), fw*PT_PER_IN, fh*PT_PER_IN, mask="auto")

    def chrome(self, num, kicker, title):
        """Consistent top header & bottom footer on slides 2–11."""
        self.rect(0, 0, SW, 0.92, HEX_NAVY)
        self.rect(0, 0.92, SW, 0.045, HEX_TEAL)
        self.rect(0, 0, 0.12, 0.92, HEX_GOLD)
        self.text(0.45, 0.14, 9.0, 0.24, kicker.upper(), size=8.5, color_hex=HEX_CYAN, bold=True)
        self.text(0.45, 0.36, 11.2, 0.45, title, size=20.5, color_hex="#FFFFFF", bold=True)
        self.text(11.9, 0.28, 1.0, 0.4, f"{num:02d} / 12", size=12, color_hex=HEX_AMBER, bold=True, align="right")
        # Footer
        self.rect(0, SH - 0.34, SW, 0.34, HEX_PANEL)
        self.rect(0, SH - 0.345, SW, 0.015, HEX_BORDER)
        self.text(0.45, SH - 0.26, 9.5, 0.2,
                  "AUSS — Autonomous Underwater Surveillance Submarine  |  JIS College of Engineering, Kalyani (Dept. of ECE)  |  Made in JIS Funding Pitch",
                  size=7.4, color_hex=HEX_MUTED)
        self.text(10.5, SH - 0.26, 2.4, 0.2, "Request: ₹3,00,000  |  19 Dec 2026",
                  size=7.4, color_hex=HEX_NAVY, bold=True, align="right")

    def save(self):
        self.prs.save(self.out_pptx)
        shutil.copy2(self.out_pptx, os.path.join(DIR_EDITABLE, os.path.basename(self.out_pptx)))
        self.pdf.save()


def build_deck():
    d = DualDeck(
        os.path.join(DIR_UPLOAD, "04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pptx"),
        os.path.join(DIR_UPLOAD, "04_AUSS_Made_in_JIS_Funding_Pitch_Deck.pdf"),
    )

    # ---- SLIDE 1: TITLE / INTRODUCTION ----
    d.new_slide(HEX_NAVY)
    d.rect(0, 0, 0.18, SH, HEX_GOLD)
    d.rect(0, SH - 0.92, SW, 0.92, "#08172B")
    d.rect(0.65, SH - 0.935, SW - 1.3, 0.025, HEX_CYAN)
    d.text(0.68, 0.65, 7.2, 0.3, "MADE IN JIS INNOVATION & FUNDING PLATFORM", size=10.5, color_hex=HEX_CYAN, bold=True)
    d.text(0.68, 1.15, 6.8, 0.95, "AUSS", size=54, color_hex="#FFFFFF", bold=True)
    d.text(0.68, 2.15, 6.6, 1.05, "Autonomous Underwater\nSurveillance Submarine", size=27, color_hex="#E6F4F8", bold=True, line_spacing=1.12)
    d.text(0.68, 3.35, 6.4, 0.95,
           "An indigenous, modular, 6-DOF underwater robotic platform engineered for affordable harbour inspection, civil infrastructure assessment, environmental monitoring & research.",
           size=12.5, color_hex="#CBD5E1", line_spacing=1.35)
    # Ask pill
    d.rect(0.68, 4.65, 4.9, 1.05, "#123B66", HEX_GOLD, 1.6, radius=0.08)
    d.text(0.92, 4.78, 4.5, 0.25, "PROTOTYPE FUNDING REQUEST", size=9, color_hex=HEX_AMBER, bold=True)
    d.text(0.92, 5.02, 4.5, 0.52, "₹3,00,000  (Three Lakh Rupees)", size=18.5, color_hex="#FFFFFF", bold=True)
    # CAD visual card right
    d.rect(7.35, 0.95, 5.45, 4.75, "#FFFFFF", HEX_CYAN, 1.8, radius=0.04)
    d.image(IMG_CAD_COMPLETE, 7.50, 1.10, 5.15, 4.10)
    d.text(7.50, 5.26, 5.15, 0.35, "Authentic CAD Rev R3.1 (84 parts, 0 clashes) — Pre-Fabrication Digital Design", size=7.8, color_hex=HEX_MUTED, italic=True, align="center")
    # Footer meta
    d.text(0.68, SH - 0.72, 8.5, 0.55,
           f"{PROJECT['institution']}  ·  {PROJECT['department']}\nLead: {PROJECT['team_lead']} (123231202072)  |  Supervisor: {PROJECT['supervisor']} (HOD, ECE)",
           size=10.2, color_hex="#E6F4F8", line_spacing=1.35)
    d.text(9.5, SH - 0.65, 3.2, 0.4, "Team Size: 5  |  19 Dec 2026", size=10.2, color_hex=HEX_AMBER, bold=True, align="right")

    # ---- SLIDE 2: THE REAL-WORLD PROBLEM ----
    d.new_slide("#FFFFFF")
    d.chrome(2, "01 · Real-World Context", "Why Affordable Indigenous Underwater Robotics Matters")
    cards = [
        ("535–864 dB/m", "RF Opacity in Seawater", "No GPS or Wi-Fi underwater (100 dB skin depth ≈ 14.2 cm). Navigation & video demand engineered links.", HEX_NAVY),
        ("₹20–50 Lakh+", "Imported ROV / AUV Cost", "Commercial research platforms + ~44% import duties remain unaffordable for Indian colleges & SMEs.", HEX_RED),
        ("100.4 mbar/m", "Hydrostatic Pressure Rise", "1.01 MPa @ 100 m. Unengineered 0.65 mm shells buckle at just 2–12 m depth.", HEX_GOLD),
        ("High Diver Risk", "Manual Inspection Hazards", "Harbour walls, dam intakes & turbid canals expose human divers to severe safety risk.", HEX_OCEAN),
    ]
    for i, (big, sub, body, col) in enumerate(cards):
        cx = 0.5 + (i % 2) * 3.18
        cy = 1.32 + (i // 2) * 2.55
        d.rect(cx, cy, 2.98, 2.28, HEX_PANEL, HEX_BORDER, 0.7, radius=0.05)
        d.rect(cx, cy, 2.98, 0.10, col)
        d.text(cx + 0.18, cy + 0.25, 2.65, 0.55, big, size=20, color_hex=col, bold=True)
        d.text(cx + 0.18, cy + 0.85, 2.65, 0.35, sub, size=11, color_hex=HEX_NAVY, bold=True)
        d.text(cx + 0.18, cy + 1.24, 2.65, 0.90, body, size=9.2, color_hex=HEX_TEXT, line_spacing=1.28)
    d.rect(6.95, 1.32, 5.9, 4.83, "#FFFFFF", HEX_BORDER, 0.8, radius=0.04)
    d.image(IMG_G01_HULL, 7.1, 1.65, 5.6, 3.85)
    d.text(7.1, 5.55, 5.6, 0.5, "Analytical Collapse Physics: 5 mm 6061-T6 pressure hull achieves SF 17.56 buckling margin at 100 m — vs. catastrophic failure of thin hobby shells.", size=8.5, color_hex=HEX_MUTED, italic=True, align="center")
    d.rect(0.5, 6.40, 12.35, 0.52, "#FEF5E7", HEX_GOLD, 0.8, radius=0.04)
    d.text(0.7, 6.53, 11.9, 0.3, "THE GAP:  India needs a safe, proof-testable, modular, fault-isolated underwater platform at ~10–15% of imported research ROV cost.", size=10.5, color_hex=HEX_NAVY, bold=True, align="center")

    # ---- SLIDE 3: PROPOSED SOLUTION ----
    d.new_slide("#FFFFFF")
    d.chrome(3, "02 · Proposed Solution", "AUSS — Modular 6-DOF Underwater Surveillance Platform")
    d.image(IMG_CAD_EXPLODED, 0.5, 1.28, 6.55, 5.05, HEX_BORDER)
    d.text(0.5, 6.42, 6.55, 0.35, "AUSS Rev R3.1 Exploded CAD Assembly — 84 parts, 35 printable part families, CNC 6061-T6 pressure core", size=8.2, color_hex=HEX_MUTED, italic=True, align="center")
    specs = [
        ("Inner Pressure Hull", "CNC 6061-T6 Al · Ø130/Ø120 × 5 mm × 400 mm L\n100 m design target / 150 m proof test"),
        ("Flooded Outer Fairing", "900 mm × Ø160 mm modular ASA + PETG-CF\nRapidly printable at AICTE IDEA Lab JISCE"),
        ("6-DOF Vectored Drive", "6× IP68 BLDC thrusters (3 CW + 3 CCW)\n6× 40A bidir. ESCs · ArduSub mixer"),
        ("Avionics & Optics", "Pixhawk 6C · RPi 4 (BlueOS) · Teensy 4.1\nBar30 · BNO085 · BR D-01 HD Camera"),
        ("Power & Tether", "14.4 V DC nom.* 4S6P Samsung 35E (21 Ah)\n30 m Cat6 STP tether · Topside YOLOv8"),
        ("Custom 4-Layer PCBs", "PCB-01 EPDB + PCB-02 CIB (Indian fab)\nStar ground, ideal diode, eFuse & INA228"),
    ]
    for i, (t, b) in enumerate(specs):
        sy = 1.28 + i * 0.86
        d.rect(7.35, sy, 5.48, 0.76, HEX_PANEL, HEX_BORDER, 0.6, radius=0.04)
        d.rect(7.35, sy, 0.11, 0.76, HEX_TEAL if i % 2 == 0 else HEX_OCEAN)
        d.text(7.60, sy + 0.08, 5.1, 0.24, t, size=10.5, color_hex=HEX_NAVY, bold=True)
        d.text(7.60, sy + 0.32, 5.1, 0.42, b, size=8.4, color_hex=HEX_TEXT, line_spacing=1.18)
    d.text(7.35, 6.46, 5.48, 0.35, "*14.4 V = 4×3.6 V (INR18650-35E); older tables use generic 14.8 V label.", size=7.4, color_hex=HEX_MUTED, italic=True)

    # ---- SLIDE 4: INNOVATION & UNIQUE VALUE PROPOSITION ----
    d.new_slide("#FFFFFF")
    d.chrome(4, "03 · Innovation & UVP", "Four Pillars Differentiating AUSS from Hobby & Imported Builds")
    pillars = [
        ("01", "Fault-Domain\nSeparation", "Pixhawk 6C (control), RPi 4 (tether) & isolated Teensy 4.1 (safety FSM) prevent companion-PC freezes from defeating failsafe monitoring.", "Architectural Innovation", HEX_NAVY),
        ("02", "56-Equation\nDesign-Closure Gate", "Every critical failure mode — buckling (SF 17.56), current surge, thermal, drift & endurance — quantified before spending ₹1.", "Methodological Innovation", HEX_TEAL),
        ("03", "Hybrid R3.1\nCNC + 3DP Architecture", "Single proof-testable 6061-T6 pressure vessel paired with 35 modular ASA/PETG-CF part families (68 pcs) for rapid, low-cost repair.", "Mechanical Design", HEX_OCEAN),
        ("04", "Custom 4L PCBs &\nFreshness-Aware C2", "KiCad 7 EPDB + CIB boards (0 ERC/DRC errors) + 36-module React/FastAPI dashboard with explicit LIVE/STALE/SIMULATED tags.", "Electronics & Software", HEX_GOLD),
    ]
    for i, (num, title, desc, tag, col) in enumerate(pillars):
        px = 0.5 + i * 3.12
        d.rect(px, 1.45, 2.92, 4.35, HEX_PANEL, HEX_BORDER, 0.7, radius=0.05)
        d.rect(px, 1.45, 2.92, 0.85, col)
        d.text(px + 0.18, 1.56, 0.75, 0.55, num, size=24, color_hex="#FFFFFF", bold=True)
        d.text(px + 0.90, 1.58, 1.9, 0.62, title, size=12, color_hex="#FFFFFF", bold=True, line_spacing=1.12)
        d.text(px + 0.20, 2.52, 2.52, 2.5, desc, size=9.6, color_hex=HEX_TEXT, line_spacing=1.35)
        d.rect(px + 0.20, 5.18, 2.52, 0.38, "#FFFFFF", col, 0.9, radius=0.1)
        d.text(px + 0.22, 5.25, 2.48, 0.25, tag, size=8.2, color_hex=col, bold=True, align="center")
    # Bottom UVP bar
    d.rect(0.5, 6.08, 12.33, 0.82, "#E6F4F8", HEX_TEAL, 1.0, radius=0.04)
    d.text(0.75, 6.20, 11.8, 0.56,
           "HONEST POSITIONING: No unsupported 'world-first' claims. AUSS integrates proven open ecosystems (ArduSub, ROS 2, KiCad 7, React) with disciplined marine-robotics engineering into a ₹3.00L domestic prototype — scalable later to Jetson Orin Nano 8 GB, sonar & recovery.",
           size=9.5, color_hex=HEX_NAVY, bold=True, align="center", line_spacing=1.28)

    # ---- SLIDE 5: SYSTEM ARCHITECTURE ----
    d.new_slide("#FFFFFF")
    d.chrome(5, "04 · System Architecture", "Role-Separated Multi-Processor & Independently Audited Wiring")
    d.image(IMG_ARCH, 0.45, 1.20, 6.1, 3.05, HEX_BORDER)
    d.text(0.45, 4.30, 6.1, 0.25, "Rev 8.0 Functional Architecture (Dashed = Future Stage-2 Paths)", size=7.8, color_hex=HEX_MUTED, italic=True, align="center")
    d.image(IMG_WIRING, 6.72, 1.20, 6.15, 4.25, HEX_BORDER)
    d.text(6.72, 5.50, 6.15, 0.25, "Audited Master Electrical Wiring Diagram (17 Dec 2026)", size=7.8, color_hex=HEX_MUTED, italic=True, align="center")
    d.rect(0.45, 4.72, 6.1, 2.08, HEX_PANEL, HEX_OCEAN, 0.8, radius=0.04)
    d.text(0.65, 4.86, 5.7, 0.26, "THREE ISOLATED FAILURE DOMAINS", size=9.5, color_hex=HEX_NAVY, bold=True)
    d.text(0.65, 5.16, 5.7, 1.5,
           "• Domain 1 — Pixhawk 6C: EKF3, depth-hold PID, 6-DOF mixer & Bar30 (I²C2)\n"
           "• Domain 2 — RPi 4 / BlueOS: MAVLink & HD video over 30 m Cat6 tether\n"
           "• Domain 3 — Teensy 4.1 (CIB): 3.3 V isolated safety FSM, INA228, BME280, leak\n"
           "• Key Audit Fixes: Star ground · No dup. sensors · 3 CW + 3 CCW · No ESC +5V BEC",
           size=8.6, color_hex=HEX_TEXT, line_spacing=1.35)
    d.rect(6.72, 5.88, 6.15, 0.92, "#FEF5E7", HEX_GOLD, 0.8, radius=0.04)
    d.text(6.90, 6.02, 5.8, 0.65,
           "SCENARIO B SCOPE NOTE: Diagram shows Stage-2 Jetson Orin Nano 8 GB & 4S10P path alongside Scenario B (4S6P 21 Ah, topside YOLOv8). All critical safety protection is preserved in ₹3.00L build.",
           size=8.0, color_hex=HEX_NAVY, line_spacing=1.28)

    # ---- SLIDE 6: MECHANICAL CONCEPT & 3D DESIGN ----
    d.new_slide("#FFFFFF")
    d.chrome(6, "05 · Mechanical & 3D CAD", "CAD Revision R3.1 — Verified Digital Assembly & Hull Packaging")
    d.image(IMG_CAD_PACKAGING, 0.48, 1.22, 6.3, 3.35, HEX_BORDER)
    d.text(0.48, 4.62, 6.3, 0.28, "Internal Ø120 × 400 mm Bore Packaging (Zero Clash; Corners ≤ R58.5 mm)", size=7.8, color_hex=HEX_MUTED, italic=True, align="center")
    d.image(IMG_MECH, 6.95, 1.22, 5.9, 3.35, HEX_BORDER)
    d.text(6.95, 4.62, 5.9, 0.28, "Conceptual Hull Section & AS568-246 Radial O-Ring Gland Spec", size=7.8, color_hex=HEX_MUTED, italic=True, align="center")
    mcards = [
        ("35 Families / 68 pcs", "Clean STL + STEP + 3MF\nASA, PETG & PETG-CF", HEX_TEAL),
        ("ISS-PRE-01..10 Fixed", "Tie-rod PCD 131→140 mm\nFlange Ø136→Ø150 mm", HEX_OCEAN),
        ("Thruster Clearance", "H-pylons R=172 mm (45°)\nV-pylons R=145 mm", HEX_NAVY),
        ("CNC Pressure Core", "6061-T6 Type III Anod.\n150 m Proof Gate (M4)", HEX_GOLD),
    ]
    for i, (h, b, col) in enumerate(mcards):
        mx = 0.48 + i * 3.12
        d.rect(mx, 5.12, 2.95, 1.55, HEX_PANEL, HEX_BORDER, 0.6, radius=0.05)
        d.rect(mx, 5.12, 2.95, 0.09, col)
        d.text(mx + 0.16, 5.34, 2.65, 0.36, h, size=11.5, color_hex=col, bold=True)
        d.text(mx + 0.16, 5.75, 2.65, 0.72, b, size=9.0, color_hex=HEX_TEXT, line_spacing=1.35)

    # ---- SLIDE 7: APPLICATIONS & BENEFICIARIES ----
    d.new_slide("#FFFFFF")
    d.chrome(7, "06 · Applications & Beneficiaries", "Dual-Impact Utility Across Infrastructure, Environment & Education")
    apps = [
        ("Port & Harbour Inspection", "Quay walls, jetty piles, ship hulls & fenders without diver exposure in shipping lanes.", "Port trusts · Marine contractors", HEX_NAVY),
        ("Dams, Bridges & Pipelines", "Bridge-pier scour, dam trash-racks & submerged municipal water-intake assessments.", "PWD · Irrigation · Utilities", HEX_OCEAN),
        ("Environmental Monitoring", "River, lake & reservoir benthic video, siltation checks & modular sensor payload bay.", "Pollution boards · Ecologists", HEX_TEAL),
        ("Aquaculture & Fisheries", "Cage-net tear detection & mooring checks for coastal and inland fish farms.", "Aquaculture SMEs · Institutes", "#1F6E8C"),
        ("Search & Recovery Support", "Preliminary visual sweeps in turbid canals & flooded structures prior to diver entry.", "SDRF · Local rescue units", HEX_GOLD),
        ("STEM & Applied R&D", "Hands-on testbed for PID/EKF control, ROS 2, embedded PCB safety & underwater AI.", "JISCE · JIS Group · Colleges", HEX_GREEN),
    ]
    for i, (t, desc, ben, col) in enumerate(apps):
        ax = 0.5 + (i % 3) * 4.18
        ay = 1.38 + (i // 3) * 2.68
        d.rect(ax, ay, 3.92, 2.38, HEX_PANEL, HEX_BORDER, 0.7, radius=0.05)
        d.rect(ax, ay, 0.12, 2.38, col)
        d.text(ax + 0.28, ay + 0.22, 3.45, 0.38, t, size=12.5, color_hex=HEX_NAVY, bold=True)
        d.text(ax + 0.28, ay + 0.68, 3.45, 1.05, desc, size=9.6, color_hex=HEX_TEXT, line_spacing=1.32)
        d.rect(ax + 0.28, ay + 1.80, 3.36, 0.36, "#FFFFFF", col, 0.7, radius=0.08)
        d.text(ax + 0.30, ay + 1.87, 3.32, 0.24, f"Beneficiaries: {ben}", size=7.8, color_hex=col, bold=True, align="center")

    # ---- SLIDE 8: CURRENT PROGRESS & ACHIEVEMENTS ----
    d.new_slide("#FFFFFF")
    d.chrome(8, "07 · Progress & Integrity", "Completed Digital Engineering — Clearly Separated from Pending Build")
    d.image(CH_PROGRESS, 0.48, 1.25, 7.25, 3.95, HEX_BORDER)
    d.text(0.48, 5.26, 7.25, 0.25, "Verified Status Matrix as of 19 Dec 2026 (Zero Hardware Purchased or Wet-Tested)", size=7.8, color_hex=HEX_MUTED, italic=True, align="center")
    # Right side verified highlights
    d.rect(7.98, 1.25, 4.88, 2.55, "#E6F4EC", HEX_GREEN, 0.9, radius=0.05)
    d.text(8.18, 1.40, 4.5, 0.28, "✓  COMPLETED / DIGITAL PASS", size=10.5, color_hex=HEX_GREEN, bold=True)
    d.text(8.18, 1.74, 4.48, 1.9,
           "• MERH Rev 8.0 Handbook (225 pp.)\n"
           "• 56 Analytical Equations & 54 IEEE Refs\n"
           "• R3.1 CAD: 84 parts, 0 collisions\n"
           "• KiCad 7 PCBs: 0 ERC / 0 DRC errors\n"
           "• 100,000/100,000 Codec Tests Exact\n"
           "• 166-Line BOM & Wiring Audit (17 Dec)",
           size=9.2, color_hex=HEX_TEXT, line_spacing=1.38)
    d.rect(7.98, 4.00, 4.88, 1.50, "#FDEAEA", HEX_RED, 0.9, radius=0.05)
    d.text(8.18, 4.14, 4.5, 0.28, "⧗  PENDING FUNDING (₹0 SPENT)", size=10.2, color_hex=HEX_RED, bold=True)
    d.text(8.18, 4.48, 4.48, 0.95,
           "• Component procurement (Wave 1–2)\n"
           "• CNC 6061-T6 hull & 4L PCB fab\n"
           "• 150 m proof & controlled tank trials",
           size=9.2, color_hex=HEX_TEXT, line_spacing=1.35)
    # Integrity notice bottom
    d.rect(0.48, 5.75, 12.38, 1.02, "#FEF5E7", HEX_GOLD, 0.9, radius=0.04)
    d.text(0.70, 5.88, 11.95, 0.78,
           "STRICT ACADEMIC INTEGRITY NOTE:  20-p IEEEtran draft (target: IOP ERX, ₹0) & conference draft are PREPARED, NOT SUBMITTED. "
           "ICICET-2026 Best Student Project Award (Aug 2026) and Indian Patent App. 202631069434 A (published, not granted) belong to the predecessor AUSD concept (different co-authors) and are NOT claimed as AUSS experimental outcomes.",
           size=8.6, color_hex=HEX_NAVY, line_spacing=1.3)

    # ---- SLIDE 9: PROTOTYPE DEVELOPMENT ROADMAP ----
    d.new_slide("#FFFFFF")
    d.chrome(9, "08 · Implementation Roadmap", "24-Week Milestone-Gated Execution Plan (Conditional on W0)")
    d.image(CH_GANTT, 0.45, 1.22, 12.42, 4.42, HEX_BORDER)
    tranches = [
        ("TRANCHE 1 · 40% (₹1,20,000)", "Trigger: Grant Sanction (W0)", "Wave 1 bench, Pixhawk 6C, RPi 4, Teensy+PJRC, sensors, 1× M3 unit & 4L PCB fab.", HEX_OCEAN),
        ("TRANCHE 2 · 40% (₹1,20,000)", "Trigger: M3 Gate (≤55 A Pass)", "5× thrusters/ESCs, 4S6P pack + BMS, CNC 6061-T6 hull, WetLink seals & ASA 3DP.", HEX_GOLD),
        ("TRANCHE 3 · 20% (₹60,000)", "Trigger: M4 Proof (150 m Pass)", "D-01 optics/tether integration, tank trials, spares, thesis, IOP paper & GST closeout.", HEX_GREEN),
    ]
    for i, (h, tr, desc, col) in enumerate(tranches):
        tx = 0.45 + i * 4.21
        d.rect(tx, 5.82, 3.98, 1.15, HEX_PANEL, col, 1.1, radius=0.05)
        d.rect(tx, 5.82, 3.98, 0.30, col)
        d.text(tx + 0.14, 5.86, 3.7, 0.22, h, size=9.2, color_hex="#FFFFFF", bold=True)
        d.text(tx + 0.14, 6.18, 3.7, 0.24, tr, size=8.4, color_hex=col, bold=True)
        d.text(tx + 0.14, 6.42, 3.7, 0.48, desc, size=7.8, color_hex=HEX_TEXT, line_spacing=1.2)

    # ---- SLIDE 10: BUDGET & FUNDING UTILISATION ----
    d.new_slide("#FFFFFF")
    d.chrome(10, "09 · Budget & Fund Utilisation", "Transparent ₹3,00,000 Plan (+₹70k Upgrade Over ~₹2.30L Baseline)")
    d.image(CH_BUDGET_DONUT, 0.45, 1.25, 6.25, 3.35, HEX_BORDER)
    d.image(CH_BRIDGE, 6.85, 1.25, 6.02, 3.35, HEX_BORDER)
    # Summary KPI row
    bk = [
        ("₹2,28,837", "Scenario A Core\n(Prior ~₹2.30L Base)", HEX_OCEAN),
        ("+₹71,164", "Engineering Upgrades\n(Zero Price Inflation)", HEX_GOLD),
        ("₹3,00,000", "Made in JIS Request\n(Incl. 5.1% Reserve)", HEX_TEAL),
        ("₹65,900", "Borrowed Lab Assets\n(17 Tools @ ₹0 Cash)", HEX_GREEN),
    ]
    for i, (v, l, col) in enumerate(bk):
        bx = 0.45 + i * 3.16
        d.rect(bx, 4.82, 2.94, 1.12, HEX_PANEL, HEX_BORDER, 0.7, radius=0.05)
        d.rect(bx, 4.82, 2.94, 0.08, col)
        d.text(bx + 0.1, 4.98, 2.74, 0.40, v, size=17.5, color_hex=col, bold=True, align="center")
        d.text(bx + 0.1, 5.42, 2.74, 0.44, l, size=8.3, color_hex=HEX_NAVY, align="center", line_spacing=1.2)
    d.rect(0.45, 6.12, 12.42, 0.76, "#E6F4F8", HEX_OCEAN, 0.8, radius=0.04)
    d.text(0.68, 6.22, 11.98, 0.56,
           "EXCLUSIONS & TRANSPARENCY:  Superseded ₹20.08L defense-sonar BOM (₹23.10L w/ 15% cont.) and unrelated corporate DPRs are completely excluded. "
           "Optional Stage-2 upgrade (onboard Jetson Orin Nano 8 GB + 4S10P = ₹3,74,702) is deferred outside this ₹3,00,000 grant.",
           size=8.6, color_hex=HEX_NAVY, line_spacing=1.28, align="center")

    # ---- SLIDE 11: EXPECTED IMPACT & COMMERCIALISATION ----
    d.new_slide("#FFFFFF")
    d.chrome(11, "10 · Impact & Commercialisation", "Institutional Value to JIS Group & Post-Validation Pathways")
    d.rect(0.5, 1.35, 5.95, 4.65, HEX_PANEL, HEX_BORDER, 0.8, radius=0.05)
    d.rect(0.5, 1.35, 5.95, 0.50, HEX_NAVY)
    d.text(0.72, 1.46, 5.5, 0.3, "BENEFITS TO JISCE & JIS GROUP", size=11.5, color_hex="#FFFFFF", bold=True)
    d.text(0.75, 2.08, 5.45, 3.65,
           "•  Flagship Deep-Tech Showcase for NAAC/NBA, IDEA Lab & JIS Group innovation expos.\n\n"
           "•  Permanent Multi-Dept. Testbed: Hardware, R3.1 CAD, KiCad 7 PCBs & C2 dashboard stay at JISCE.\n\n"
           "•  External Grant Leverage: Proof-tested prototype strengthens future DST, iDEX & CSR proposals.\n\n"
           "•  Research & IP Pipeline: Supports IOP ERX journal paper (₹0) & future patent screening.\n\n"
           "•  Hands-On Multidisciplinary Talent: ECE + Mechanical + Embedded + AI + Systems Engineering.",
           size=9.8, color_hex=HEX_TEXT, line_spacing=1.32)

    d.rect(6.85, 1.35, 6.0, 2.95, HEX_PANEL, HEX_BORDER, 0.8, radius=0.05)
    d.rect(6.85, 1.35, 6.0, 0.50, HEX_TEAL)
    d.text(7.07, 1.46, 5.5, 0.3, "PROSPECTIVE COMMERCIALISATION (POST-TRIAL)", size=10.8, color_hex="#FFFFFF", bold=True)
    d.text(7.10, 2.04, 5.5, 2.1,
           "1.  Academic ROV/AUV Lab Kits — Modular ROS 2 / ArduSub teaching kits for Indian colleges.\n\n"
           "2.  Inspection-as-a-Service — Affordable visual sweeps for tanks, piers, dams & fish farms.\n\n"
           "3.  Stage-2 Joint R&D — Onboard Jetson 8 GB, acoustic altimetry & VBE/SATCOM modules.",
           size=9.6, color_hex=HEX_TEXT, line_spacing=1.28)

    d.image(CH_ENDURANCE, 6.85, 4.48, 6.0, 2.38, HEX_BORDER)
    d.rect(0.5, 6.18, 5.95, 0.68, "#FEF5E7", HEX_GOLD, 0.8, radius=0.04)
    d.text(0.7, 6.32, 5.55, 0.42, "No unverified market-size or revenue claims are made prior to physical prototype validation.", size=8.6, color_hex=HEX_NAVY, italic=True, align="center")

    # ---- SLIDE 12: TEAM & ₹3,00,000 FUNDING ASK ----
    d.new_slide(HEX_NAVY)
    d.rect(0, 0, 0.18, SH, HEX_GOLD)
    d.text(0.60, 0.42, 8.0, 0.28, "11 · PROJECT TEAM & FUNDING DECISION", size=10, color_hex=HEX_CYAN, bold=True)
    d.text(0.60, 0.72, 11.5, 0.55, "Ready to Build. Ready to Proof-Test. Ready for Made in JIS.", size=24, color_hex="#FFFFFF", bold=True)
    # Team card left
    d.rect(0.60, 1.55, 6.85, 4.35, "#112947", HEX_TEAL, 1.2, radius=0.04)
    d.text(0.86, 1.72, 6.3, 0.32, "VERIFIED STUDENT TEAM (SIZE: 5 · B.TECH ECE 2023–2027)", size=10, color_hex=HEX_CYAN, bold=True)
    for i, (sl, nm, roll, role, resp) in enumerate(TEAM):
        ty = 2.15 + i * 0.58
        d.text(0.86, ty, 3.0, 0.24, f"{sl}.  {nm}", size=11, color_hex="#FFFFFF", bold=True)
        d.text(3.95, ty, 3.2, 0.24, f"Roll: {roll}  ·  {role}", size=8.8, color_hex=HEX_AMBER, align="right")
        d.text(1.12, ty + 0.24, 6.0, 0.22, resp.split(";")[0], size=8.1, color_hex="#CBD5E1")
    d.rect(0.86, 5.04, 6.32, 0.70, "#193A63", HEX_CYAN, 0.7, radius=0.05)
    d.text(1.06, 5.14, 5.95, 0.50,
           f"PROJECT SUPERVISOR:  {PROJECT['supervisor']}\n{PROJECT['supervisor_title']}, JIS College of Engineering",
           size=8.9, color_hex="#FFFFFF", bold=True, valign="middle", line_spacing=1.25)
    # Big Ask card right
    d.rect(7.78, 1.55, 4.95, 4.35, "#FFFFFF", HEX_GOLD, 2.2, radius=0.05)
    d.rect(7.80, 1.57, 4.91, 0.56, HEX_GOLD, radius=0.04)
    d.text(7.98, 1.70, 4.55, 0.3, "FORMAL FUNDING REQUEST", size=11.5, color_hex="#FFFFFF", bold=True, align="center")
    d.text(7.98, 2.38, 4.55, 0.72, "₹3,00,000", size=34, color_hex=HEX_NAVY, bold=True, align="center")
    d.text(7.98, 3.12, 4.55, 0.30, "Three Lakh Rupees (INR)", size=11, color_hex=HEX_TEAL, bold=True, align="center")
    d.text(8.08, 3.60, 4.35, 1.70,
           "✓  100% BOM-audited (166 lines)\n"
           "✓  3 milestone-gated tranches (40/40/20)\n"
           "✓  2 hard safety gates (≤55 A & 150 m proof)\n"
           "✓  + ₹65,900 lab assets borrowed (@ ₹0)\n"
           "✓  Full GST ledger & handover at W24",
           size=9.6, color_hex=HEX_TEXT, line_spacing=1.42)
    d.text(7.98, 5.42, 4.55, 0.28, "Portal Entry:  300000", size=9.5, color_hex=HEX_GOLD, bold=True, align="center")
    # Bottom thank you
    d.rect(0, SH - 0.76, SW, 0.76, "#08172B")
    d.text(0.60, SH - 0.50, 8.5, 0.3, "THANK YOU  ·  QUESTIONS & TECHNICAL EVALUATION WELCOME", size=11.5, color_hex=HEX_CYAN, bold=True)
    d.text(8.8, SH - 0.50, 3.9, 0.3, "JIS College of Engineering, Kalyani (JIS Group)", size=9.5, color_hex="#CBD5E1", align="right")

    d.save()
    print("Wrote:", d.out_pptx)
    print("Wrote:", d.out_pdf)

if __name__ == "__main__":
    build_deck()
