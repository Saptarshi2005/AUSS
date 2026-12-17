import sys, os, importlib, time, json
sys.path.insert(0, '/home/claude/cad/tools')
import pcbnew
from pcbgen import *
from fpbox import crt_bbox
import common_rules as CR
from route import Router, LAYERS
from shapely.geometry import Polygon, Point

def check_placement(b, size, origin=(100, 100)):
    boxes = []
    issues = []
    for fp in b.GetFootprints():
        x0, y0, x1, y1 = crt_bbox(fp)
        boxes.append((fp.GetReference(), x0 - origin[0], y0 - origin[1], x1 - origin[0], y1 - origin[1]))
    for i, a in enumerate(boxes):
        if a[1] < -0.01 or a[2] < -0.01 or a[3] > size[0] + 0.01 or a[4] > size[1] + 0.01:
            if not a[0].startswith('J'): issues.append(('OUT', a))
        for bb in boxes[i + 1:]:
            if a[1] < bb[3] and bb[1] < a[3] and a[2] < bb[4] and bb[2] < a[4]:
                ov = (min(a[3], bb[3]) - max(a[1], bb[1])) * (min(a[4], bb[4]) - max(a[2], bb[2]))
                if ov > 0.01: issues.append(('OVL', a[0], bb[0], round(ov, 2)))
    return issues, boxes

def run(layout_mod, projdir, route=True, only_place=False):
    L = sys.modules.get(layout_mod) or importlib.import_module(layout_mod)
    pro = os.path.join(projdir, L.NAME + '.kicad_pro')
    write_project_rules(pro, CR.CLASSES, L.PATTERNS, CR.RULES)
    b, comps, nets, netobj = build_board(projdir, L.NAME, L.TITLE, 'A', L.OZ, L.SIZE, L.P)
    issues, boxes = check_placement(b, L.SIZE)
    print("placement issues:", len(issues))
    for i in issues: print("  ", i)
    if only_place:
        pcbnew.SaveBoard(os.path.join(projdir, L.NAME + '.kicad_pcb'), b); return b
    W, H = L.SIZE
    # GND planes
    inset = 0.3
    full = [(inset, inset), (W - inset, inset), (W - inset, H - inset), (inset, H - inset)]
    for lay in (pcbnew.In1_Cu, pcbnew.In2_Cu):
        add_zone(b, netobj, 'GND', lay, full, prio=0, name='GND_plane', connect='tht')
    add_zone(b, netobj, 'GND', pcbnew.B_Cu, full, prio=0, name='GND_bottom', connect='tht')
    add_zone(b, netobj, 'GND', pcbnew.F_Cu, full, prio=0, name='GND_top', connect='tht')
    zpolys = []
    for net, pts in getattr(L, 'ZONES', []):
        add_zone(b, netobj, net, pcbnew.F_Cu, pts, prio=2, connect='full', name='PWR_' + net.strip('+'), minw=0.3)
        zpolys.append((netobj[net].GetNetCode(), Polygon(pts)))
    for args in getattr(L, 'TEXTS', []):
        add_text(b, *args)
    if not route:
        pcbnew.SaveBoard(os.path.join(projdir, L.NAME + '.kicad_pcb'), b); return b
    t0 = time.time()
    import numpy as np
    R = Router(b, res=0.025)
    hi = [ni.GetNetCode() for nn, ni in netobj.items() if ni.GetNetClassName() not in ('Default',)]
    R.hi_codes = np.array(hi, np.int32); R.hi_clr = 0.2
    print("router grid", R.nx, R.ny, "%.1fs" % (time.time() - t0))
    ox, oy = 100, 100
    import numpy as np
    from PIL import Image, ImageDraw
    # penalty raster for power-zone regions
    zmask = {}
    for code, poly in zpolys:
        im = Image.new('L', (R.nx, R.ny), 0); d = ImageDraw.Draw(im)
        d.polygon([((x + ox - R.X0) / R.res, (y + oy - R.Y0) / R.res) for x, y in poly.exterior.coords], fill=1)
        zmask[code] = np.array(im, bool)
    def pen_fn(pen, win, net):
        x0, y0, x1, y1 = win
        for code, m in zmask.items():
            if code != net: pen[0][m[y0:y1, x0:x1]] = 8
    gnd = netobj['GND'].GetNetCode()
    done, failed = R.fanout(gnd)
    print("GND fanout", done, "failed", failed)
    # net order
    order = []
    cls = {c['name']: c for c in CR.CLASSES}
    for nn, ni in netobj.items():
        if nn == 'GND' or nn.startswith('unconnected'): continue
        nc = ni.GetNetClassName() if hasattr(ni, 'GetNetClassName') else 'Default'
        c = cls.get(nc, cls['Default'])
        pads = [p for p in R.pads if p['net'] == ni.GetNetCode()]
        if len(pads) < 2: continue
        xs = [p['pos'][0] for p in pads]; ys = [p['pos'][1] for p in pads]
        hp = (max(xs) - min(xs)) + (max(ys) - min(ys))
        PR = getattr(L, 'PRIORITY', [])
        pri = next((i for i, x in enumerate(PR) if nn.endswith(x)), len(PR))
        order.append((0 if c['w'] >= 0.5 else 1, pri, hp, nn, c))
    order.sort()
    fails = []
    for _, _p, hp, nn, c in order:
        ok, nf = R.route_net(netobj[nn].GetNetCode(), c['w'], c['clr'], c['via'], c['drill'], pen_fn=pen_fn)
        if not ok: fails.append((nn, nf))
    print("route fails:", fails, "%.1fs" % (time.time() - t0))
    for l in R.log: print("  ", l)
    def avoid(x, y):
        p = Point(x - ox, y - oy)
        return any(poly.buffer(0.8).contains(p) for _, poly in zpolys)
    ns = R.stitch(gnd, pitch=6.0, avoid=avoid)
    print("stitch vias", ns)
    hidden = place_refs(b, L.SIZE)
    print("hidden refs", len(hidden), hidden)
    fill_zones(b)
    out = os.path.join(projdir, L.NAME + '.kicad_pcb')
    pcbnew.SaveBoard(out, b)
    return b, fails

def drc(projdir, name):
    b = pcbnew.LoadBoard(os.path.join(projdir, name + '.kicad_pcb'))
    rpt = os.path.join(projdir, 'DRC_' + name + '.rpt')
    pcbnew.WriteDRCReport(b, rpt, pcbnew.EDA_UNITS_MILLIMETRES, True)
    return rpt

if __name__ == '__main__':
    mod, proj = sys.argv[1], sys.argv[2]
    mode = sys.argv[3] if len(sys.argv) > 3 else 'full'
    if mode != 'full':
        run(mod, proj, route=(mode == 'full'), only_place=(mode == 'place'))
    else:
        L = importlib.import_module(mod)
        extra = list(getattr(L, 'PRIORITY', []))
        for attempt in range(4):
            L.PRIORITY = extra
            b, fails = run(mod, proj)
            if not fails: break
            for nn, _ in fails:
                short = nn.split('/')[-1]
                if short in extra: extra.remove(short)
                extra.insert(0, short)
            print("retry with priority", extra)
        json.dump({'priority': extra, 'fails': fails}, open(os.path.join(proj, 'route_log.json'), 'w'))
