# -*- coding: utf-8 -*-
"""Deliverable 08: A3 Single-Page Professional Project Concept Poster (.pdf + .png)."""
import os, sys
from PIL import Image as PILImage
import pymupdf
from reportlab.lib.pagesizes import A3
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib import colors

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_data import (
    DIR_UPLOAD, PROJECT, TEAM,
    IMG_CAD_COMPLETE, IMG_CAD_EXPLODED, IMG_CAD_PACKAGING, IMG_ARCH, CH_BUDGET_DONUT,
    register_fonts,
    HEX_NAVY, HEX_OCEAN, HEX_TEAL, HEX_CYAN, HEX_GOLD, HEX_AMBER,
    HEX_GREEN, HEX_RED, HEX_TEXT, HEX_MUTED, HEX_BORDER, HEX_PANEL
)

def c(hx): return colors.HexColor(hx)

def draw_wrapped(cv, text, x, y_top, max_w, font_name, font_size, line_h, color_hex):
    cv.setFont(font_name, font_size)
    cv.setFillColor(c(color_hex))
    y = y_top
    for raw in text.split("\n"):
        if not raw.strip():
            y -= line_h * 0.55
            continue
        words = raw.split(" ")
        cur = ""
        for wd in words:
            cand = (cur + " " + wd).strip()
            if cv.stringWidth(cand, font_name, font_size) <= max_w:
                cur = cand
            else:
                cv.drawString(x, y, cur)
                y -= line_h
                cur = wd
        if cur:
            cv.drawString(x, y, cur)
            y -= line_h
    return y

def draw_img(cv, path, x, y, max_w, max_h):
    with PILImage.open(path) as im:
        iw, ih = im.size
    r = min(max_w / iw, max_h / ih)
    nw, nh = iw * r, ih * r
    cv.drawImage(ImageReader(path), x + (max_w - nw)/2, y + (max_h - nh)/2, nw, nh, mask="auto")

def card(cv, x, y, w, h, title, accent_hex, num=None):
    cv.setFillColor(c("#FFFFFF"))
    cv.setStrokeColor(c(HEX_BORDER))
    cv.setLineWidth(1.0)
    cv.roundRect(x, y, w, h, 8, stroke=1, fill=1)
    # Header bar
    cv.setFillColor(c(accent_hex))
    cv.roundRect(x, y + h - 30, w, 30, 8, stroke=0, fill=1)
    cv.rect(x, y + h - 30, w, 12, stroke=0, fill=1)
    cv.setFillColor(c("#FFFFFF"))
    cv.setFont("DVB", 12.2)
    label = f"{num}  |  {title}" if num else title
    cv.drawString(x + 14, y + h - 20, label)

