"""
AUSS Modular Redesign (R3.2) — Previews, Dimensioned Drawings & Visual Component Catalogue
Generates:
  - 36 Individual high-res multi-view preview PNGs (Isometric + Front/Top silhouette) in:
      16 - Individual Part Previews/
      (+ copies of provisional previews in 21 - Provisional Parts - DO NOT PRINT/)
  - 36 Individual dimensioned PDF engineering drawings in 15 - Engineering Drawings/
  - Assembly A (Empty Structural + Cutaway), Assembly B (Exploded), Assembly C (Hardware Reference DO NOT PRINT) PDFs in 15 - Engineering Drawings/
  - Visual Component Catalogue PDF:
      00 - Master Documentation/AUSS_Modular_Mechanical_Components_and_3D_Printing_Catalogue.pdf
"""

import json
import os
import shutil
import struct
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.patches as patches
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak
)

import cad_mesh_core as cmc

MOD_ROOT = "/Users/saptarshimajumder/Desktop/AUSS/3D Models/Modular Part-by-Part 3D Models"


def shade_tris(norms, c_hex):
    lvec = np.array([0.42, 0.36, 0.83])
    lvec /= np.linalg.norm(lvec)
    d = np.clip(np.abs(norms @ lvec), 0.25, 1.0)
    h = c_hex.lstrip("#")
    rgb = np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])
    return np.column_stack([
        np.clip(rgb[0] * d, 0, 1),
        np.clip(rgb[1] * d, 0, 1),
        np.clip(rgb[2] * d, 0, 1),
        np.ones(len(d)),
    ])


def plot_iso_panel(ax, tris, norms, color_hex, dims):
    if len(tris) > 2200:
        idx = np.linspace(0, len(tris) - 1, 2200, dtype=int)
        t_sub, n_sub = tris[idx], norms[idx]
    else:
        t_sub, n_sub = tris, norms
    cols = shade_tris(n_sub, color_hex)
    poly = Poly3DCollection(t_sub, facecolors=cols, edgecolor=(0.12, 0.12, 0.12, 0.08), linewidths=0.18)
    ax.add_collection3d(poly)
    pts = tris.reshape(-1, 3)
    mn, mx = pts.min(axis=0), pts.max(axis=0)
    c = 0.5 * (mn + mx)
    span = max(mx - mn) * 0.62
    # Draw build-plate reference box at Z=min_z
    bx0, bx1 = c[0] - span, c[0] + span
    by0, by1 = c[1] - span, c[1] + span
    bz = mn[2]
    ax.plot([bx0, bx1, bx1, bx0, bx0], [by0, by0, by1, by1, by0], [bz, bz, bz, bz, bz],
            color="#7F8C8D", linestyle="--", lw=0.8)
    ax.set_xlim(bx0, bx1)
    ax.set_ylim(by0, by1)
    ax.set_zlim(c[2] - span, c[2] + span)
    ax.set_box_aspect([1, 1, 1])
    ax.view_init(elev=27, azim=-44)
    ax.set_xlabel("X (mm)", fontsize=7.5)
    ax.set_ylabel("Y (mm)", fontsize=7.5)
    ax.set_zlabel("Z (mm)", fontsize=7.5)
    ax.tick_params(labelsize=6.5)


def plot_ortho_panel(ax, tris, axes_idx, title, xl, yl, color_hex):
    if len(tris) > 2600:
        idx = np.linspace(0, len(tris) - 1, 2600, dtype=int)
        t_sub = tris[idx]
    else:
        t_sub = tris
    i0, i1 = axes_idx
    xs = t_sub[:, :, i0].flatten()
    ys = t_sub[:, :, i1].flatten()
    pts2 = t_sub[:, :, [i0, i1]]
    segs = np.concatenate([pts2[:, [0, 1], :], pts2[:, [1, 2], :], pts2[:, [2, 0], :]], axis=0)
    from matplotlib.collections import LineCollection
    lc = LineCollection(segs, colors=color_hex, linewidths=0.22, alpha=0.42)
    ax.add_collection(lc)
    mnx, mxx = xs.min(), xs.max()
    mny, mxy = ys.min(), ys.max()
    dx, dy = mxx - mnx, mxy - mny
    pad = max(dx, dy) * 0.16 + 4.0
    ax.set_xlim(mnx - pad, mxx + pad)
    ax.set_ylim(mny - pad, mxy + pad)
    ax.set_aspect("equal")
    ax.grid(True, linestyle=":", alpha=0.45)
    ax.set_title(title, fontsize=8, fontweight="bold", color="#1A252F")
    ax.set_xlabel(xl, fontsize=7)
    ax.set_ylabel(yl, fontsize=7)
    ax.tick_params(labelsize=6.5)
    # Dimension annotation banner
    ax.text(0.5, 0.96, f"{dx:.1f} x {dy:.1f} mm", transform=ax.transAxes,
            ha="center", va="top", fontsize=7, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="#EBF5FB", edgecolor="#2E86C1", lw=0.6))


