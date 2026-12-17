"""Build a KiCad 7 board from the schematic netlist (kicad-cli kicadxml) + placement script."""
import os, json, re, math
import xml.etree.ElementTree as ET
import pcbnew
FM = pcbnew.FromMM
def mm(v): return v / 1e6

LAYERS = '''  (layers
    (0 "F.Cu" signal) (1 "In1.Cu" power) (2 "In2.Cu" power) (31 "B.Cu" signal)
    (32 "B.Adhes" user "B.Adhesive") (33 "F.Adhes" user "F.Adhesive") (34 "B.Paste" user) (35 "F.Paste" user)
    (36 "B.SilkS" user "B.Silkscreen") (37 "F.SilkS" user "F.Silkscreen") (38 "B.Mask" user) (39 "F.Mask" user)
    (40 "Dwgs.User" user "User.Drawings") (41 "Cmts.User" user "User.Comments") (42 "Eco1.User" user "User.Eco1") (43 "Eco2.User" user "User.Eco2")
    (44 "Edge.Cuts" user) (45 "Margin" user) (46 "B.CrtYd" user "B.Courtyard") (47 "F.CrtYd" user "F.Courtyard") (48 "B.Fab" user) (49 "F.Fab" user)
  )'''
def stackup(outer_oz):
    oc = 0.035 * outer_oz
    pp = 0.2104 if outer_oz == 1 else 0.2
    core = 1.6 - 2 * oc - 2 * 0.035 - 2 * pp
    return '''    (stackup
      (layer "F.SilkS" (type "Top Silk Screen") (color "White"))
      (layer "F.Paste" (type "Top Solder Paste"))
      (layer "F.Mask" (type "Top Solder Mask") (color "Green") (thickness 0.01))
      (layer "F.Cu" (type "copper") (thickness %.4f))
      (layer "dielectric 1" (type "prepreg") (thickness %.4f) (material "FR4") (epsilon_r 4.4) (loss_tangent 0.02))
      (layer "In1.Cu" (type "copper") (thickness 0.035))
      (layer "dielectric 2" (type "core") (thickness %.4f) (material "FR4") (epsilon_r 4.6) (loss_tangent 0.02))
      (layer "In2.Cu" (type "copper") (thickness 0.035))
      (layer "dielectric 3" (type "prepreg") (thickness %.4f) (material "FR4") (epsilon_r 4.4) (loss_tangent 0.02))
      (layer "B.Cu" (type "copper") (thickness %.4f))
      (layer "B.Mask" (type "Bottom Solder Mask") (color "Green") (thickness 0.01))
      (layer "B.Paste" (type "Bottom Solder Paste"))
      (layer "B.SilkS" (type "Bottom Silk Screen") (color "White"))
      (copper_finish "ENIG")
      (dielectric_constraints no)
    )''' % (oc, pp, core, pp, oc)

def write_base(path, title, rev, outer_oz, origin, size):
    ox, oy = origin; W, H = size
    txt = '''(kicad_pcb (version 20221018) (generator pcbnew)
  (general (thickness 1.6))
  (paper "A3")
  (title_block (title "%s") (date "2026-11-17") (rev "%s") (company "JIS College of Engineering - AUSS project")
    (comment 1 "PROTOTYPE - ENGINEERING REVIEW REQUIRED - NOT RELEASED FOR FABRICATION") (comment 2 "4-layer FR-4 1.6 mm, outer %d oz, inner 1 oz, ENIG (fabricator to confirm)"))
%s
  (setup
%s
    (pad_to_mask_clearance 0)
    (aux_axis_origin %.3f %.3f)
    (grid_origin %.3f %.3f)
  )
  (net 0 "")
)
''' % (title, rev, outer_oz, LAYERS, stackup(outer_oz), ox, oy + H, ox, oy + H)
    open(path, 'w').write(txt)