def build_poster():
    register_fonts()
    out_pdf = os.path.join(DIR_UPLOAD, "08_AUSS_Project_Concept_Poster.pdf")
    out_png = os.path.join(DIR_UPLOAD, "08_AUSS_Project_Concept_Poster.png")
    W, H = A3  # 841.89 × 1190.55 pt (297 × 420 mm)
    cv = canvas.Canvas(out_pdf, pagesize=A3)
    cv.setTitle("AUSS — A3 Project Concept Poster (Made in JIS)")
    cv.setAuthor("Saptarshi Majumder | JIS College of Engineering")

    # Background
    cv.setFillColor(c("#EEF3F7"))
    cv.rect(0, 0, W, H, stroke=0, fill=1)

    # Top Hero Banner
    bh = 162
    cv.setFillColor(c(HEX_NAVY))
    cv.rect(0, H - bh, W, bh, stroke=0, fill=1)
    cv.setFillColor(c(HEX_GOLD))
    cv.rect(0, H - bh, 14, bh, stroke=0, fill=1)
    cv.setFillColor(c(HEX_TEAL))
    cv.rect(0, H - bh - 6, W, 6, stroke=0, fill=1)
    # Subtle sonar rings
    cv.setStrokeColor(c("#1A3F68"))
    cv.setLineWidth(1.2)
    for r in (55, 95, 135, 175):
        cv.circle(W - 85, H - 70, r, stroke=1, fill=0)

    cv.setFillColor(c(HEX_CYAN))
    cv.setFont("DVB", 10.5)
    cv.drawString(36, H - 30, "MADE IN JIS INNOVATION & FUNDING PLATFORM  ·  FINAL-YEAR B.TECH PROJECT CONCEPT POSTER")

    cv.setFillColor(c("#FFFFFF"))
    cv.setFont("DVB", 48)
    cv.drawString(36, H - 84, "AUSS")
    cv.setFont("DVB", 20.5)
    cv.drawString(196, H - 64, "Autonomous Underwater")
    cv.drawString(196, H - 88, "Surveillance Submarine")

    cv.setFillColor(c("#CBD5E1"))
    cv.setFont("DV", 10.6)
    cv.drawString(36, H - 110, "Indigenous, Modular, 6-DOF Underwater Robotic Platform for")
    cv.drawString(36, H - 124, "Inspection, Environmental Monitoring & Applied Research")

    cv.setFillColor(c(HEX_AMBER))
    cv.setFont("DVB", 9.8)
    cv.drawString(36, H - 146, f"{PROJECT['institution']}   |   {PROJECT['department']}   |   Batch 2023–2027")

    # Hero Funding Pill (top right)
    px, py, pw, ph = W - 216, H - 132, 188, 92
    cv.setFillColor(c("#123B66"))
    cv.setStrokeColor(c(HEX_GOLD))
    cv.setLineWidth(2.2)
    cv.roundRect(px, py, pw, ph, 10, stroke=1, fill=1)
    cv.setFillColor(c(HEX_AMBER))
    cv.setFont("DVB", 9.0)
    cv.drawCentredString(px + pw/2, py + ph - 20, "PROTOTYPE FUNDING REQUEST")
    cv.setFillColor(c("#FFFFFF"))
    cv.setFont("DVB", 28)
    cv.drawCentredString(px + pw/2, py + 38, "₹3,00,000")
    cv.setFillColor(c("#E6F4F8"))
    cv.setFont("DV", 8.2)
    cv.drawCentredString(px + pw/2, py + 16, "Three Lakh Rupees · Scenario B Build")

    M = 28
    GAP = 16
    cw = W - 2 * M
    col_w = (cw - GAP) / 2

    # --- HERO VISUAL STRIP (CAD Complete + Exploded) ---
    vy = H - bh - 238
    vh = 216
    cv.setFillColor(c("#FFFFFF"))
    cv.setStrokeColor(c(HEX_CYAN))
    cv.setLineWidth(1.5)
    cv.roundRect(M, vy, cw, vh, 8, stroke=1, fill=1)
    draw_img(cv, IMG_CAD_COMPLETE, M + 12, vy + 24, cw * 0.52, vh - 36)
    cv.setStrokeColor(c(HEX_BORDER))
    cv.setLineWidth(0.8)
    cv.line(M + cw * 0.54, vy + 18, M + cw * 0.54, vy + vh - 16)
    draw_img(cv, IMG_CAD_EXPLODED, M + cw * 0.55, vy + 24, cw * 0.44, vh - 36)
    cv.setFillColor(c(HEX_NAVY))
    cv.setFont("DVB", 8.2)
    cv.drawCentredString(M + cw/2, vy + 8,
        "Authentic AUSS Mechanical CAD Revision R3.1 — Complete & Exploded 84-Part Assembly (0 Collisions) · Pre-Fabrication Digital Model (Not Built Hardware)")

    # --- ROW 1: Problem Statement & Proposed Solution ---
    r1_y = vy - 188
    r1_h = 172
    card(cv, M, r1_y, col_w, r1_h, "THE REAL-WORLD PROBLEM", HEX_RED, "01")
    draw_wrapped(cv,
        "• High-Risk Manual Diving: Inspecting harbour walls, jetty piles, dams, bridges & turbid canals exposes divers to severe hazards.\n"
        "• Prohibitive Imported Costs: Research ROVs/AUVs cost ₹20–50 lakh+ (plus ~44% import duties), shutting out colleges & Indian SMEs.\n"
        "• Severe Subsea Physics: Seawater attenuates RF at 535–864 dB/m (no GPS/Wi-Fi); hydrostatic pressure rises ~100.4 mbar/m, buckling thin shells at just 2–12 m.\n"
        "• Fragile Hobby Designs: Typical student builds lack fault isolation, structural safety factors, or proof testing.",
        M + 14, r1_y + r1_h - 46, col_w - 28, "DV", 9.0, 14.0, HEX_TEXT)

    card(cv, M + col_w + GAP, r1_y, col_w, r1_h, "PROPOSED SOLUTION: AUSS", HEX_TEAL, "02")
    draw_wrapped(cv,
        "• Dual-Envelope Structure: CNC 6061-T6 Al pressure hull (Ø130/Ø120 × 5 mm × 400 mm L) inside a flooded 900 × Ø160 mm ASA fairing.\n"
        "• 6-DOF Vectored Drive: 6× IP68 BLDC thrusters (3 CW + 3 CCW) & 40A bidir. ESCs managed by ArduSub.\n"
        "• Role-Separated Electronics: Pixhawk 6C (autopilot), RPi 4 (BlueOS tether) & isolated Teensy 4.1 (safety FSM) on custom 4-layer PCBs.\n"
        "• 14.4 V DC Bus* · Target 5–8 h hotel (4S10P ref, 0 prop.) · 30 m Cat6 tether · Blue Robotics D-01 HD cam + topside YOLOv8.",
        M + col_w + GAP + 14, r1_y + r1_h - 46, col_w - 28, "DV", 9.0, 14.0, HEX_TEXT)

    # --- ROW 2: Key Innovations (Full Width 4 Mini Boxes) ---
    r2_y = r1_y - 122
    r2_h = 106
    card(cv, M, r2_y, cw, r2_h, "KEY TECHNOLOGICAL INNOVATIONS", HEX_NAVY, "03")
    inns = [
        ("Fault-Domain Isolation", "Pixhawk 6C, RPi 4 & Teensy 4.1 separated across dedicated boards so PC crashes never defeat safety."),
        ("56-Eq. Pre-Build Gate", "Buckling (SF 17.56), drag, current & drift verified before spending ₹1 — linked to 166 BOM lines."),
        ("Hybrid R3.1 Modularity", "Proof-testable CNC pressure core + 35 printable ASA/PETG-CF part families (68 pcs) for rapid repair."),
        ("Custom 4L PCBs + C2 UX", "EPDB & CIB KiCad 7 PCBs (0 ERC/DRC) + 36-module React dashboard with explicit freshness tags."),
    ]
    bw = (cw - 28 - 3 * 12) / 4
    for i, (t, d) in enumerate(inns):
        bx = M + 14 + i * (bw + 12)
        cv.setFillColor(c(HEX_PANEL))
        cv.setStrokeColor(c(HEX_TEAL if i % 2 == 0 else HEX_OCEAN))
        cv.setLineWidth(1.0)
        cv.roundRect(bx, r2_y + 10, bw, 56, 5, stroke=1, fill=1)
        cv.setFillColor(c(HEX_NAVY))
        cv.setFont("DVB", 8.8)
        cv.drawString(bx + 8, r2_y + 52, t)
        draw_wrapped(cv, d, bx + 8, r2_y + 40, bw - 16, "DV", 7.6, 10.2, HEX_TEXT)

    # --- ROW 3: Architecture + Applications & Expected Impact ---
    r3_y = r2_y - 208
    r3_h = 192
    card(cv, M, r3_y, cw * 0.56, r3_h, "SYSTEM ARCHITECTURE & BUDGET SPLIT", HEX_OCEAN, "04")
    draw_img(cv, CH_BUDGET_DONUT, M + 8, r3_y + 10, cw * 0.56 - 16, r3_h - 46)

    ax = M + cw * 0.56 + GAP
    aw = cw * 0.44 - GAP
    card(cv, ax, r3_y, aw, r3_h, "APPLICATIONS & IMPACT", HEX_GREEN, "05")
    draw_wrapped(cv,
        "• Ports & Harbours: Jetty piles, quay walls & hull inspection.\n"
        "• Civil Assets: Dam intakes, bridge piers & pipelines.\n"
        "• Environment: River/reservoir monitoring & siltation surveys.\n"
        "• Aquaculture: Cage-net & mooring inspection.\n"
        "• Search & Safety: Pre-diver sweeps in turbid water.\n"
        "• Expected Impact: Lower diver risk, ~85–90% cost drop vs.\n"
        "  imported ROVs & permanent JISCE robotics testbed.",
        ax + 12, r3_y + r3_h - 46, aw - 24, "DV", 8.6, 14.5, HEX_TEXT)
    cv.setFillColor(c("#FEF5E7"))
    cv.setStrokeColor(c(HEX_GOLD))
    cv.roundRect(ax + 12, r3_y + 12, aw - 24, 30, 5, stroke=1, fill=1)
    cv.setFillColor(c(HEX_NAVY))
    cv.setFont("DVB", 8.2)
    cv.drawCentredString(ax + aw/2, r3_y + 24, "+ ₹65,900 Borrowed JISCE Lab Tools (@ ₹0 Cash)")

    # --- ROW 4: Development Status + KPI Strip ---
    r4_y = r3_y - 108
    r4_h = 92
    card(cv, M, r4_y, cw, r4_h, "VERIFIED DEVELOPMENT STATUS (19 DEC 2026)  —  DESIGN & DIGITAL STAGE ONLY (₹0 SPENT)", HEX_GOLD, "06")
    st_items = [
        ("COMPLETED", "Handbook Rev 8 · 56 Eqs\n54 IEEE Refs · BOM Audit", HEX_GREEN, "#E6F4EC"),
        ("DIGITAL PASS", "CAD Rev R3.1 (84 Parts)\n35 Printable Families", HEX_TEAL, "#E6F4F8"),
        ("IN REVIEW", "3× 4L KiCad 7 PCBs\n0 ERC/DRC (GNIT Pending)", "#B7791F", "#FEF5E1"),
        ("PC VERIFIED", "10⁵ Codec Round-Trips\nSimulated C2 Dashboard", HEX_OCEAN, "#E6F4F8"),
        ("PENDING GRANT", "Procurement · CNC · 4L Fab\n150 m Proof & Tank Trials", HEX_RED, "#FDEAEA"),
    ]
    sbw = (cw - 28 - 4 * 10) / 5
    for i, (st, tx, col, bg) in enumerate(st_items):
        sx = M + 14 + i * (sbw + 10)
        cv.setFillColor(c(bg))
        cv.setStrokeColor(c(col))
        cv.setLineWidth(1.0)
        cv.roundRect(sx, r4_y + 10, sbw, 44, 5, stroke=1, fill=1)
        cv.setFillColor(c(col))
        cv.setFont("DVB", 8.0)
        cv.drawCentredString(sx + sbw/2, r4_y + 40, st)
        lines = tx.split("\n")
        cv.setFillColor(c(HEX_TEXT))
        cv.setFont("DV", 7.1)
        cv.drawCentredString(sx + sbw/2, r4_y + 27, lines[0])
        cv.drawCentredString(sx + sbw/2, r4_y + 17, lines[1])

    # --- FOOTER: TEAM, SUPERVISOR & INTEGRITY ---
    fh = 122
    cv.setFillColor(c(HEX_NAVY))
    cv.rect(0, 0, W, fh, stroke=0, fill=1)
    cv.setFillColor(c(HEX_TEAL))
    cv.rect(0, fh, W, 4, stroke=0, fill=1)
    cv.setFillColor(c(HEX_CYAN))
    cv.setFont("DVB", 9.6)
    cv.drawString(M, fh - 24, "PROJECT TEAM (DEPT. OF ECE, B.TECH 2023–2027)  ·  TEAM SIZE: 5")
    cv.setFillColor(c("#FFFFFF"))
    cv.setFont("DV", 9.0)
    tline1 = "1. Saptarshi Majumder (Lead · 123231202072)    2. Sneha Kumari Shaw (123231202080)    3. Samridhya Das (123231202069)"
    tline2 = "4. Debanjan Biswas (123231202019)    5. Ayantika Biswas (123241202204)"
    cv.drawString(M, fh - 44, tline1)
    cv.drawString(M, fh - 60, tline2)
    cv.setFillColor(c(HEX_AMBER))
    cv.setFont("DVB", 9.8)
    cv.drawString(M, fh - 82, f"FACULTY SUPERVISOR:  {PROJECT['supervisor']}, {PROJECT['supervisor_title']}, {PROJECT['institution']}")
    cv.setFillColor(c("#94A3B8"))
    cv.setFont("DVI", 7.0)
    cv.drawString(M, 18,
        "*14.4 V nom. = 4×3.6 V (INR18650-35E; older tables use generic 14.8 V). Endurance & depth values are analytical design targets, not yet wet-tested. "
        "Predecessor AUSD records (ICICET-2026 award & patent app. 202631069434 A) are distinct prior conceptual work.")
    cv.setFillColor(c(HEX_GOLD))
    cv.setFont("DVB", 10.0)
    cv.drawRightString(W - M, fh - 24, "₹3,00,000 REQUEST")
    cv.setFillColor(c("#CBD5E1"))
    cv.setFont("DV", 7.8)
    cv.drawRightString(W - M, fh - 40, "24-Week Roadmap · 3 Tranches (40/40/20)")

    cv.save()

    # Render A3 PDF to crisp 220-DPI PNG
    doc = pymupdf.open(out_pdf)
    pix = doc[0].get_pixmap(dpi=220, alpha=False)
    pix.save(out_png)
    doc.close()
    print("Wrote:", out_pdf)
    print("Wrote:", out_png)

if __name__ == "__main__":
    build_poster()
