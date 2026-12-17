"""Net-coloured copper view of one layer (filled zones + tracks + pads) for engineering review."""
import sys, pcbnew
from PIL import Image, ImageDraw, ImageFont
def render(pcbfile, layer_name, out, highlight, scale=12, title=None):
    b = pcbnew.LoadBoard(pcbfile)
    L = b.GetLayerID(layer_name)
    bb = b.GetBoardEdgesBoundingBox()
    X0, Y0 = bb.GetX() / 1e6, bb.GetY() / 1e6
    W, H = bb.GetWidth() / 1e6, bb.GetHeight() / 1e6
    im = Image.new('RGB', (int(W * scale) + 1, int(H * scale) + 1 + (30 if title else 0)), 'white')
    d = ImageDraw.Draw(im)
    oy = 30 if title else 0
    def P(x, y): return ((x / 1e6 - X0) * scale, (y / 1e6 - Y0) * scale + oy)
    def col(net):
        if net in highlight: return highlight[net]
        if net == 'GND': return (205, 205, 205)
        return (120, 120, 120)
    def poly(ps, c):
        for i in range(ps.OutlineCount()):
            o = ps.Outline(i)
            d.polygon([P(o.CPoint(j).x, o.CPoint(j).y) for j in range(o.PointCount())], fill=c)
            for h in range(ps.HoleCount(i)):
                ho = ps.Hole(i, h)
                d.polygon([P(ho.CPoint(j).x, ho.CPoint(j).y) for j in range(ho.PointCount())], fill='white')
    for z in sorted(b.Zones(), key=lambda z: z.GetAssignedPriority()):
        if not z.IsOnLayer(L): continue
        poly(z.GetFilledPolysList(L), col(z.GetNetname()))
    for t in b.GetTracks():
        if t.GetClass() == 'PCB_VIA':
            p = P(t.GetPosition().x, t.GetPosition().y); r = t.GetWidth() / 2e6 * scale
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col(t.GetNetname()), outline='black')
        elif t.GetLayer() == L:
            d.line([P(t.GetStart().x, t.GetStart().y), P(t.GetEnd().x, t.GetEnd().y)], fill=col(t.GetNetname()), width=max(1, int(t.GetWidth() / 1e6 * scale)))
    for fp in b.GetFootprints():
        for pad in fp.Pads():
            if not pad.IsOnLayer(L): continue
            ps = pcbnew.SHAPE_POLY_SET(); pad.TransformShapeToPolygon(ps, L, 0, pcbnew.FromMM(0.01))
            c = col(pad.GetNetname()); c = tuple(max(0, v - 40) for v in c)
            poly(ps, c)
    # outline
    for dr in b.GetDrawings():
        if dr.GetLayer() == pcbnew.Edge_Cuts and dr.GetShape() == pcbnew.SHAPE_T_SEGMENT:
            d.line([P(dr.GetStart().x, dr.GetStart().y), P(dr.GetEnd().x, dr.GetEnd().y)], fill='black', width=2)
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
    except Exception: f = None
    if title: d.text((6, 6), title, fill='black', font=f)
    y = oy + 6
    for n, c in highlight.items():
        d.rectangle([im.width - 190, y, im.width - 172, y + 14], fill=c); d.text((im.width - 166, y - 1), n, fill='black', font=f); y += 20
    im.save(out)
if __name__ == '__main__':
    pass