def classes_json(classes):
    out = []
    for c in classes:
        d = {"name": c['name'], "clearance": c['clr'], "track_width": c['w'], "via_diameter": c.get('via', 0.6), "via_drill": c.get('drill', 0.3),
             "microvia_diameter": 0.3, "microvia_drill": 0.1, "diff_pair_gap": 0.25, "diff_pair_via_gap": 0.25, "diff_pair_width": 0.2,
             "bus_width": 12, "line_style": 0, "wire_width": 6, "pcb_color": "rgba(0, 0, 0, 0.000)", "schematic_color": "rgba(0, 0, 0, 0.000)"}
        out.append(d)
    return out

def write_project_rules(pro_path, classes, patterns, rules):
    pro = json.load(open(pro_path))
    pro['net_settings'] = {"classes": classes_json(classes), "meta": {"version": 3}, "net_colors": None, "netclass_assignments": None,
                           "netclass_patterns": [{"netclass": c, "pattern": p} for p, c in patterns]}
    ds = pro.setdefault('board', {}).setdefault('design_settings', {})
    ds['rules'] = rules
    ds.setdefault('defaults', {})
    ds['track_widths'] = sorted({c['w'] for c in classes})
    ds['via_dimensions'] = [{"diameter": 0.6, "drill": 0.3}, {"diameter": 0.8, "drill": 0.4}]
    ds['diff_pair_dimensions'] = []
    ds.setdefault('drc_exclusions', [])
    ds['rule_severities'] = ds.get('rule_severities', {})
    json.dump(pro, open(pro_path, 'w'), indent=2)

def parse_netlist(path):
    r = ET.parse(path).getroot()
    comps = {}
    for c in r.find('components'):
        ref = c.get('ref')
        fields = {}
        f = c.find('fields')
        if f is not None:
            for x in f: fields[x.get('name')] = x.text or ''
        sp = c.find('sheetpath')
        comps[ref] = dict(ref=ref, value=c.find('value').text, fp=c.find('footprint').text if c.find('footprint') is not None else '',
                          tstamp=c.find('tstamps').text, sheet_ts=sp.get('tstamps'), sheet_names=sp.get('names'), fields=fields,
                          dnp=any(p.get('name') == 'dnp' for p in c.findall('property')))
    nets = {}
    for n in r.find('nets'):
        nets[n.get('name')] = [(x.get('ref'), x.get('pin')) for x in n]
    return comps, nets

def build_board(projdir, name, title, rev, outer_oz, size, placement, origin=(100.0, 100.0), corner_r=2.0):
    pcb = os.path.join(projdir, name + '.kicad_pcb')
    write_base(pcb, title, rev, outer_oz, origin, size)
    b = pcbnew.LoadBoard(pcb)
    comps, nets = parse_netlist(os.path.join(projdir, 'net.xml'))
    netobj = {}
    for nn in nets:
        ni = pcbnew.NETINFO_ITEM(b, nn); b.Add(ni); netobj[nn] = ni
    pad_net = {}
    for nn, nodes in nets.items():
        for ref, pin in nodes: pad_net[(ref, pin)] = nn
    lib = os.path.join(projdir, 'AUSS_Lib.pretty')
    ox, oy = origin
    missing = [r for r in comps if r not in placement]
    if missing: raise ValueError("unplaced: %s" % missing)
    for ref, c in comps.items():
        fpn = c['fp'].split(':')[1]
        fp = pcbnew.FootprintLoad(lib, fpn)
        fp.SetFPIDAsString('AUSS_Lib:' + fpn)
        fp.SetReference(ref); fp.SetValue(c['value'])
        x, y, rot = placement[ref][:3]
        fp.SetPosition(pcbnew.VECTOR2I(FM(ox + x), FM(oy + y)))
        fp.SetOrientationDegrees(rot)
        path = c['sheet_ts'] + c['tstamp']
        fp.SetPath(pcbnew.KIID_PATH(path))
        props = {}
        for k in ('MPN', 'Manufacturer', 'Description', 'Status', 'Note'):
            if c['fields'].get(k): props[k] = c['fields'][k]
        props['Sheetname'] = c['sheet_names'].strip('/'); props['Sheetfile'] = ''
        for k, v in props.items(): fp.SetProperty(k, v)
        if c['dnp']:
            fp.SetAttributes(fp.GetAttributes() | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
        if c['fields'].get('MPN', '-') == '-' and not ref.startswith('TP'):
            fp.SetAttributes(fp.GetAttributes() | pcbnew.FP_EXCLUDE_FROM_BOM)
        for pad in fp.Pads():
            nn = pad_net.get((ref, pad.GetNumber()))
            if nn and not nn.startswith('unconnected-'):
                pad.SetNet(netobj[nn])
        # reference text: smaller silk
        rt = fp.Reference(); rt.SetTextSize(pcbnew.VECTOR2I(FM(0.8), FM(0.8))); rt.SetTextThickness(FM(0.12))
        b.Add(fp)
    # outline with rounded corners
    W, H = size; r = corner_r
    def seg(x1, y1, x2, y2):
        s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(FM(0.1))
        s.SetStart(pcbnew.VECTOR2I(FM(ox + x1), FM(oy + y1))); s.SetEnd(pcbnew.VECTOR2I(FM(ox + x2), FM(oy + y2))); b.Add(s)
    def arc(cx, cy, sx, sy, ang):
        s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_ARC); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(FM(0.1))
        s.SetCenter(pcbnew.VECTOR2I(FM(ox + cx), FM(oy + cy))); s.SetStart(pcbnew.VECTOR2I(FM(ox + sx), FM(oy + sy)))
        s.SetArcAngleAndEnd(pcbnew.EDA_ANGLE(ang, pcbnew.DEGREES_T), True); b.Add(s)
    seg(r, 0, W - r, 0); seg(W, r, W, H - r); seg(W - r, H, r, H); seg(0, H - r, 0, r)
    arc(W - r, r, W - r, 0, 90); arc(W - r, H - r, W, H - r, 90); arc(r, H - r, r, H, 90); arc(r, r, 0, r, 90)
    b.SynchronizeNetsAndNetClasses(True)
    return b, comps, nets, netobj

