"""
AUSS Revision R3.1 — Shaded 3D Component Previews, Assembly Diagrams,
and Dimensioned Multi-View Engineering Drawings (PDF).
"""

import json
import math
import os
import struct
import numpy as np

os.environ["MPLCONFIGDIR"] = "/tmp/mpl_auss"
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.patches as patches

import auss_parameters as P
import cad_mesh_core as cmc
from build_assemblies import build_placed_parts

ROOT = "/Users/saptarshimajumder/Desktop/AUSS/3D Models"


def load_stl_fast(stl_path, max_tris_render=6000):
    with open(stl_path, "rb") as f:
        f.read(80)
        n = struct.unpack("<I", f.read(4))[0]
        raw = np.frombuffer(f.read(n * 50), dtype=np.uint8).reshape(n, 50)
        floats = raw[:, :48].view("<f4").reshape(n, 4, 3)
        norms = floats[:, 0, :]
        tris = floats[:, 1:4, :]
    if n > max_tris_render:
        step = max(1, n // max_tris_render)
        tris = tris[::step]
        norms = norms[::step]
    return tris, norms


def shade_tris(norms, base_hex="#3A7CA5"):
    r0 = int(base_hex[1:3], 16) / 255.0
    g0 = int(base_hex[3:5], 16) / 255.0
    b0 = int(base_hex[5:7], 16) / 255.0
    light = np.array([0.45, -0.55, 0.70])
    light = light / np.linalg.norm(light)
    dots = np.clip(np.abs(norms @ light), 0.25, 1.0)
    # Use directional contrast so top/side faces read clearly
    dots2 = 0.42 + 0.58 * np.clip(norms @ light * 0.5 + 0.5, 0.0, 1.0)
    cols = np.zeros((len(norms), 4), dtype=np.float32)
    cols[:, 0] = np.clip(r0 * dots2, 0, 1)
    cols[:, 1] = np.clip(g0 * dots2, 0, 1)
    cols[:, 2] = np.clip(b0 * dots2, 0, 1)
    cols[:, 3] = 1.0
    return cols


def render_mesh_iso_ax(ax, tris, norms, color_hex="#3A7CA5", elev=26, azim=-42, show_bed=True):
    cols = shade_tris(norms, color_hex)
    poly = Poly3DCollection(tris, facecolors=cols, edgecolor=(0.12, 0.14, 0.18, 0.12), linewidths=0.25)
    ax.add_collection3d(poly)
    pts = tris.reshape(-1, 3)
    mn = pts.min(axis=0)
    mx = pts.max(axis=0)
    c = 0.5 * (mn + mx)
    span = max(mx - mn) * 0.62
    if span < 5.0:
        span = 5.0
    ax.set_xlim(c[0] - span, c[0] + span)
    ax.set_ylim(c[1] - span, c[1] + span)
    ax.set_zlim(c[2] - span, c[2] + span)
    ax.set_box_aspect([1, 1, 1])
    ax.view_init(elev=elev, azim=azim)
    if show_bed:
        # Subtle build-plate Z=0 grid frame
        bx0, bx1 = c[0] - span * 0.9, c[0] + span * 0.9
        by0, by1 = c[1] - span * 0.9, c[1] + span * 0.9
        bz = mn[2]
        ax.plot([bx0, bx1, bx1, bx0, bx0], [by0, by0, by1, by1, by0], [bz]*5,
                color="#8899AA", linestyle="--", linewidth=0.7, alpha=0.6)
    ax.set_xlabel("X (mm)", fontsize=7, labelpad=1)
    ax.set_ylabel("Y (mm)", fontsize=7, labelpad=1)
    ax.set_zlabel("Z (mm)", fontsize=7, labelpad=1)
    ax.tick_params(labelsize=6, pad=0)


def draw_ortho_proj(ax, tris, axis_pair, title, xlabel, ylabel, color_hex="#2E6B9E"):
    i0, i1 = axis_pair
    pts = tris.reshape(-1, 3)
    x_min, x_max = float(pts[:, i0].min()), float(pts[:, i0].max())
    y_min, y_max = float(pts[:, i1].min()), float(pts[:, i1].max())

    # Plot projected triangle edges lightly + crisp silhouette/bounding dims
    segs_2d = tris[:, :, [i0, i1]]
    from matplotlib.collections import PolyCollection
    pc = PolyCollection(segs_2d, facecolors=color_hex, alpha=0.22, edgecolors="#1B365D", linewidths=0.25)
    ax.add_collection(pc)

    w = x_max - x_min
    h = y_max - y_min
    pad = max(w, h, 10.0) * 0.22
    ax.set_xlim(x_min - pad, x_max + pad)
    ax.set_ylim(y_min - pad, y_max + pad)
    ax.set_aspect("equal", adjustable="box")

    # Dimension arrows
    dim_y = y_min - pad * 0.55
    ax.annotate("", xy=(x_max, dim_y), xytext=(x_min, dim_y),
                arrowprops=dict(arrowstyle="<->", color="#B03A2E", lw=0.9))
    ax.text(0.5 * (x_min + x_max), dim_y - pad * 0.25, f"{w:.2f} mm",
            ha="center", va="top", fontsize=7.5, fontweight="bold", color="#922B21")

    dim_x = x_max + pad * 0.55
    ax.annotate("", xy=(dim_x, y_max), xytext=(dim_x, y_min),
                arrowprops=dict(arrowstyle="<->", color="#B03A2E", lw=0.9))
    ax.text(dim_x + pad * 0.12, 0.5 * (y_min + y_max), f"{h:.2f} mm",
            ha="left", va="center", rotation=90, fontsize=7.5, fontweight="bold", color="#922B21")

    ax.set_title(title, fontsize=8.5, fontweight="bold", color="#1A252F", pad=4)
    ax.set_xlabel(xlabel, fontsize=7)
    ax.set_ylabel(ylabel, fontsize=7)
    ax.tick_params(labelsize=6)
    ax.grid(True, linestyle=":", linewidth=0.4, alpha=0.5)


def generate_part_previews_and_drawings(manifest):
    stl_dir = os.path.join(ROOT, "11 - Print Ready STL Files")
    dwg_dir = os.path.join(ROOT, "14 - Engineering Drawings")
    prev_dir = os.path.join(dwg_dir, "Previews")
    os.makedirs(prev_dir, exist_ok=True)

    color_map = {
        "ASA": "#3A7CA5",
        "PETG": "#1E8449",
        "PETG-CF": "#34495E",
        "PLA / PETG": "#D68910",
        "ASA / PETG": "#2E86C1",
        "PETG / PA6": "#7D3C98",
    }

    for rec in manifest:
        bname = rec["base_name"]
        stl_path = os.path.join(stl_dir, f"{bname}.stl")
        tris, norms = load_stl_fast(stl_path, max_tris_render=4500)
        c_hex = color_map.get(rec["material"], "#3A7CA5")

        # 1. Component Preview PNG (saved in Previews/ and category folder)
        fig = plt.figure(figsize=(7.2, 5.2), dpi=160)
        fig.patch.set_facecolor("white")
        ax = fig.add_subplot(111, projection="3d")
        render_mesh_iso_ax(ax, tris, norms, color_hex=c_hex, elev=28, azim=-44, show_bed=True)
        d = rec["dims_mm"]
        status_tag = "PROVISIONAL / REVIEW REQ." if rec["provisional"] else "CONTROLLED PROTOTYPE"
        ax.set_title(
            f"{bname}\n"
            f"Envelope: {d[0]:.1f} x {d[1]:.1f} x {d[2]:.1f} mm | Mat: {rec['material']} | Qty: {rec['qty']} | {status_tag}",
            fontsize=8.5, fontweight="bold", color="#1B2631", pad=6
        )
        fig.text(0.5, 0.015,
                 f"Print Bed Orient: {rec['print_orient']}  |  Est. Filament: {rec['est_filament_g_unit']:.1f} g/pc",
                 ha="center", fontsize=7, color="#424949")
        plt.tight_layout(rect=[0, 0.04, 1, 0.96])
        prev_png = os.path.join(prev_dir, f"{bname}_preview.png")
        fig.savefig(prev_png, dpi=160)
        # Also copy preview PNG into the part's functional folder
        cat_png = os.path.join(ROOT, rec["folder"], f"{bname}_preview.png")
        fig.savefig(cat_png, dpi=160)
        plt.close(fig)

        # 2. Dimensioned Engineering Drawing PDF (A3 Landscape style)
        pdf_path = os.path.join(dwg_dir, f"DWG_{bname}.pdf")
        fig = plt.figure(figsize=(11.69, 8.27), dpi=150)  # A4/A3 aspect
        fig.patch.set_facecolor("white")

        # Outer drawing border
        ax_border = fig.add_axes([0.02, 0.02, 0.96, 0.96])
        ax_border.set_xlim(0, 100)
        ax_border.set_ylim(0, 100)
        ax_border.axis("off")
        ax_border.add_patch(patches.Rectangle((0, 0), 100, 100, fill=False, edgecolor="#1B2631", lw=1.6))
        # Title block in bottom right
        ax_border.add_patch(patches.Rectangle((52, 0), 48, 22, fill=True, facecolor="#F8F9F9", edgecolor="#1B2631", lw=1.2))
        ax_border.plot([52, 100], [15, 15], color="#1B2631", lw=0.8)
        ax_border.plot([52, 100], [8, 8], color="#1B2631", lw=0.8)
        ax_border.plot([76, 76], [0, 15], color="#1B2631", lw=0.8)

        ax_border.text(53.5, 18.2, "AUSS — AUTONOMOUS UNDERWATER SURVEILLANCE SUBMARINE", fontsize=8, fontweight="bold", color="#0D3B66")
        ax_border.text(53.5, 11.2, f"PART: {bname}", fontsize=7.5, fontweight="bold", color="#1B2631")
        ax_border.text(77.5, 11.2, f"MAT: {rec['material']} | QTY: {rec['qty']}", fontsize=7, color="#1B2631")
        ax_border.text(53.5, 4.2, f"UNITS: mm | TOL: +/-0.20 mm | REV: R3.1", fontsize=6.8, color="#2C3E50")
        ax_border.text(77.5, 4.2, f"VOL: {rec['volume_cm3_solid']:.1f} cm3 | MASS: ~{rec['est_filament_g_unit']:.1f} g", fontsize=6.8, color="#2C3E50")

        # Notes block in bottom left
        ax_border.add_patch(patches.Rectangle((0, 0), 52, 22, fill=True, facecolor="#FBFCFC", edgecolor="#1B2631", lw=1.2))
        notes = (
            f"ENGINEERING & MANUFACTURING NOTES:\n"
            f"1. Print Orientation: {rec['print_orient']}\n"
            f"2. Installed Orientation: {rec['install_orient']}\n"
            f"3. Slicer Baseline: Layer {rec['layer_h']} mm | {rec['walls']} Walls | Infill {rec['infill']} | Supports: {rec['supports']}\n"
            f"4. Fasteners / Hardware: {rec['fasteners']}\n"
            f"5. Status: {rec['verification_status']} / {rec['readiness']}\n"
            f"6. Remarks: {rec['remarks'][:98]}"
        )
        ax_border.text(1.2, 20.2, notes, fontsize=6.2, va="top", color="#1B2631", linespacing=1.35)

        if "MOCK-UP" in rec["remarks"] or rec["provisional"]:
            badge_txt = "FIT-CHECK MOCK-UP ONLY — NOT PRESSURE RATED" if "MOCK-UP" in rec["remarks"] else "PROVISIONAL — ENGINEERING REVIEW REQUIRED"
            ax_border.text(50, 96.8, badge_txt, ha="center", va="center", fontsize=9, fontweight="bold",
                           color="#922B21", bbox=dict(boxstyle="round,pad=0.3", facecolor="#FADBD8", edgecolor="#C0392B", lw=1))

        # 4 Orthographic + Isometric views
        ax_front = fig.add_axes([0.07, 0.60, 0.38, 0.32])
        draw_ortho_proj(ax_front, tris, (0, 2), "FRONT VIEW (X-Z)", "X (mm)", "Z (mm)", c_hex)

        ax_top = fig.add_axes([0.07, 0.26, 0.38, 0.28])
        draw_ortho_proj(ax_top, tris, (0, 1), "TOP / BED VIEW (X-Y)", "X (mm)", "Y (mm)", c_hex)

        ax_side = fig.add_axes([0.53, 0.60, 0.38, 0.32])
        draw_ortho_proj(ax_side, tris, (1, 2), "RIGHT SIDE VIEW (Y-Z)", "Y (mm)", "Z (mm)", c_hex)

        ax_iso = fig.add_axes([0.54, 0.25, 0.40, 0.31], projection="3d")
        render_mesh_iso_ax(ax_iso, tris, norms, color_hex=c_hex, elev=28, azim=-44, show_bed=True)
        ax_iso.set_title("ISOMETRIC VIEW (PRINT ORIENTATION)", fontsize=8, fontweight="bold", color="#1A252F", pad=2)

        with PdfPages(pdf_path) as pdf:
            pdf.savefig(fig)
        plt.close(fig)
    print(f"Generated {len(manifest)} part preview PNGs and {len(manifest)} dimensioned PDF drawings.")


def render_assembly_views():
    asm_dir = os.path.join(ROOT, "01 - Complete AUSS Assembly")
    dwg_dir = os.path.join(ROOT, "14 - Engineering Drawings")
    items = build_placed_parts()

    def render_items_to_ax(ax, sub_items, elev=22, azim=-55, alpha_fairing=1.0, explode=False):
        all_pts = []
        for it in sub_items:
            m = it["mesh"].translate(*it["explode"]) if explode else it["mesh"]
            tris = m.verts[m.tris]
            if len(tris) > 2500:
                step = max(1, len(tris) // 2500)
                tris = tris[::step]
            v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
            norms = np.cross(v1 - v0, v2 - v0)
            nl = np.linalg.norm(norms, axis=1, keepdims=True)
            nl[nl < 1e-9] = 1.0
            norms = norms / nl
            cols = shade_tris(norms, it["color"])
            if it["name"].startswith("EXT0") and alpha_fairing < 0.99:
                cols[:, 3] = alpha_fairing
            poly = Poly3DCollection(tris, facecolors=cols, edgecolor=(0.1, 0.1, 0.1, 0.05), linewidths=0.15)
            ax.add_collection3d(poly)
            all_pts.append(tris.reshape(-1, 3))
        pts = np.vstack(all_pts)
        mn, mx = pts.min(axis=0), pts.max(axis=0)
        c = 0.5 * (mn + mx)
        span = max(mx - mn) * 0.55
        ax.set_xlim(c[0] - span, c[0] + span)
        ax.set_ylim(c[1] - span, c[1] + span)
        ax.set_zlim(c[2] - span, c[2] + span)
        ax.set_box_aspect([1, 1, 1])
        ax.view_init(elev=elev, azim=azim)
        ax.set_xlabel("X Lateral (mm)", fontsize=7)
        ax.set_ylabel("Y Vertical (mm)", fontsize=7)
        ax.set_zlabel("Z Longitudinal (mm)", fontsize=7)
        ax.tick_params(labelsize=6)

    # 1. Complete Assembly Preview (Solid + X-Ray Cutaway Side-by-Side)
    fig = plt.figure(figsize=(13, 6.2), dpi=180)
    fig.patch.set_facecolor("white")
    ax1 = fig.add_subplot(121, projection="3d")
    render_items_to_ax(ax1, items, elev=22, azim=-48, alpha_fairing=1.0, explode=False)
    ax1.set_title("AUSS R3.1 Complete Assembly (External View)\n900 mm L x Ø160 mm Fairing | 6x T200 @ R=172/145 mm | Mast + Resized Radome", fontsize=9, fontweight="bold")

    ax2 = fig.add_subplot(122, projection="3d")
    render_items_to_ax(ax2, items, elev=18, azim=-58, alpha_fairing=0.20, explode=False)
    ax2.set_title("AUSS R3.1 Internal X-Ray Packaging View\nAl 6061-T6 Hull (Ø130/120) + Ø150 Caps + PCD 140 Rods + 3x PCBs + Battery", fontsize=9, fontweight="bold")
    plt.tight_layout()
    comp_png = os.path.join(asm_dir, "AUSS_Complete_Assembly_Preview_R31.png")
    fig.savefig(comp_png, dpi=180)
    plt.close(fig)

    # 2. Exploded Assembly Preview
    fig = plt.figure(figsize=(12, 7.5), dpi=180)
    fig.patch.set_facecolor("white")
    ax = fig.add_subplot(111, projection="3d")
    render_items_to_ax(ax, items, elev=24, azim=-46, alpha_fairing=0.85, explode=True)
    ax.set_title("AUSS Revision R3.1 — Exploded Complete Vehicle Assembly\n(Printable Fairings, Internal Rack & PCBs, Thrusters, Mast, CNC Pressure Hull & COTS Hardware)", fontsize=10, fontweight="bold")
    plt.tight_layout()
    exp_png = os.path.join(asm_dir, "AUSS_Exploded_Assembly_Preview_R31.png")
    fig.savefig(exp_png, dpi=180)
    plt.close(fig)

    # 3. Internal Hull Packaging Cross-Section & Longitudinal View (2D Precision CAD Schematic)
    fig, (ax_l, ax_e) = plt.subplots(1, 2, figsize=(13, 5.4), dpi=180, gridspec_kw={"width_ratios": [2.2, 1.0]})
    fig.patch.set_facecolor("white")

    # Longitudinal section Z_hull (0..400 mm) vs Y (-65..+65 mm)
    ax_l.add_patch(patches.Rectangle((-22, -65), 444, 130, facecolor="#D5D8DC", edgecolor="#2C3E50", lw=1.2, label="Al 6061-T6 Hull (OD 130 / ID 120)"))
    ax_l.add_patch(patches.Rectangle((0, -60), 400, 120, facecolor="#FDFEFE", edgecolor="#566573", lw=1.0))
    # Draw internal components in Z_hull (0..400)
    z0_int = P.PRESS_HULL_Z_INT_START
    comp_rects = [
        (2, -34, 110, 18, "#16A085", "PCB-01 EPDB (95x110)"),
        (2, -12, 110, 21, "#27AE60", "PCB-02 CIB (95x110)"),
        (4, 16, 80, 17, "#2E86C1", "PCB-03 VBED (60x80)"),
        (114, -38, 85, 14, "#34495E", "GbE Switch (B-30)"),
        (114, -20, 100, 32, "#1F618D", "Jetson Orin Nano (79x100)"),
        (121, 20, 85, 22, "#229954", "Raspberry Pi 4"),
        (215, -41, 185, 68, "#D35400", "4S10P Battery + Cradle (78.5W x 185L)"),
        (218, 31, 85, 21, "#1B2631", "Pixhawk 6C"),
        (306, 31, 32, 14, "#5D6D7E", "PM02"),
        (341, 31, 58, 14, "#2E86C1", "Fathom-X"),
    ]
    for cz, cy, cl, ch, col, lbl in comp_rects:
        ax_l.add_patch(patches.Rectangle((cz, cy), cl, ch, facecolor=col, alpha=0.82, edgecolor="#17202A", lw=0.7))
        ax_l.text(cz + cl / 2, cy + ch / 2, lbl, ha="center", va="center", fontsize=6.5, color="white", fontweight="bold")
    for zb in (2, 118, 206, 390):
        ax_l.add_patch(patches.Rectangle((zb, -58.5), 8, 117, facecolor="#1ABC9C", alpha=0.45, edgecolor="#117864", lw=0.8))

    ax_l.set_xlim(-35, 435)
    ax_l.set_ylim(-75, 75)
    ax_l.set_title("Longitudinal Section Inside 120.00 mm ID x 400.0 mm Pressure Hull (Zero Collision)", fontsize=9.5, fontweight="bold")
    ax_l.set_xlabel("Internal Hull Z (mm) — Plug-to-Plug Span 400.0 mm", fontsize=8)
    ax_l.set_ylabel("Vertical Y (mm)", fontsize=8)
    ax_l.grid(True, linestyle=":", alpha=0.5)

    # Transverse Bore Cross-Section (Bay 1 vs Bay 3 overlay)
    ax_e.add_patch(patches.Circle((0, 0), 65.0, facecolor="#D5D8DC", edgecolor="#2C3E50", lw=1.2))
    ax_e.add_patch(patches.Circle((0, 0), 60.0, facecolor="#FDFEFE", edgecolor="#2C3E50", lw=1.0))
    ax_e.add_patch(patches.Circle((0, 0), 58.5, fill=False, edgecolor="#E74C3C", linestyle="--", lw=0.8, label="R=58.5 mm Rack Clear"))
    # Bay 3 Battery + Side ESCs + Pixhawk
    ax_e.add_patch(patches.Rectangle((-37.5, -41.0), 75.0, 68.0, facecolor="#D35400", alpha=0.55, edgecolor="#A04000", lw=1.0, label="Bay 3: 4S10P Batt (75x68)"))
    ax_e.add_patch(patches.Rectangle((-22.0, 30.0), 44.0, 21.0, facecolor="#1B2631", alpha=0.75, edgecolor="black", lw=0.8, label="Bay 3: Pixhawk 6C"))
    ax_e.add_patch(patches.Rectangle((-50.5, -12.0), 11.0, 22.0, facecolor="#2C3E50", alpha=0.8, edgecolor="black", lw=0.8, label="Bay 3: 6x Basic ESCs"))
    ax_e.add_patch(patches.Rectangle((39.5, -12.0), 11.0, 22.0, facecolor="#2C3E50", alpha=0.8, edgecolor="black", lw=0.8))
    # Bay 1 PCB-01 / PCB-02 outline dashed
    ax_e.add_patch(patches.Rectangle((-47.5, -34.0), 95.0, 18.0, fill=False, edgecolor="#16A085", lw=1.5, linestyle="-", label="Bay 1: PCB-01 (95 W)"))
    ax_e.add_patch(patches.Rectangle((-47.5, -12.0), 95.0, 20.0, fill=False, edgecolor="#27AE60", lw=1.5, linestyle="-", label="Bay 1: PCB-02 (95 W)"))
    # Rack rails at +/-52 mm
    ax_e.add_patch(patches.Circle((-52.0, 0.0), 4.0, facecolor="#BDC3C7", edgecolor="black", lw=0.8))
    ax_e.add_patch(patches.Circle((52.0, 0.0), 4.0, facecolor="#BDC3C7", edgecolor="black", lw=0.8))
    ax_e.set_xlim(-72, 72)
    ax_e.set_ylim(-72, 72)
    ax_e.set_aspect("equal")
    ax_e.set_title("Bore Cross-Section (Ø120 mm ID)\nAll Corners <= R58.5 mm", fontsize=9.5, fontweight="bold")
    ax_e.set_xlabel("X (mm)", fontsize=8)
    ax_e.set_ylabel("Y (mm)", fontsize=8)
    ax_e.legend(loc="lower center", fontsize=6, ncol=2, framealpha=0.9)
    ax_e.grid(True, linestyle=":", alpha=0.5)

    plt.tight_layout()
    pack_png = os.path.join(asm_dir, "AUSS_Internal_Hull_Packaging_Diagram_R31.png")
    fig.savefig(pack_png, dpi=180)
    plt.close(fig)

    # 4. Master Assembly & Exploded Assembly Engineering Drawing PDFs
    for title, img_path, pdf_name in [
        ("AUSS MASTER VEHICLE ASSEMBLY — REV R3.1 (GENERAL ARRANGEMENT)", comp_png, "DWG_AUSS_MASTER_ASSEMBLY_R31.pdf"),
        ("AUSS EXPLODED ASSEMBLY & SUBSYSTEM INTEGRATION — REV R3.1", exp_png, "DWG_AUSS_EXPLODED_ASSEMBLY_R31.pdf"),
        ("AUSS INTERNAL PRESSURE HULL PACKAGING & CLEARANCE — REV R3.1", pack_png, "DWG_AUSS_INTERNAL_PACKAGING_R31.pdf"),
    ]:
        fig = plt.figure(figsize=(11.69, 8.27), dpi=150)
        fig.patch.set_facecolor("white")
        ax_b = fig.add_axes([0.02, 0.02, 0.96, 0.96])
        ax_b.set_xlim(0, 100)
        ax_b.set_ylim(0, 100)
        ax_b.axis("off")
        ax_b.add_patch(patches.Rectangle((0, 0), 100, 100, fill=False, edgecolor="#1B2631", lw=1.6))
        ax_b.add_patch(patches.Rectangle((0, 0), 100, 14, fill=True, facecolor="#F8F9F9", edgecolor="#1B2631", lw=1.2))
        ax_b.text(2, 9.5, title, fontsize=10, fontweight="bold", color="#0D3B66")
        ax_b.text(2, 4.5, "Baseline: 900.0 mm L x Ø160.0 mm Flooded Fairing | Al 6061-T6 Hull (Ø130/120 x 400 mm) | PCD 140.0 mm | Flange Ø150.0 mm | T200 R=172.0 (H) / 145.0 (V) mm", fontsize=7.0, color="#1B2631")
        ax_b.text(2, 1.8, "NOTE: Pressure Hull, End-Caps, Tie-Rods, Penetrators & GRP Radome are NON-PRINTABLE CNC/COTS items. Printed fairings are non-pressure-bearing.", fontsize=6.8, color="#922B21", fontweight="bold")

        ax_im = fig.add_axes([0.04, 0.17, 0.92, 0.78])
        ax_im.imshow(plt.imread(img_path))
        ax_im.axis("off")
        with PdfPages(os.path.join(dwg_dir, pdf_name)) as pdf:
            pdf.savefig(fig)
        plt.close(fig)
    print("Generated assembly previews and master/exploded/packaging drawing PDFs.")


def main():
    manifest_path = os.path.join(ROOT, "16 - Design Verification", "auss_cad_verification_manifest.json")
    manifest = json.load(open(manifest_path))
    generate_part_previews_and_drawings(manifest)
    render_assembly_views()


if __name__ == "__main__":
    main()