def read_stl_tris(stl_path):
    with open(stl_path, "rb") as f:
        f.read(80)
        n = struct.unpack("<I", f.read(4))[0]
        raw = f.read(50 * n)
    dt = np.dtype([("n", "<f4", (3,)), ("v", "<f4", (3, 3)), ("attr", "<u2")])
    arr = np.frombuffer(raw, dtype=dt, count=n)
    return arr["v"].astype(np.float64)


def render_individual_previews_and_drawings(manifest):
    prev_dir = os.path.join(MOD_ROOT, "16 - Individual Part Previews")
    prov_dir = os.path.join(MOD_ROOT, "21 - Provisional Parts - DO NOT PRINT")
    dwg_dir = os.path.join(MOD_ROOT, "15 - Engineering Drawings")

    for rec in manifest:
        bname = rec["base_name"]
        stl_path = os.path.join(MOD_ROOT, rec["stl_path_rel"])
        tris = read_stl_tris(stl_path)
        v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
        norms = np.cross(v1 - v0, v2 - v0)
        nl = np.linalg.norm(norms, axis=1, keepdims=True)
        nl[nl < 1e-9] = 1.0
        norms /= nl

        c_hex = "#1E6B52" if rec["approved_for_mfg"] else "#C0392B"
        if rec["part_id"].startswith("EXT"):
            c_hex = "#2E6B9E" if rec["approved_for_mfg"] else "#D35400"
        elif rec["part_id"].startswith(("THR", "SNS", "MST")):
            c_hex = "#34495E" if rec["approved_for_mfg"] else "#8E44AD"

        d = rec["dims_mm"]
        status_str = "APPROVED CONTROLLED PROTO" if rec["approved_for_mfg"] else "PROVISIONAL / ON HOLD — DO NOT PRINT FOR OPS"

        # 1. Multi-view high-res preview PNG (Isometric 3D + Front X-Z + Top X-Y)
        fig = plt.figure(figsize=(10.5, 5.8), dpi=170)
        fig.patch.set_facecolor("white")
        ax_i = fig.add_axes([0.02, 0.12, 0.56, 0.76], projection="3d")
        plot_iso_panel(ax_i, tris, norms, c_hex, d)
        ax_i.set_title("3D Isometric Print Orientation (Z=0 Bed Dashed)", fontsize=8.5, fontweight="bold", color="#0D3B66")

        ax_f = fig.add_axes([0.62, 0.52, 0.34, 0.34])
        plot_ortho_panel(ax_f, tris, (0, 2), "FRONT PROFILE (X-Z)", "X (mm)", "Z (mm)", c_hex)
        ax_t = fig.add_axes([0.62, 0.13, 0.34, 0.31])
        plot_ortho_panel(ax_t, tris, (0, 1), "TOP / BED FOOTPRINT (X-Y)", "X (mm)", "Y (mm)", c_hex)

        fig.suptitle(f"{bname}   |   {d[0]:.1f} x {d[1]:.1f} x {d[2]:.1f} mm   |   Qty: {rec['qty']}   |   {rec['material']}",
                     fontsize=10.5, fontweight="bold", color="#0D3B66", y=0.96)
        fig.text(0.5, 0.04,
                 f"[{status_str}]   Install: {rec['install_orient']}   |   Hollow Interior: YES (Zero Hardware Fused)",
                 ha="center", fontsize=7.8, fontweight="bold",
                 color="#145A32" if rec["approved_for_mfg"] else "#922B21",
                 bbox=dict(boxstyle="round,pad=0.25",
                           facecolor="#D5F5E3" if rec["approved_for_mfg"] else "#FADBD8",
                           edgecolor="#1E8449" if rec["approved_for_mfg"] else "#C0392B", lw=0.8))

        prev_png = os.path.join(prev_dir, f"{bname}_preview.png")
        fig.savefig(prev_png, dpi=170)
        if not rec["approved_for_mfg"]:
            shutil.copy2(prev_png, os.path.join(prov_dir, f"{bname}_preview.png"))
        plt.close(fig)

        # 2. Dimensioned Engineering Drawing PDF (A3/A4 Landscape)
        pdf_path = os.path.join(dwg_dir, f"DWG_{bname}.pdf")
        fig = plt.figure(figsize=(11.69, 8.27), dpi=150)
        fig.patch.set_facecolor("white")
        ax_b = fig.add_axes([0.02, 0.02, 0.96, 0.96])
        ax_b.set_xlim(0, 100)
        ax_b.set_ylim(0, 100)
        ax_b.axis("off")
        ax_b.add_patch(patches.Rectangle((0, 0), 100, 100, fill=False, edgecolor="#1B2631", lw=1.6))
        ax_b.add_patch(patches.Rectangle((52, 0), 48, 22, fill=True, facecolor="#F8F9F9", edgecolor="#1B2631", lw=1.2))
        ax_b.plot([52, 100], [15, 15], color="#1B2631", lw=0.8)
        ax_b.plot([52, 100], [8, 8], color="#1B2631", lw=0.8)
        ax_b.plot([76, 76], [0, 15], color="#1B2631", lw=0.8)

        ax_b.text(53.5, 18.2, "AUSS MODULAR REDESIGN — HOLLOW PART DRAWING", fontsize=8, fontweight="bold", color="#0D3B66")
        ax_b.text(53.5, 11.2, f"PART: {bname}", fontsize=7.0, fontweight="bold", color="#1B2631")
        ax_b.text(77.5, 11.2, f"MAT: {rec['material']} | QTY: {rec['qty']}", fontsize=7.0, color="#1B2631")
        ax_b.text(53.5, 4.2, f"UNITS: mm | REV: {rec['revision']} ({rec['mod_status']})", fontsize=6.6, color="#2C3E50")
        ax_b.text(77.5, 4.2, f"VOL: {rec['volume_cm3_solid']:.1f} cm3 | ~{rec['est_filament_g_unit']:.1f} g", fontsize=6.6, color="#2C3E50")

        ax_b.add_patch(patches.Rectangle((0, 0), 52, 22, fill=True, facecolor="#FBFCFC", edgecolor="#1B2631", lw=1.2))
        notes = (
            f"MODULAR MANUFACTURING & ASSEMBLY NOTES:\n"
            f"1. Print Orientation: {rec['print_orient']}\n"
            f"2. Installed Location: {rec['install_orient']}\n"
            f"3. Hollow Interior Rule: Zero electronics/battery solids fused in CAD.\n"
            f"4. Fasteners / Hardware: {rec['fasteners']}\n"
            f"5. Preliminary Slicer: {rec['layer_h']} mm | {rec['walls']} walls | {rec['infill']}\n"
            f"6. Status: {status_str}"
        )
        ax_b.text(1.2, 20.3, notes, fontsize=6.2, va="top", color="#1B2631", linespacing=1.35)

        if "MOCK-UP" in rec["remarks"] or not rec["approved_for_mfg"]:
            badge_txt = "FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED" if "MOCK-UP" in rec["remarks"] else "PROVISIONAL / ON HOLD — EXCLUDED FROM FOLDER 11 PRINT QUEUE"
            ax_b.text(50, 96.8, badge_txt, ha="center", va="center", fontsize=8.8, fontweight="bold",
                      color="#922B21", bbox=dict(boxstyle="round,pad=0.3", facecolor="#FADBD8", edgecolor="#C0392B", lw=1))

        plot_ortho_panel(fig.add_axes([0.07, 0.60, 0.38, 0.32]), tris, (0, 2), "FRONT VIEW (X-Z)", "X (mm)", "Z (mm)", c_hex)
        plot_ortho_panel(fig.add_axes([0.07, 0.26, 0.38, 0.28]), tris, (0, 1), "TOP / BED VIEW (X-Y)", "X (mm)", "Y (mm)", c_hex)
        plot_ortho_panel(fig.add_axes([0.53, 0.60, 0.38, 0.32]), tris, (1, 2), "RIGHT SIDE VIEW (Y-Z)", "Y (mm)", "Z (mm)", c_hex)
        ax_i3 = fig.add_axes([0.54, 0.25, 0.40, 0.31], projection="3d")
        plot_iso_panel(ax_i3, tris, norms, c_hex, d)
        ax_i3.set_title("ISOMETRIC PRINT VIEW", fontsize=8, fontweight="bold", color="#1A252F", pad=2)

        with PdfPages(pdf_path) as pdf:
            pdf.savefig(fig)
        plt.close(fig)

    # Assembly PDF Sheets (A, B, C, Cutaway)
    for title, img_rel, pdf_name, note in [
        ("ASSEMBLY A — EMPTY STRUCTURAL ASSEMBLY (HOLLOW INTERIOR)",
         "01 - Empty Structural Assembly/AUSS_Assembly_A_Empty_Structural_View.png",
         "DWG_AUSS_ASSEMBLY_A_EMPTY_STRUCTURAL_R32.pdf",
         "Contains ONLY printable hollow mechanical parts. Print individual STLs from Folder 11 — NEVER print whole assembly."),
        ("ASSEMBLY A — SECTIONED CUTAWAY EXPOSING HOLLOW INTERIORS",
         "01 - Empty Structural Assembly/AUSS_Assembly_A_Hollow_Section_Cutaway.png",
         "DWG_AUSS_ASSEMBLY_A_HOLLOW_CUTAWAY_R32.pdf",
         "Confirms Bay 1/2/3 PCB, Compute, & Battery hardware spaces are physically open & empty inside the fairing."),
        ("ASSEMBLY B — EXPLODED MODULAR MECHANICAL ASSEMBLY",
         "02 - Exploded Mechanical Assembly/AUSS_Assembly_B_Exploded_Mechanical_Labelled.png",
         "DWG_AUSS_ASSEMBLY_B_EXPLODED_MECHANICAL_R32.pdf",
         "Shows independent printable components separated along physical assembly axes with Part IDs."),
        ("ASSEMBLY C — HARDWARE REFERENCE MODEL (DO NOT PRINT)",
         "19 - Hardware Reference Models - DO NOT PRINT/REFERENCE_ONLY_CONTAINS_NON_PRINTABLE_HARDWARE_DO_NOT_PRINT.png",
         "DWG_AUSS_ASSEMBLY_C_HARDWARE_REFERENCE_DO_NOT_PRINT.pdf",
         "REFERENCE ONLY: Includes CNC Al 6061-T6 hull, Ø150 end-caps, M6 tie-rods, PCBs, 4S10P battery, Jetson, Pi 4, Pixhawk & T200s."),
    ]:
        ip = os.path.join(MOD_ROOT, img_rel)
        if not os.path.exists(ip):
            continue
        fig = plt.figure(figsize=(11.69, 8.27), dpi=150)
        fig.patch.set_facecolor("white")
        ax_b = fig.add_axes([0.02, 0.02, 0.96, 0.96])
        ax_b.set_xlim(0, 100)
        ax_b.set_ylim(0, 100)
        ax_b.axis("off")
        ax_b.add_patch(patches.Rectangle((0, 0), 100, 100, fill=False, edgecolor="#1B2631", lw=1.6))
        ax_b.add_patch(patches.Rectangle((0, 0), 100, 12, fill=True, facecolor="#F8F9F9", edgecolor="#1B2631", lw=1.2))
        ax_b.text(2, 7.5, title, fontsize=10, fontweight="bold", color="#0D3B66")
        ax_b.text(2, 2.5, note, fontsize=7.5, color="#922B21", fontweight="bold")
        ax_i = fig.add_axes([0.04, 0.14, 0.92, 0.82])
        ax_i.imshow(plt.imread(ip))
        ax_i.axis("off")
        with PdfPages(os.path.join(dwg_dir, pdf_name)) as pdf:
            pdf.savefig(fig)
        plt.close(fig)

    print(f"Generated {len(manifest)} individual preview PNGs and {len(manifest) + 4} PDF engineering drawings.")