def add_text(b, txt, x, y, size=1.2, layer=pcbnew.F_SilkS, origin=(100, 100), thick=0.18, mirror=False, just=None):
    t = pcbnew.PCB_TEXT(b); t.SetText(txt); t.SetLayer(layer)
    t.SetPosition(pcbnew.VECTOR2I(FM(origin[0] + x), FM(origin[1] + y)))
    t.SetTextSize(pcbnew.VECTOR2I(FM(size), FM(size))); t.SetTextThickness(FM(thick))
    if mirror: t.SetMirrored(True)
    if just == 'left': t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    b.Add(t); return t

def add_zone(b, netobj, net, layer, pts, origin=(100, 100), prio=0, clearance=None, minw=0.25, connect='thermal', name=None, keepout=False):
    z = pcbnew.ZONE(b)
    z.SetLayer(layer)
    if net: z.SetNet(netobj[net])
    ol = z.Outline(); ol.NewOutline()
    for x, y in pts: ol.Append(FM(origin[0] + x), FM(origin[1] + y))
    z.SetAssignedPriority(prio)
    z.SetMinThickness(FM(minw))
    if clearance is not None: z.SetLocalClearance(FM(clearance))
    z.SetPadConnection({'full': pcbnew.ZONE_CONNECTION_FULL, 'thermal': pcbnew.ZONE_CONNECTION_THERMAL, 'tht': pcbnew.ZONE_CONNECTION_THT_THERMAL}[connect])
    z.SetThermalReliefGap(FM(0.3)); z.SetThermalReliefSpokeWidth(FM(0.5))
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    if name: z.SetZoneName(name)
    b.Add(z); return z

def fill_zones(b):
    f = pcbnew.ZONE_FILLER(b)
    zs = b.Zones()
    f.Fill(zs)

