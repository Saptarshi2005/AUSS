import os, uuid, copy, json, math, re, shutil
from sexp import Sym as S, dump, parse, find, find1
from libsym import flat_symbol, pins as sympins
from customs import customs
import sys
sys.path.insert(0, '/home/claude/cad/design')
from parts import P
NS = uuid.UUID('6f1c2c8e-5a7b-4f7e-9d7e-0a55a0c0ffee')
def U(*a): return str(uuid.uuid5(NS, "/".join(str(x) for x in a)))
LIB = "AUSS_Lib"
G = 1.27
def snap(v, g=G): return round(v / g) * g
CUSTOM = customs()

class Comp:
    def __init__(s, ref, key, nets, sheet, value=None, dnp=False, rot=None, note=None, status=None, fields=None):
        s.ref, s.key, s.nets, s.sheet, s.dnp, s.rot, s.note = ref, key, {str(k): v for k, v in nets.items()}, sheet, dnp, rot, note
        p = P[key]; s.part = p
        s.value = value or p['value']; s.status = status; s.fields = fields or {}

class Board:
    def __init__(s, name, title, rev, sheets, company="JIS College of Engineering - AUSS project", status="PROTOTYPE - ENGINEERING REVIEW REQUIRED"):
        s.name, s.title, s.rev, s.sheets, s.company, s.status = name, title, rev, sheets, company, status
        s.comps = []; s.notes = {k: [] for k, _, _ in sheets}; s.root_notes = []
    def add(s, *a, **k):
        c = Comp(*a, **k); s.comps.append(c); return c

def sym_for(part):
    lib, name = part['sym']
    if lib == 'AUSS': return name, copy.deepcopy(CUSTOM[name])
    return name, flat_symbol(lib, name)

def set_prop(sym, key, val):
    for x in sym:
        if isinstance(x, list) and x and x[0] == 'property' and x[1] == key:
            x[2] = val; return
def fpname(fp): return fp.split(':')[1]

def build_library(board, outdir):
    """Write AUSS_Lib.kicad_sym and AUSS_Lib.pretty with all used symbols/footprints."""
    syms = {}; fps = set()
    for c in board.comps:
        name, sym = sym_for(c.part)
        set_prop(sym, 'Footprint', LIB + ':' + fpname(c.part['fp']))
        syms[name] = sym; fps.add(c.part['fp'])
    for pn in ['GND', 'PWR_FLAG']:
        syms[pn] = flat_symbol('power', pn)
    os.makedirs(outdir, exist_ok=True)
    lib = [S('kicad_symbol_lib'), [S('version'), 20220914], [S('generator'), S('auss_schgen')]] + [syms[k] for k in sorted(syms)]
    open(os.path.join(outdir, LIB + '.kicad_sym'), 'w').write(dump(lib) + "\n")
    pd = os.path.join(outdir, LIB + '.pretty'); os.makedirs(pd, exist_ok=True)
    for fp in sorted(fps):
        l, n = fp.split(':')
        src = os.path.join('/usr/share/kicad/footprints', l + '.pretty', n + '.kicad_mod')
        if l == 'AUSS_Lib': src = os.path.join('/home/claude/cad/lib/AUSS_Lib.pretty', n + '.kicad_mod')
        shutil.copy(src, os.path.join(pd, n + '.kicad_mod'))
    return syms

# ---------- geometry ----------
def xform(px, py, rot):
    # library coords (y up) -> sheet offset (y down), rotation in degrees (KiCad schematic, CCW on screen)
    x, y = px, -py
    r = rot % 360
    if r == 0: return x, y
    if r == 90: return y, -x
    if r == 180: return -x, -y
    if r == 270: return -y, x
DIRV = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}

def eff(size=1.27, hide=False, justify=None):
    e = [S('effects'), [S('font'), [S('size'), size, size]]]
    if justify: e.append([S('justify')] + [S(j) for j in justify.split()])
    if hide: e.append(S('hide'))
    return e

def text_len(t, h=1.27): return len(t) * h * 0.75 + 2.0

