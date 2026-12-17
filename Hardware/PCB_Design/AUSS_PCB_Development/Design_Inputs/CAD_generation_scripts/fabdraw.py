"""Fabrication drawing (PDF) generated from the routed board: outline + dimensions, hole table, stack-up, notes."""
import sys, os, re, collections
import pcbnew
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from matplotlib.backends.backend_pdf import PdfPages
def fab_drawing(pcbfile, out_pdf, title, oz, notes_extra=()):
    b = pcbnew.LoadBoard(pcbfile)
    eb = b.GetBoardEdgesBoundingBox()
    X0, Y0 = eb.GetX() / 1e6 + 0.05, eb.GetY() / 1e6 + 0.05
    W, H = eb.GetWidth() / 1e6 - 0.1, eb.GetHeight() / 1e6 - 0.1
    holes = collections.Counter(); npth = []
    for fp in b.GetFootprints():
        for p in fp.Pads():
            d = p.GetDrillSize()
            if d.x <= 0: continue
            kind = 'NPTH' if p.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH else 'PTH'
            key = (kind, round(d.x / 1e6, 2), round(d.y / 1e6, 2))
            holes[key] += 1
            if kind == 'NPTH': npth.append((p.GetPosition().x / 1e6 - X0, p.GetPosition().y / 1e6 - Y0, d.x / 1e6))
    for t in b.GetTracks():
        if t.GetClass() == 'PCB_VIA':
            holes[('PTH (via)', round(t.GetDrillValue() / 1e6, 2), round(t.GetDrillValue() / 1e6, 2))] += 1
    fig = plt.figure(figsize=(16.54, 11.69))  # A3 landscape
    ax = fig.add_axes([0.04, 0.12, 0.52, 0.80]); ax.set_aspect('equal'); ax.axis('off')
    # outline from Edge.Cuts shapes
    for d in b.GetDrawings():
        if d.GetLayer() != pcbnew.Edge_Cuts: continue
        if d.GetShape() == pcbnew.SHAPE_T_SEGMENT:
            ax.plot([d.GetStart().x / 1e6 - X0, d.GetEnd().x / 1e6 - X0], [H - (d.GetStart().y / 1e6 - Y0), H - (d.GetEnd().y / 1e6 - Y0)], 'k-', lw=1.5)
        elif d.GetShape() == pcbnew.SHAPE_T_ARC:
            import numpy as np
            c = d.GetCenter(); r = d.GetRadius() / 1e6
            a0 = d.GetArcAngleStart().AsDegrees(); a1 = a0 + d.GetArcAngle().AsDegrees()
            th = np.radians(np.linspace(a0, a1, 20))
            ax.plot(c.x / 1e6 - X0 + r * np.cos(th), H - (c.y / 1e6 - Y0 + r * np.sin(th)), 'k-', lw=1.5)
    for x, y, dd in npth:
        ax.add_patch(Circle((x, H - y), dd / 2, fill=False, lw=1.0, color='k'))
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetDrillSize().x > 0 and p.GetAttribute() != pcbnew.PAD_ATTRIB_NPTH:
                ax.add_patch(Circle((p.GetPosition().x / 1e6 - X0, H - (p.GetPosition().y / 1e6 - Y0)), p.GetDrillSize().x / 2e6, fill=True, color='0.55', lw=0))
    # dimensions
    def dim(x1, y1, x2, y2, txt, off, vert=False):
        if not vert:
            ax.annotate('', xy=(x1, y1 - off), xytext=(x2, y2 - off), arrowprops=dict(arrowstyle='<->', lw=0.8))
            ax.text((x1 + x2) / 2, y1 - off - 1.8, txt, ha='center', va='top', fontsize=10)
            ax.plot([x1, x1], [y1, y1 - off - 1], 'k-', lw=0.4); ax.plot([x2, x2], [y2, y2 - off - 1], 'k-', lw=0.4)
        else:
            ax.annotate('', xy=(x1 - off, y1), xytext=(x2 - off, y2), arrowprops=dict(arrowstyle='<->', lw=0.8))
            ax.text(x1 - off - 1.8, (y1 + y2) / 2, txt, ha='right', va='center', fontsize=10, rotation=90)
            ax.plot([x1, x1 - off - 1], [y1, y1], 'k-', lw=0.4); ax.plot([x2, x2 - off - 1], [y2, y2], 'k-', lw=0.4)
    dim(0, 0, W, 0, '%.2f mm' % W, 6)
    dim(0, 0, 0, H, '%.2f mm' % H, 6, vert=True)
    # hole position dims for mounting holes
    mh = sorted(set((round(x, 2), round(y, 2)) for x, y, dd in npth if dd > 3.0))
    for x, y in mh:
        ax.text(x + 3.5, H - y, '(%.1f, %.1f)' % (x, H - y), fontsize=8, va='center')
    ax.plot(0, 0, 'r+', ms=14, mew=1.5); ax.text(1.0, 1.0, 'ORIGIN (0,0)\nGerber/drill/pos', color='r', fontsize=8)
    ax.set_xlim(-14, W + 4); ax.set_ylim(-14, H + 4)
    fig.text(0.04, 0.95, title + ' - FABRICATION DRAWING', fontsize=16, weight='bold')
    fig.text(0.04, 0.925, 'PROTOTYPE - ENGINEERING REVIEW REQUIRED - NOT RELEASED FOR FABRICATION. Generated from the routed KiCad 7.0.11 board; view from top; dimensions in mm.', fontsize=10, color='firebrick')
    # tables
    y = 0.88
    def line(t, dy=0.018, **kw):
        nonlocal y; fig.text(0.60, y, t, fontsize=kw.get('fs', 10), weight=kw.get('w', 'normal'), family=kw.get('fam', 'sans-serif')); y -= dy
    line('STACK-UP (nominal, 1.6 mm, fabricator to confirm - D-20)', w='bold')
    oc = 0.035 * oz
    pp = 0.2104 if oz == 1 else 0.2
    core = 1.6 - 2 * oc - 0.07 - 2 * pp
    for t in ['L1 F.Cu   %d oz (%.3f mm)  components, signals, power pours' % (oz, oc), '   prepreg %.3f mm FR-4' % pp,
              'L2 In1.Cu 1 oz (0.035 mm)  solid GND plane', '   core    %.3f mm FR-4' % core, 'L3 In2.Cu 1 oz (0.035 mm)  solid GND plane',
              '   prepreg %.3f mm FR-4' % pp, 'L4 B.Cu   %d oz (%.3f mm)  GND pour, secondary routing' % (oz, oc)]:
        line(t, fam='monospace', fs=9)
    y -= 0.01
    line('DRILL TABLE (from board data; finished hole sizes)', w='bold')
    line('%-12s %10s %8s' % ('Type', 'Size (mm)', 'Qty'), fam='monospace', fs=9)
    for (k, dx, dy), n in sorted(holes.items(), key=lambda t: (t[0][0], t[0][1])):
        sz = '%.2f' % dx if dx == dy else '%.2fx%.2f' % (dx, dy)
        line('%-12s %10s %8d' % (k, sz, n), fam='monospace', fs=9)
    y -= 0.01
    line('FABRICATION NOTES', w='bold')
    notes = ['1. Material FR-4, Tg >= 150 C, 4 layers, finished thickness 1.6 mm +/-10 %.',
             '2. Copper: outer %d oz finished, inner 1 oz. Min track/space 0.20/0.15 mm; min via 0.6/0.3 mm.' % oz,
             ('3. 0.20 mm thermal-via drills in exposed pads: confirm capability; plug/tent (IPC-4761 VI/VII).' if any(k[1] == 0.2 for k in holes) else '3. No drills below 0.30 mm on this board.'),
             '4. Surface finish ENIG. Solder mask green both sides, legend white top.',
             '5. Board outline per Edge_Cuts Gerber; corner radius 2.0 mm; tolerance +/-0.15 mm.',
             '6. NPTH: M3 mounting holes 3.2 mm and connector pegs per drill file (NPTH file separate).',
             '7. No controlled impedance required (no USB/Ethernet routed).',
             '8. Electrical test to IPC-D-356 netlist supplied. IPC-6012 Class 2.',
             '9. Gerber X2, Excellon (mm, decimal); all files share the same origin (lower-left board corner).']
    notes += list(notes_extra)
    for t in notes:
        line(t, fs=9)
    pdf = PdfPages(out_pdf); pdf.savefig(fig); pdf.close()
    fig.savefig(out_pdf.replace('.pdf', '.png'), dpi=80)
    plt.close(fig)
    return holes
if __name__ == '__main__':
    fab_drawing(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]))