def build_visual_catalogue_pdf(manifest):
    out_pdf = os.path.join(MOD_ROOT, "00 - Master Documentation", "AUSS_Modular_Mechanical_Components_and_3D_Printing_Catalogue.pdf")
    doc = SimpleDocTemplate(out_pdf, pagesize=A4, leftMargin=13*mm, rightMargin=13*mm, topMargin=14*mm, bottomMargin=14*mm)
    ss = getSampleStyleSheet()
    st_t = ParagraphStyle("CT", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=colors.HexColor("#0D3B66"), spaceAfter=4)
    st_s = ParagraphStyle("CS", parent=ss["Normal"], fontName="Helvetica", fontSize=9.5, leading=13, textColor=colors.HexColor("#34495E"), spaceAfter=8)
    st_h = ParagraphStyle("CH", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=12.5, leading=15, textColor=colors.HexColor("#0D3B66"), spaceBefore=8, spaceAfter=4)
    st_b = ParagraphStyle("CB", parent=ss["Normal"], fontName="Helvetica", fontSize=8.3, leading=11.0, textColor=colors.HexColor("#1B2631"), spaceAfter=4)
    st_w = ParagraphStyle("CW", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=8.5, leading=11.5, textColor=colors.HexColor("#922B21"), backColor=colors.HexColor("#FADBD8"), borderPadding=5, spaceAfter=6)
    st_td = ParagraphStyle("CTD", parent=ss["Normal"], fontName="Helvetica", fontSize=7.8, leading=10.2, textColor=colors.HexColor("#1B2631"))

    story = [
        Paragraph("AUSS – Modular Mechanical Components and 3D Printing Catalogue", st_t),
        Paragraph("Visual Identification, Dimension, Approval & Holloway Verification Catalogue (CAD Rev R3.2 / R3.1)", st_s),
        Paragraph("<b>MANUFACTURING RULE:</b> Only the <b>21 Approved Printable Components</b> inside <i>11 - Individual Print Ready STL Files/</i> may be released directly to calibration/prototype printing. The <b>15 Provisional / Engineering-Review Parts</b> reside separately in <i>21 - Provisional Parts - DO NOT PRINT/</i>. None of the printable parts contain fused batteries, PCBs, compute boards, motors, or CNC pressure hulls.", st_w),
    ]

    # Add Reference Assembly A Cutaway & Assembly B Exploded diagrams on Cover Spread
    for img_rel, cap in [
        ("01 - Empty Structural Assembly/AUSS_Assembly_A_Hollow_Section_Cutaway.png", "Reference View 1: Assembly A Empty Structural Cutaway — confirms open internal cavities across Nose, Bay 1, Bay 2, Bay 3."),
        ("02 - Exploded Mechanical Assembly/AUSS_Assembly_B_Exploded_Mechanical_Labelled.png", "Reference View 2: Assembly B Exploded Mechanical Assembly — independent modular components with Part IDs."),
    ]:
        ip = os.path.join(MOD_ROOT, img_rel)
        if os.path.exists(ip):
            story.append(RLImage(ip, width=180*mm, height=106*mm))
            story.append(Paragraph(f"<i>{cap}</i>", st_b))

    story.append(PageBreak())
    story.append(Paragraph("Complete Visual Component Directory (36 Independent Modular Part Families)", st_h))

    # 2 components per page (large clear visual cards!)
    prev_dir = os.path.join(MOD_ROOT, "16 - Individual Part Previews")
    for idx, rec in enumerate(manifest):
        bname = rec["base_name"]
        d = rec["dims_mm"]
        img_p = os.path.join(prev_dir, f"{bname}_preview.png")
        appr_badge = "<font color='#145A32'><b>APPROVED CONTROLLED PROTOTYPE</b></font>" if rec["approved_for_mfg"] else "<font color='#922B21'><b>PROVISIONAL / ON HOLD (FOLDER 21)</b></font>"

        info_html = (
            f"<b>Part Number:</b> {rec['part_id']} &nbsp;|&nbsp; <b>Name:</b> {rec['part_name'].replace('_', ' ')} ({rec['revision']} — {rec['mod_status']})<br/>"
            f"<b>Approval Status:</b> {appr_badge} &nbsp;|&nbsp; <b>Qty Req:</b> {rec['qty']} pcs &nbsp;|&nbsp; <b>Material:</b> {rec['material']}<br/>"
            f"<b>Dimensions (X x Y x Z):</b> {d[0]:.1f} x {d[1]:.1f} x {d[2]:.1f} mm &nbsp;|&nbsp; <b>Est:</b> ~{rec['est_filament_g_unit']:.1f} g/pc (~{rec['est_print_hr_unit']:.1f} hr)<br/>"
            f"<b>STL File:</b> <i>{os.path.basename(rec['stl_path_rel'])}</i><br/>"
            f"<b>Assembly Location:</b> {rec['install_orient']}<br/>"
            f"<b>Verification / Dependencies:</b> {rec['deps']}<br/>"
            f"<b>Mechanical Purpose & Notes:</b> {rec['remarks']}"
        )

        img_flow = RLImage(img_p, width=174*mm, height=96*mm) if os.path.exists(img_p) else Paragraph("[Missing Preview]", st_td)
        card = Table([[img_flow], [Paragraph(info_html, st_td)]], colWidths=[182*mm])
        card.setStyle(TableStyle([
            ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#1F618D") if rec["approved_for_mfg"] else colors.HexColor("#C0392B")),
            ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#F8F9F9") if rec["approved_for_mfg"] else colors.HexColor("#FDEDEC")),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        story.append(card)
        story.append(Spacer(1, 3*mm))
        if idx % 2 == 1 and idx < len(manifest) - 1:
            story.append(PageBreak())

    doc.build(story)
    print("Saved Catalogue PDF:", out_pdf)


def main():
    manifest = json.load(open(os.path.join(MOD_ROOT, "20 - Design Verification Reports", "modular_cad_verification_manifest.json")))
    render_individual_previews_and_drawings(manifest)
    build_visual_catalogue_pdf(manifest)


if __name__ == "__main__":
    main()