class SheetWriter:
    def __init__(s, board, sheetkey, title, fname, page, root_uuid, sheet_uuid, syms, nets_global):
        s.b, s.key, s.title, s.fname, s.page = board, sheetkey, title, fname, page
        s.root_uuid, s.sheet_uuid, s.syms, s.nets_global = root_uuid, sheet_uuid, syms, nets_global
        s.items = []; s.used_syms = set(); s.pwr_n = 0; s.cnt = 0
    def path(s): return "/" + s.root_uuid + ("/" + s.sheet_uuid if s.sheet_uuid else "")
    def uid(s, *a): s.cnt += 1; return U(s.b.name, s.key, s.cnt, *a)
    def wire(s, x1, y1, x2, y2):
        s.items.append([S('wire'), [S('pts'), [S('xy'), x1, y1], [S('xy'), x2, y2]], [S('stroke'), [S('width'), 0], [S('type'), S('default')]], [S('uuid'), s.uid('w')]])
    def label(s, net, x, y, ang):
        just = 'left bottom' if ang in (0, 90) else 'right bottom'
        if net in s.nets_global:
            just = 'left' if ang in (0, 90) else 'right'
            s.items.append([S('global_label'), net, [S('shape'), S('passive')], [S('at'), x, y, ang], [S('fields_autoplaced')], eff(justify=just), [S('uuid'), s.uid('gl', net)],
                            [S('property'), 'Intersheetrefs', '${INTERSHEET_REFS}', [S('at'), x, y, 0], eff(hide=True)]])
        else:
            s.items.append([S('label'), net, [S('at'), x, y, ang], [S('fields_autoplaced')], eff(justify=just), [S('uuid'), s.uid('l', net)]])
    def noconn(s, x, y):
        s.items.append([S('no_connect'), [S('at'), x, y], [S('uuid'), s.uid('nc')]])
    def text(s, t, x, y, size=1.27):
        s.items.append([S('text'), t, [S('at'), x, y, 0], eff(size=size, justify='left top'), [S('uuid'), s.uid('t')]])
    def power(s, name, x, y, rot=0):
        s.pwr_n += 1
        ref = "#PWR%s%02d" % (s.page, s.pwr_n) if name == 'GND' else "#FLG%s%02d" % (s.page, s.pwr_n)
        s.used_syms.add(name)
        u = s.uid('pwr', name)
        val = name
        s.items.append([S('symbol'), [S('lib_id'), LIB + ':' + name], [S('at'), x, y, rot], [S('unit'), 1], [S('in_bom'), S('yes')], [S('on_board'), S('yes')], [S('dnp'), S('no')],
                        [S('uuid'), u],
                        [S('property'), 'Reference', ref, [S('at'), x, y + 5, 0], eff(hide=True)],
                        [S('property'), 'Value', val, [S('at'), x, y + (3.8 if name == 'GND' else -3.8), 0], eff(hide=(name == 'GND' and rot != 0))],
                        [S('property'), 'Footprint', '', [S('at'), x, y, 0], eff(hide=True)],
                        [S('property'), 'Datasheet', '', [S('at'), x, y, 0], eff(hide=True)],
                        [S('pin'), '1', [S('uuid'), s.uid('pp')]],
                        [S('instances'), [S('project'), s.b.name, [S('path'), s.path(), [S('reference'), ref], [S('unit'), 1]]]]])
    def pwr_flag(s, net, x, y):
        # PWR_FLAG pin at (x,y); wire down to label
        s.power('PWR_FLAG', x, y)
        s.wire(x, y, x, y + 2.54)
        s.label(net, x, y + 2.54, 270)

    def comp_geometry(s, c):
        name, sym = s.syms[c.part['sym'][1]], None
        ps = sympins(s.syms[c.part['sym'][1]])
        rot = c.rot if c.rot is not None else 0
        pts = {}
        for p in ps:
            if p['unit'] not in (0, 1): continue
            dx, dy = xform(p['x'], p['y'], rot)
            dv = DIRV[p['angle']]
            bx, by = xform(dv[0], dv[1], rot)  # direction toward body
            key = (round(dx, 3), round(dy, 3))
            pts.setdefault(key, []).append((p, (-bx, -by)))
        return ps, pts, rot

    def place(s, c, X, Y, ps, pts, rot):
        uidc = U(s.b.name, 'sym', c.ref)
        c.uuid = uidc; c.sheet_uuid = s.sheet_uuid
        name = c.part['sym'][1]
        s.used_syms.add(name)
        # bbox of pins for properties
        xs = [k[0] for k in pts]; ys = [k[1] for k in pts]
        top = min(ys) if ys else -2.54; bot = max(ys) if ys else 2.54
        two = len(ps) == 2
        fa = rot % 180
        rect = None
        for sub in find(s.syms[name], 'symbol'):
            for r in find(sub, 'rectangle'):
                a = find1(r, 'start'); b = find1(r, 'end')
                ax, ay, bx_, by_ = float(a[1]), float(a[2]), float(b[1]), float(b[2]); rect = (min(ax, bx_), -max(ay, by_), max(ax, bx_), -min(ay, by_))
        if two and rot in (0, 180):
            rp, vp, jj = (X + 3.2, Y - 1.27), (X + 3.2, Y + 1.27), 'left'
        elif two:
            rp, vp, jj = (X, Y - 3.6), (X, Y + 3.6), None
        elif len(ps) == 1:
            rp, vp, jj = (X + 2.0, Y - 5.2), (X + 2.0, Y - 3.4), 'left'
        elif rect and rot == 0 and not any(p['angle'] == 90 and not p['hidden'] for p in ps):
            rp, vp, jj = (X + rect[0], Y + rect[1] - 1.5), (X + rect[0], Y + rect[3] + 2.5), 'left'
        elif rect and rot == 0:
            rp, vp, jj = (X + rect[0], Y + rect[1] - 4.0), (X + rect[0], Y + rect[1] - 1.5), 'left'
        else:
            rp, vp, jj = (X, Y + top - 3.2), (X, Y + bot + 3.2), None
        fields = [
            [S('property'), 'Reference', c.ref, [S('at'), rp[0], rp[1], fa], eff(justify=jj)],
            [S('property'), 'Value', c.value, [S('at'), vp[0], vp[1], fa], eff(justify=jj)],
            [S('property'), 'Footprint', LIB + ':' + fpname(c.part['fp']), [S('at'), X, Y, 0], eff(hide=True)],
            [S('property'), 'Datasheet', c.part['ds'] or '~', [S('at'), X, Y, 0], eff(hide=True)],
            [S('property'), 'MPN', c.part['mpn'], [S('at'), X, Y, 0], eff(hide=True)],
            [S('property'), 'Manufacturer', c.part['mfr'], [S('at'), X, Y, 0], eff(hide=True)],
            [S('property'), 'Description', c.part['desc'], [S('at'), X, Y, 0], eff(hide=True)],
        ]
        if c.status: fields.append([S('property'), 'Status', c.status, [S('at'), X, Y, 0], eff(hide=True)])
        for k, v in c.fields.items(): fields.append([S('property'), k, v, [S('at'), X, Y, 0], eff(hide=True)])
        el = [S('symbol'), [S('lib_id'), LIB + ':' + name], [S('at'), X, Y, rot], [S('unit'), 1],
              [S('in_bom'), S('no') if c.part['mpn'] == '-' else S('yes')], [S('on_board'), S('yes')], [S('dnp'), S('yes') if c.dnp else S('no')],
              [S('uuid'), uidc]] + fields
        for p in ps:
            el.append([S('pin'), p['number'], [S('uuid'), U(s.b.name, c.ref, 'pin', p['number'])]])
        el.append([S('instances'), [S('project'), s.b.name, [S('path'), s.path(), [S('reference'), c.ref], [S('unit'), 1]]]])
        s.items.append(el)
        # connections
        for (dx, dy), lst in pts.items():
            px, py = X + dx, Y + dy
            nets = set()
            vis = [pp for pp, _ in lst if not pp['hidden']]
            for pp, _ in lst:
                n = c.nets.get(pp['number'])
                if n: nets.add(n)
            if not vis: 
                if nets: raise ValueError("%s: hidden-only pin %s has net" % (c.ref, [pp['number'] for pp,_ in lst]))
                continue
            if len(nets) > 1: raise ValueError("%s stacked pins with different nets %s" % (c.ref, nets))
            ov = lst[0][1]
            if not nets:
                if all(pp['type'] in ('no_connect',) for pp in vis) and False: continue
                s.noconn(px, py); continue
            net = nets.pop()
            ex, ey = px + ov[0] * 2.54, py + ov[1] * 2.54
            s.wire(px, py, ex, ey)
            if net == 'GND':
                grot = {(0, 1): 0, (0, -1): 180, (1, 0): 90, (-1, 0): 270}[(int(round(ov[0])), int(round(ov[1])))]
                s.power('GND', ex, ey, grot)
            else:
                ang = {(1, 0): 0, (-1, 0): 180, (0, -1): 90, (0, 1): 270}[(int(round(ov[0])), int(round(ov[1])))]
                s.label(net, ex, ey, ang)
        # check all nets assigned exist
        nums = {p['number'] for p in ps}
        for k in c.nets:
            if k not in nums: raise ValueError("%s has no pin %s" % (c.ref, k))

    def cell(s, c):
        ps, pts, rot = s.comp_geometry(c)
        minx = miny = 1e9; maxx = maxy = -1e9
        for (dx, dy), lst in pts.items():
            ov = lst[0][1]
            net = None
            for pp, _ in lst:
                net = c.nets.get(pp['number']) or net
            L = 2.54 + (text_len(net) if net and net != 'GND' else (5.0 if net == 'GND' else 1.0))
            ex, ey = dx + ov[0] * L, dy + ov[1] * L
            for (x, y) in ((dx, dy), (ex, ey)):
                minx, maxx, miny, maxy = min(minx, x), max(maxx, x), min(miny, y), max(maxy, y)
        # body extents
        minx = min(minx, -3); maxx = max(maxx, 3); miny = min(miny, -5); maxy = max(maxy, 5)
        if len(ps) > 2: miny -= 5
        return ps, pts, rot, (minx - 2, miny - 4, maxx + 2, maxy + 4)

    def layout(s, comps, W=420, H=297, x0=15, y0=25, maxw=None):
        x, y, rowh = x0, y0, 0
        maxw = maxw or (W - 15)
        for c in comps:
            ps, pts, rot, (a, b, cc, d) = s.cell(c)
            w, h = cc - a, d - b
            if x + w > maxw:
                x = x0; y += rowh + 10; rowh = 0
            X = snap(x - a, 2.54); Y = snap(y - b, 2.54)
            s.place(c, X, Y, ps, pts, rot)
            x += w + 7; rowh = max(rowh, h)
        return y + rowh

    def write(s, outdir, paper="A3"):
        libsyms = []
        for n in sorted(s.used_syms):
            sy = copy.deepcopy(s.syms[n]); sy[1] = LIB + ':' + n
            libsyms.append(sy)
        tb = [S('title_block'), [S('title'), s.b.title + " - " + s.title], [S('date'), "2026-11-17"], [S('rev'), s.b.rev], [S('company'), s.b.company],
              [S('comment'), 1, s.b.status], [S('comment'), 2, "Generated by AUSS CAD scripts for KiCad 7.0.11; edit in KiCad"]]
        root = [S('kicad_sch'), [S('version'), 20230121], [S('generator'), S('eeschema')], [S('uuid'), s.sheet_uuid or s.root_uuid],
                [S('paper'), paper], tb, [S('lib_symbols')] + libsyms] + s.items
        if s.sheet_uuid is None:
            root += s.extra_root
        open(os.path.join(outdir, s.fname), 'w').write(dump(root) + "\n")

