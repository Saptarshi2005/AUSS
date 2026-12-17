"""Scripted grid router for KiCad 7 boards (pcbnew API). Two routing layers (F.Cu, B.Cu), vias, GND fan-out.
Result is checked independently by KiCad DRC; nothing here is trusted as verification."""
import ctypes, math, time
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt
import pcbnew
FM = pcbnew.FromMM
LIBA = ctypes.CDLL('/home/claude/cad/tools/router/libastar.so')
LIBA.astar.restype = ctypes.c_int
NONET = 2_000_000
LAYERS = [pcbnew.F_Cu, pcbnew.B_Cu]

class Router:
    def __init__(s, b, res=0.05, edge_clr=0.5, hole_clr=0.25, margin=None, netcls=None, default_clr=0.2):
        s.b = b; s.res = res; s.edge_clr = edge_clr; s.hole_clr = hole_clr
        s.margin = margin if margin is not None else res * 0.8
        bb = b.GetBoardEdgesBoundingBox()
        s.X0 = bb.GetX() / 1e6 - 1; s.Y0 = bb.GetY() / 1e6 - 1
        s.nx = int(math.ceil((bb.GetWidth() / 1e6 + 2) / res)) + 1
        s.ny = int(math.ceil((bb.GetHeight() / 1e6 + 2) / res)) + 1
        s.lab = [np.zeros((s.ny, s.nx), np.int32) for _ in LAYERS]
        s.netcls = netcls or {}
        s.hi_codes = np.array([0], np.int32); s.hi_clr = 0.2
        s.log = []
        s._inside()
        s.holes = np.zeros((s.ny, s.nx), bool)
        s.pads = []
        s._raster_all()
    # ---- coordinate helpers
    def g(s, x, y): return int(round((x - s.X0) / s.res)), int(round((y - s.Y0) / s.res))
    def w(s, gx, gy): return s.X0 + gx * s.res, s.Y0 + gy * s.res
    def _inside(s):
        ps = pcbnew.SHAPE_POLY_SET(); s.b.GetBoardPolygonOutlines(ps)
        im = Image.new('L', (s.nx, s.ny), 0); d = ImageDraw.Draw(im)
        for i in range(ps.OutlineCount()):
            o = ps.Outline(i)
            pts = [((o.CPoint(j).x / 1e6 - s.X0) / s.res, (o.CPoint(j).y / 1e6 - s.Y0) / s.res) for j in range(o.PointCount())]
            d.polygon(pts, fill=1)
        inside = np.array(im, bool)
        s.edge_dist = distance_transform_edt(inside) * s.res
    def _poly_cells(s, ps, img_draw, fill):
        for i in range(ps.OutlineCount()):
            o = ps.Outline(i)
            pts = [((o.CPoint(j).x / 1e6 - s.X0) / s.res, (o.CPoint(j).y / 1e6 - s.Y0) / s.res) for j in range(o.PointCount())]
            if len(pts) >= 3: img_draw.polygon(pts, fill=fill)
    def _raster_all(s):
        ims = [Image.new('I', (s.nx, s.ny), 0) for _ in LAYERS]
        drs = [ImageDraw.Draw(i) for i in ims]
        hole_im = Image.new('I', (s.nx, s.ny), 0); hd = ImageDraw.Draw(hole_im)
        for fp in s.b.GetFootprints():
            for pad in fp.Pads():
                code = pad.GetNetCode() or NONET
                info = dict(pad=pad, net=pad.GetNetCode(), ref=fp.GetReference(), num=pad.GetNumber(), cells={},
                            tht=pad.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH,), pos=(pad.GetPosition().x / 1e6, pad.GetPosition().y / 1e6))
                for li, L in enumerate(LAYERS):
                    if not pad.IsOnLayer(L): continue
                    ps = pcbnew.SHAPE_POLY_SET()
                    pad.TransformShapeToPolygon(ps, L, 0, FM(0.005))
                    s._poly_cells(ps, drs[li], code)
                    # own cells
                    bb = ps.BBox(); x0, y0 = s.g(bb.GetX() / 1e6, bb.GetY() / 1e6); x1, y1 = s.g(bb.GetRight() / 1e6, bb.GetBottom() / 1e6)
                    x0 -= 1; y0 -= 1; x1 += 2; y1 += 2
                    loc = Image.new('L', (x1 - x0, y1 - y0), 0); ld = ImageDraw.Draw(loc)
                    for i in range(ps.OutlineCount()):
                        o = ps.Outline(i)
                        pts = [((o.CPoint(j).x / 1e6 - s.X0) / s.res - x0, (o.CPoint(j).y / 1e6 - s.Y0) / s.res - y0) for j in range(o.PointCount())]
                        if len(pts) >= 3: ld.polygon(pts, fill=1)
                    a = np.argwhere(np.array(loc, bool))
                    info['cells'][li] = (a[:, 0] + y0, a[:, 1] + x0)
                if pad.HasHole():
                    r = max(pad.GetDrillSize().x, pad.GetDrillSize().y) / 2e6
                    cx, cy = (pad.GetPosition().x / 1e6 - s.X0) / s.res, (pad.GetPosition().y / 1e6 - s.Y0) / s.res
                    rr = r / s.res
                    hd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(pad.GetNetCode() or NONET))
                    if pad.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH:
                        rr2 = (r + s.hole_clr) / s.res
                        for d in drs: d.ellipse([cx - rr2, cy - rr2, cx + rr2, cy + rr2], fill=NONET)
                s.pads.append(info)
        for t in s.b.GetTracks():
            s._raster_item(t, drs)
        for li in range(len(LAYERS)): s.lab[li] = np.array(ims[li], np.int32)
        s.holes = np.array(hole_im, np.int32)
        for t in s.b.GetTracks():
            if t.GetClass() == 'PCB_VIA':
                s._hole(t.GetPosition().x / 1e6, t.GetPosition().y / 1e6, t.GetDrillValue() / 2e6, t.GetNetCode() or NONET)
        s.hole_dist = 0
    def _raster_item(s, t, drs=None, labs=None):
        code = t.GetNetCode() or NONET
        if t.GetClass() == 'PCB_VIA':
            x, y = t.GetPosition().x / 1e6, t.GetPosition().y / 1e6; r = t.GetWidth() / 2e6
            for li in range(len(LAYERS)): s._circle(li, x, y, r, code, drs)
            return
        L = t.GetLayer()
        if L not in LAYERS: return
        li = LAYERS.index(L)
        s._seg(li, t.GetStart().x / 1e6, t.GetStart().y / 1e6, t.GetEnd().x / 1e6, t.GetEnd().y / 1e6, t.GetWidth() / 1e6, code, drs)
    def _circle(s, li, x, y, r, code, drs=None):
        cx, cy = (x - s.X0) / s.res, (y - s.Y0) / s.res; rr = r / s.res
        if drs: drs[li].ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=code); return
        x0, x1 = int(cx - rr) - 1, int(cx + rr) + 2; y0, y1 = int(cy - rr) - 1, int(cy + rr) + 2
        yy, xx = np.mgrid[y0:y1, x0:x1]
        m = (xx - cx) ** 2 + (yy - cy) ** 2 <= rr ** 2
        sub = s.lab[li][y0:y1, x0:x1]; sub[m] = code
    def _seg(s, li, x1, y1, x2, y2, w, code, drs=None):
        p1 = ((x1 - s.X0) / s.res, (y1 - s.Y0) / s.res); p2 = ((x2 - s.X0) / s.res, (y2 - s.Y0) / s.res); rr = w / 2 / s.res
        if drs:
            drs[li].line([p1, p2], fill=code, width=max(1, int(round(w / s.res))))
            for p in (p1, p2): drs[li].ellipse([p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr], fill=code)
            return
        x0 = int(min(p1[0], p2[0]) - rr) - 1; x1_ = int(max(p1[0], p2[0]) + rr) + 2
        y0 = int(min(p1[1], p2[1]) - rr) - 1; y1_ = int(max(p1[1], p2[1]) + rr) + 2
        yy, xx = np.mgrid[y0:y1_, x0:x1_]
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]; L2 = dx * dx + dy * dy
        if L2 == 0: t = np.zeros_like(xx, float)
        else: t = np.clip(((xx - p1[0]) * dx + (yy - p1[1]) * dy) / L2, 0, 1)
        d2 = (xx - (p1[0] + t * dx)) ** 2 + (yy - (p1[1] + t * dy)) ** 2
        m = d2 <= rr * rr
        sub = s.lab[li][y0:y1_, x0:x1_]; sub[m] = code
    # ---- per-net free maps (window)
    def free_maps(s, net, w, clr, win, via_d, pen_polys=None):
        s._refresh_holes()
        x0, y0, x1, y1 = win
        hl = s.holes[y0:y1, x0:x1]
        hd_other = distance_transform_edt(~((hl != 0) & (hl != net))) * s.res
        hd_all = distance_transform_edt(~(hl != 0)) * s.res
        frees = []; dists = []
        hi = s.hi_codes
        for li in range(len(LAYERS)):
            lab = s.lab[li][y0:y1, x0:x1]
            other = (lab != 0) & (lab != net)
            oh = other & np.isin(lab, hi)
            d = distance_transform_edt(~other) * s.res
            dh = distance_transform_edt(~oh) * s.res if oh.any() else np.full(lab.shape, 1e9)
            dists.append(np.minimum(d + (s.hi_clr - clr if s.hi_clr > clr else 0) * 0, d))
            dists[-1] = np.minimum(d, dh - max(0.0, s.hi_clr - clr))
            f = (dists[-1] >= clr + w / 2 + s.margin) & (s.edge_dist[y0:y1, x0:x1] >= s.edge_clr + w / 2 + s.margin) & (hd_other >= s.hole_clr + w / 2 + s.margin)
            frees.append(f)
        vr = via_d / 2
        viaok = np.ones_like(frees[0])
        for li in range(len(LAYERS)):
            viaok &= (dists[li] >= clr + vr + s.margin)
        viaok &= (s.edge_dist[y0:y1, x0:x1] >= s.edge_clr + vr + s.margin) & (hd_all >= 0.25 + 0.15 + vr + s.margin) & (hd_other >= s.hole_clr + vr + s.margin)
        return frees, viaok
    def astar(s, frees, viaok, starts, target, win, via_cost, pen, allow_via=True):
        x0, y0, x1, y1 = [int(v) for v in win]; nx, ny = x1 - x0, y1 - y0; nl = len(LAYERS)
        free = np.ascontiguousarray(np.stack(frees).astype(np.uint8))
        tgt = np.ascontiguousarray(target.astype(np.uint8))
        tg = np.argwhere(target.any(axis=0))
        if len(tg) == 0 or len(starts) == 0: return None
        tby0, tbx0 = tg.min(0); tby1, tbx1 = tg.max(0)
        st = np.array(starts, np.int32)
        out = np.zeros(nx * ny * 2 + 10, np.int32); cost = ctypes.c_float(0)
        va = np.ascontiguousarray(viaok.astype(np.uint8))
        pn = np.ascontiguousarray(pen.astype(np.uint8))
        n = LIBA.astar(nx, ny, nl, free.ctypes.data_as(ctypes.c_void_p), tgt.ctypes.data_as(ctypes.c_void_p), va.ctypes.data_as(ctypes.c_void_p),
                       st.ctypes.data_as(ctypes.c_void_p), len(st), ctypes.c_float(via_cost), pn.ctypes.data_as(ctypes.c_void_p), int(allow_via),
                       0, 0, nx - 1, ny - 1, int(tbx0), int(tby0), int(tbx1), int(tby1), out.ctypes.data_as(ctypes.c_void_p), len(out), ctypes.byref(cost))
        if n <= 0: return None
        path = []
        for idx in out[:n][::-1]:
            l = idx // (nx * ny); r = idx % (nx * ny); yy = r // nx; xx = r % nx
            path.append((int(l), int(xx + x0), int(yy + y0)))
        return path
    def los(s, free, a, b, x0, y0):
        (xa, ya), (xb, yb) = a, b
        n = int(max(abs(xb - xa), abs(yb - ya)) * 2) + 1
        for i in range(n + 1):
            t = i / n
            xx = xa + (xb - xa) * t - x0; yy = ya + (yb - ya) * t - y0
            for cx in (math.floor(xx), math.ceil(xx)):
                for cy in (math.floor(yy), math.ceil(yy)):
                    if not free[cy, cx]: return False
        return True
    def simplify(s, run, free, x0, y0):
        pts = [(x, y) for _, x, y in run]
        if len(pts) <= 2: return pts
        out = [pts[0]]; i = 0
        while i < len(pts) - 1:
            j = len(pts) - 1
            while j > i + 1 and not s.los(free, pts[i], pts[j], x0, y0): j -= 1
            out.append(pts[j]); i = j
        return out

    # ---- board item creation
    def add_track(s, li, pts, w, net):
        items = []
        for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
            if (ax, ay) == (bx, by): continue
            t = pcbnew.PCB_TRACK(s.b)
            xa, ya = s.w(ax, ay); xb, yb = s.w(bx, by)
            t.SetStart(pcbnew.VECTOR2I(FM(xa), FM(ya))); t.SetEnd(pcbnew.VECTOR2I(FM(xb), FM(yb)))
            t.SetWidth(FM(w)); t.SetLayer(LAYERS[li]); t.SetNetCode(net)
            s.b.Add(t); items.append(t)
            s._seg(li, xa, ya, xb, yb, w, net)
        return items
    def add_via(s, gx, gy, d, drill, net):
        v = pcbnew.PCB_VIA(s.b)
        x, y = s.w(gx, gy)
        v.SetPosition(pcbnew.VECTOR2I(FM(x), FM(y))); v.SetWidth(FM(d)); v.SetDrill(FM(drill)); v.SetNetCode(net)
        v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
        s.b.Add(v)
        for li in range(len(LAYERS)): s._circle(li, x, y, d / 2, net)
        s._hole(x, y, drill / 2, net)
        return v
    def _hole(s, x, y, r, code):
        cx, cy = (x - s.X0) / s.res, (y - s.Y0) / s.res; hr = r / s.res
        x0, x1 = int(cx - hr) - 1, int(cx + hr) + 2; y0, y1 = int(cy - hr) - 1, int(cy + hr) + 2
        yy, xx = np.mgrid[y0:y1, x0:x1]; m = (xx - cx) ** 2 + (yy - cy) ** 2 <= hr * hr
        s.holes[y0:y1, x0:x1][m] = code
    def _refresh_holes(s):
        pass
    def window(s, cells_a, cells_b, pad=10.0):
        ys = np.concatenate([cells_a[0], cells_b[0]]); xs = np.concatenate([cells_a[1], cells_b[1]])
        p = int(pad / s.res)
        return (int(max(0, xs.min() - p)), int(max(0, ys.min() - p)), int(min(s.nx, xs.max() + p + 1)), int(min(s.ny, ys.max() + p + 1)))
    def commit_path(s, path, frees, win, w, via_d, via_drill, net):
        x0, y0 = win[0], win[1]
        runs = []; cur = [path[0]]
        for p in path[1:]:
            if p[0] != cur[-1][0]:
                runs.append(cur); cur = [p]
            else: cur.append(p)
        runs.append(cur)
        for k, run in enumerate(runs):
            li = run[0][0]
            pts = s.simplify(run, frees[li], x0, y0)
            if len(pts) >= 2: s.add_track(li, pts, w, net)
            if k < len(runs) - 1:
                _, gx, gy = run[-1]
                s.add_via(gx, gy, via_d, via_drill, net)
        return True

    def route_net(s, netcode, w, clr, via_d, via_drill, pen_fn=None, via_cost=30, bpen=2, max_pad=12.0, log=True):
        pads = [p for p in s.pads if p['net'] == netcode and p['cells']]
        if len(pads) < 2: return True, 0
        s._refresh_holes()
        # union-find by overlap
        par = list(range(len(pads)))
        def f(i):
            while par[i] != i: par[i] = par[par[i]]; i = par[i]
            return i
        def u(a, b): par[f(a)] = f(b)
        for i in range(len(pads)):
            for j in range(i + 1, len(pads)):
                if pads[i]['ref'] == pads[j]['ref'] and pads[i]['num'] == pads[j]['num']: u(i, j)
        # tree masks (full board bool per layer) built lazily from pad cells
        def pad_cells(p, li): return p['cells'].get(li)
        fails = 0
        while True:
            roots = {f(i) for i in range(len(pads))}
            if len(roots) == 1: break
            tree_root = f(0)
            tree = [i for i in range(len(pads)) if f(i) == tree_root]
            others = [i for i in range(len(pads)) if f(i) != tree_root]
            # nearest pad to tree
            tc = np.array([pads[i]['pos'] for i in tree]); best = None
            for i in others:
                d = np.min(np.hypot(tc[:, 0] - pads[i]['pos'][0], tc[:, 1] - pads[i]['pos'][1]))
                if best is None or d < best[0]: best = (d, i)
            src = best[1]
            ok = False
            for padw in (max_pad, 40.0, 400.0):
                # window covering src pad and nearest tree pads
                near = min(tree, key=lambda i: math.hypot(pads[i]['pos'][0] - pads[src]['pos'][0], pads[i]['pos'][1] - pads[src]['pos'][1]))
                ca = [np.concatenate([c[0] for c in pads[src]['cells'].values()]), np.concatenate([c[1] for c in pads[src]['cells'].values()])]
                cb = [np.concatenate([c[0] for c in pads[near]['cells'].values()]), np.concatenate([c[1] for c in pads[near]['cells'].values()])]
                win = s.window(ca, cb, padw)
                x0, y0, x1, y1 = win
                for ww in ([w, 0.5, 0.2] if w > 0.5 else ([w, 0.2] if w > 0.2 else [w])):
                    frees, viaok = s.free_maps(netcode, ww, clr, win, via_d)
                    nxw, nyw = x1 - x0, y1 - y0
                    # target: own-net copper of tree (pads in tree + any track copper of this net)
                    target = np.zeros((len(LAYERS), nyw, nxw), bool)
                    for li in range(len(LAYERS)):
                        own = s.lab[li][y0:y1, x0:x1] == netcode
                        # exclude pads not in tree
                        excl = np.zeros_like(own)
                        for i in others:
                            c = pads[i]['cells'].get(li)
                            if c is None: continue
                            m = (c[0] >= y0) & (c[0] < y1) & (c[1] >= x0) & (c[1] < x1)
                            excl[c[0][m] - y0, c[1][m] - x0] = True
                        target[li] = own & ~excl & frees[li]
                    starts = []
                    for li, c in pads[src]['cells'].items():
                        m = (c[0] >= y0) & (c[0] < y1) & (c[1] >= x0) & (c[1] < x1)
                        yy, xx = c[0][m] - y0, c[1][m] - x0
                        ok_ = frees[li][yy, xx]
                        if not ok_.any():
                            # allow pad centre even if marginal
                            continue
                        for a, bq in zip(yy[ok_], xx[ok_]): starts.append(li * nxw * nyw + a * nxw + bq)
                    if not starts or not target.any(): continue
                    pen = np.ones((len(LAYERS), nyw, nxw), np.uint8); pen[1] = bpen
                    if pen_fn: pen_fn(pen, win, netcode)
                    allow_via = True
                    path = s.astar(frees, viaok, starts, target, win, via_cost, pen, allow_via)
                    if path:
                        s.commit_path(path, frees, win, ww, via_d, via_drill, netcode)
                        # union pads touched by path end (target) - merge src into tree; also other pads crossed
                        u(src, tree_root)
                        pc = set((l, x, y) for l, x, y in path)
                        for i in others:
                            if f(i) == f(tree_root): continue
                            for li, c in pads[i]['cells'].items():
                                if any((li, int(xx_), int(yy_)) in pc for yy_, xx_ in zip(c[0][::7], c[1][::7])):
                                    u(i, tree_root); break
                        ok = True; break
                if ok: break
            if not ok:
                fails += 1
                s.log.append(("FAIL", s.b.FindNet(netcode).GetNetname() if hasattr(s.b,'FindNet') else netcode, pads[src]['ref'], pads[src]['num']))
                u(src, tree_root)  # give up on this pad, continue with others
        return fails == 0, fails

    def fanout(s, netcode, via_d=0.6, via_drill=0.3, clr=0.2, w=0.3, radius=3.0, skip_refs=()):
        s._refresh_holes()
        done = 0; failed = []
        s._unfanned = [q for q in s.pads if q['net'] == netcode and not q['tht'] and 0 in q['cells']
                       and not any(t['ref'] == q['ref'] and t['tht'] and t['num'] == q['num'] for t in s.pads)]
        for p in s.pads:
            if p['net'] != netcode or p['tht'] or 0 not in p['cells']: continue
            if p['ref'] in skip_refs: continue
            fp = p['pad'].GetParent()
            # skip SMD pads that share the footprint with THT pads of the same net overlapping (thermal-via EPs)
            if any(q['ref'] == p['ref'] and q['tht'] and q['net'] == netcode and q['num'] == p['num'] for q in s.pads): continue
            c = p['cells'][0]
            win = s.window(c, c, radius + 1.0); x0, y0, x1, y1 = win
            res_ = None
            for (w_, clr_) in ((w, clr), (0.2, 0.15)):
                res_ = s._fanout_one(p, netcode, win, w_, clr_, via_d, via_drill, radius)
                if res_: break
            if res_:
                done += 1
                if p in s._unfanned: s._unfanned.remove(p)
            else: failed.append((p['ref'], p['num']))
        return done, failed
    def _fanout_one(s, p, netcode, win, w, clr, via_d, via_drill, radius):
            x0, y0, x1, y1 = win
            c = p['cells'][0]
            frees, viaok = s.free_maps(netcode, w, clr, win, via_d)
            nxw, nyw = x1 - x0, y1 - y0
            # target: via-able cells within radius, on F layer, not inside any pad copper of this net (avoid via-in-pad)
            target = np.zeros((len(LAYERS), nyw, nxw), bool)
            own = s.lab[0][y0:y1, x0:x1] == netcode
            target[0] = viaok & frees[0] & ~own
            # or join nearby same-net copper (e.g. an exposed pad with thermal vias), excluding this pad
            mine = np.zeros_like(own)
            c0 = p['cells'][0]; mm_ = (c0[0] >= y0) & (c0[0] < y1) & (c0[1] >= x0) & (c0[1] < x1)
            mine[c0[0][mm_] - y0, c0[1][mm_] - x0] = True
            for q in s._unfanned:
                cq = q['cells'][0]; mq = (cq[0] >= y0) & (cq[0] < y1) & (cq[1] >= x0) & (cq[1] < x1)
                if mq.any(): mine[cq[0][mq] - y0, cq[1][mq] - x0] = True
            joinable = own & ~mine & frees[0]
            target[0] |= joinable
            yy, xx = np.mgrid[0:nyw, 0:nxw]
            cx, cy = s.g(*p['pos']); cx -= x0; cy -= y0
            target[0] &= ((xx - cx) ** 2 + (yy - cy) ** 2) * s.res ** 2 <= radius ** 2
            m = (c[0] >= y0) & (c[0] < y1) & (c[1] >= x0) & (c[1] < x1)
            sy, sx = c[0][m] - y0, c[1][m] - x0
            okm = frees[0][sy, sx]
            starts = [a * nxw + bq for a, bq in zip(sy[okm], sx[okm])]
            if not starts or not target.any(): return False
            pen = np.ones((len(LAYERS), nyw, nxw), np.uint8)
            frees2 = [frees[0], np.zeros_like(frees[1])]
            path = s.astar(frees2, viaok, starts, target, win, 30, pen, allow_via=False)
            if not path: return False
            pts = s.simplify(path, frees[0], x0, y0)
            if len(pts) >= 2: s.add_track(0, pts, w, netcode)
            _, gx, gy = path[-1]
            if not joinable[gy - y0, gx - x0]:
                s.add_via(gx, gy, via_d, via_drill, netcode)
            return True

    def stitch(s, netcode, pitch=5.0, via_d=0.6, via_drill=0.3, clr=0.25, avoid=None):
        s._refresh_holes()
        win = (0, 0, s.nx, s.ny)
        frees, viaok = s.free_maps(netcode, 0.3, clr, win, via_d)
        n = 0
        step = int(pitch / s.res)
        for gy in range(step // 2, s.ny, step):
            for gx in range(step // 2, s.nx, step):
                if not viaok[gy, gx]: continue
                if s.edge_dist[gy, gx] < 1.5: continue
                x, y = s.w(gx, gy)
                if avoid and avoid(x, y): continue
                s.add_via(gx, gy, via_d, via_drill, netcode); n += 1
        return n