def place_refs(b, size, origin=(100, 100), h=0.8, keep=()):
    """Auto-place silkscreen reference designators clear of pads, other silk and the board edge; hide if no room."""
    from shapely.geometry import box
    from shapely.strtree import STRtree
    ox, oy = origin; W, H = size
    obst = []
    for fp in b.GetFootprints():
        for pad in fp.Pads():
            bb = pad.GetBoundingBox()
            obst.append(box(bb.GetX() / 1e6 - 0.2, bb.GetY() / 1e6 - 0.2, bb.GetRight() / 1e6 + 0.2, bb.GetBottom() / 1e6 + 0.2))
        for g in fp.GraphicalItems():
            if g.GetLayer() == pcbnew.F_SilkS and g.GetClass() != 'PCB_TEXT' and g.GetClass() != 'FP_TEXT':
                bb = g.GetBoundingBox()
                obst.append(box(bb.GetX() / 1e6 - 0.15, bb.GetY() / 1e6 - 0.15, bb.GetRight() / 1e6 + 0.15, bb.GetBottom() / 1e6 + 0.15))
    for d in b.GetDrawings():
        if d.GetLayer() == pcbnew.F_SilkS:
            bb = d.GetBoundingBox(); obst.append(box(bb.GetX() / 1e6 - 0.3, bb.GetY() / 1e6 - 0.3, bb.GetRight() / 1e6 + 0.3, bb.GetBottom() / 1e6 + 0.3))
    for t in b.GetTracks():
        if t.GetClass() == 'PCB_VIA':
            p = t.GetPosition(); r = t.GetWidth() / 2e6 + 0.15
            obst.append(box(p.x / 1e6 - r, p.y / 1e6 - r, p.x / 1e6 + r, p.y / 1e6 + r))
    board = box(ox + 0.6, oy + 0.6, ox + W - 0.6, oy + H - 0.6)
    placed = []; hidden = []
    fps = sorted(b.GetFootprints(), key=lambda f: -len(f.GetReference()))
    for fp in fps:
        ref = fp.Reference()
        if fp.GetReference() in keep: continue
        ref.SetTextSize(pcbnew.VECTOR2I(FM(h), FM(h))); ref.SetTextThickness(FM(0.12))
        ref.SetTextAngle(pcbnew.EDA_ANGLE(0, pcbnew.DEGREES_T))
        from fpbox import crt_bbox
        x0, y0, x1, y1 = crt_bbox(fp)
        tw = len(fp.GetReference()) * h * 0.9 + 0.2; th = h + 0.25
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        ang = fp.GetOrientationDegrees()
        ref.SetTextAngle(pcbnew.EDA_ANGLE(0, pcbnew.DEGREES_T))
        cands = [(cx, y0 - th / 2 - 0.1), (cx, y1 + th / 2 + 0.1), (x0 - tw / 2 - 0.2, cy), (x1 + tw / 2 + 0.2, cy),
                 (cx, y0 + th / 2 + 0.1), (cx, y1 - th / 2 - 0.1), (cx, cy),
                 (x0 - tw / 2 - 0.2, y0), (x1 + tw / 2 + 0.2, y0), (x0 - tw / 2 - 0.2, y1), (x1 + tw / 2 + 0.2, y1),
                 (cx, y0 - th * 1.5 - 0.2), (cx, y1 + th * 1.5 + 0.2)]
        ok = False
        for (px, py) in cands:
            ref.SetPosition(pcbnew.VECTOR2I(FM(px), FM(py))); ref.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_CENTER)
            bb = ref.GetBoundingBox()
            r = box(bb.GetX() / 1e6 - 0.05, bb.GetY() / 1e6 - 0.05, bb.GetRight() / 1e6 + 0.05, bb.GetBottom() / 1e6 + 0.05)
            if (bb.GetHeight() > bb.GetWidth()) and len(fp.GetReference()) > 2:
                # text came out vertical: footprint-relative angle; compensate once
                ref.SetTextAngle(pcbnew.EDA_ANGLE(-ang, pcbnew.DEGREES_T)); bb = ref.GetBoundingBox()
                r = box(bb.GetX() / 1e6 - 0.05, bb.GetY() / 1e6 - 0.05, bb.GetRight() / 1e6 + 0.05, bb.GetBottom() / 1e6 + 0.05)
            if not board.contains(r): continue
            if any(r.intersects(o) for o in obst): continue
            if any(r.intersects(o) for o in placed): continue
            ref.SetPosition(pcbnew.VECTOR2I(FM(px), FM(py)))
            ref.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_CENTER)
            ref.SetVisible(True); placed.append(r.buffer(0.1)); ok = True; break
        if not ok:
            ref.SetVisible(False); hidden.append(fp.GetReference())
    return hidden