def generate(board, outdir):
    os.makedirs(outdir, exist_ok=True)
    syms = build_library(board, outdir)
    root_uuid = U(board.name, 'root')
    # nets used across sheets -> global labels; also power rails always global
    use = {}
    for c in board.comps:
        for n in c.nets.values(): use.setdefault(n, set()).add(c.sheet)
    nets_global = {n for n, sh in use.items() if len(sh) > 1 or n.startswith('+') or n.startswith('V')}
    # PWR_FLAG requirement
    pin_types = {}
    for c in board.comps:
        ps = sympins(syms[c.part['sym'][1]])
        for p in ps:
            n = c.nets.get(p['number'])
            if n: pin_types.setdefault(n, set()).add(p['type'])
    flags = sorted(n for n, t in pin_types.items() if 'power_in' in t and 'power_out' not in t)
    board.pwr_flags = flags
    sheets = []
    for i, (key, title, fname) in enumerate(board.sheets):
        su = U(board.name, 'sheet', key)
        sw = SheetWriter(board, key, title, fname, i + 2, root_uuid, su, syms, nets_global | set(flags))
        comps = [c for c in board.comps if c.sheet == key]
        ybot = snap(sw.layout(comps), 2.54)
        # flags on first sheet where the net appears
        fx = 20.32
        for n in flags:
            first = next(sh for sh, _, _ in board.sheets if sh in use[n])
            if first == key:
                if n == 'GND':
                    sw.power('PWR_FLAG', fx, ybot + 12.7); sw.wire(fx, ybot + 12.7, fx, ybot + 15.24); sw.power('GND', fx, ybot + 15.24)
                else:
                    sw.pwr_flag(n, fx, ybot + 12.7)
                fx += 25.4
        ty = ybot + 30
        for t in board.notes.get(key, []):
            sw.text(t, 15, ty); ty += 4 + 3.0 * t.count("\n")
        sw.extra_root = []
        sw.write(outdir)
        sheets.append((key, title, fname, su, i + 2))
    # root sheet
    rw = SheetWriter(board, 'root', 'Root', board.name + '.kicad_sch', 1, root_uuid, None, syms, set())
    x = 20
    for key, title, fname, su, page in sheets:
        rw.items.append([S('sheet'), [S('at'), x, 40], [S('size'), 60, 25], [S('fields_autoplaced')],
                         [S('stroke'), [S('width'), 0.1524], [S('type'), S('solid')]], [S('fill'), [S('color'), 0, 0, 0, 0.0]], [S('uuid'), su],
                         [S('property'), 'Sheetname', title, [S('at'), x, 39.3, 0], eff(justify='left bottom')],
                         [S('property'), 'Sheetfile', fname, [S('at'), x, 65.6, 0], eff(justify='left top')],
                         [S('instances'), [S('project'), board.name, [S('path'), "/" + root_uuid, [S('page'), str(page)]]]]])
        x += 70
        if x > 350: x = 20
    ty = 85
    for t in board.root_notes:
        rw.text(t, 20, ty, size=1.5); ty += 5 + 3.4 * t.count("\n")
    rw.extra_root = [[S('sheet_instances'), [S('path'), "/", [S('page'), "1"]]]]
    rw.write(outdir)
    write_project(board, outdir)
    return root_uuid

def write_project(board, outdir):
    tpl = json.load(open('/usr/share/kicad/template/kicad.kicad_pro'))
    tpl['meta']['filename'] = board.name + '.kicad_pro'
    if hasattr(board, 'pro_patch'): board.pro_patch(tpl)
    json.dump(tpl, open(os.path.join(outdir, board.name + '.kicad_pro'), 'w'), indent=2)
    open(os.path.join(outdir, 'sym-lib-table'), 'w').write('(sym_lib_table\n  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/%s.kicad_sym")(options "")(descr "AUSS project library (copied from KiCad 7.0.11 libraries + custom)"))\n)\n' % (LIB, LIB))
    open(os.path.join(outdir, 'fp-lib-table'), 'w').write('(fp_lib_table\n  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/%s.pretty")(options "")(descr "AUSS project footprints (copied from KiCad 7.0.11 libraries + custom)"))\n)\n' % (LIB, LIB))
