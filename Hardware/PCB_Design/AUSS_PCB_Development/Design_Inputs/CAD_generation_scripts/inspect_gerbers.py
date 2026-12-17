"""Independent inspection of exported Gerber/Excellon files (gerbonara parse + gerbv raster renders)."""
import os, sys, glob, re, json, subprocess
import pcbnew
def file_function(path):
    s = open(path, errors='ignore').read(4000)
    m = re.search(r'%TF\.FileFunction,([^*]*)\*%', s)
    return m.group(1) if m else ('drill' if path.endswith('.drl') else '?')
def inspect(fab_dir, pcbfile, outdir, label):
    from gerbonara import GerberFile, ExcellonFile
    os.makedirs(outdir, exist_ok=True)
    g = sorted(glob.glob(os.path.join(fab_dir, 'Gerber', '*.g*')))
    g = [f for f in g if not f.endswith('.gbrjob')]
    drl = sorted(glob.glob(os.path.join(fab_dir, 'Drill', '*.drl')))
    rep = {'label': label, 'layers': [], 'drills': [], 'checks': []}
    edge_bb = None
    for f in g:
        gf = GerberFile.open(f)
        bb = gf.bounding_box(unit=__import__('gerbonara').utils.MM)
        n = len(gf.objects)
        ff = file_function(f)
        bbl = [round(bb[0][0], 3), round(bb[0][1], 3), round(bb[1][0], 3), round(bb[1][1], 3)] if bb else None
        rep['layers'].append(dict(file=os.path.basename(f), function=ff, objects=n, bbox=bbl))
        if 'Profile' in ff: edge_bb = bb
    b = pcbnew.LoadBoard(pcbfile)
    eb = b.GetBoardEdgesBoundingBox()
    W, H = eb.GetWidth() / 1e6, eb.GetHeight() / 1e6
    # outline check: profile bbox should equal board size with origin at aux (bottom-left) -> (0,0)-(W,H) within line width
    if edge_bb is not None:
        ew = edge_bb[1][0] - edge_bb[0][0]; eh = edge_bb[1][1] - edge_bb[0][1]
        ok = abs(ew - W) < 0.15 and abs(eh - H) < 0.15 and abs(edge_bb[0][0]) < 0.1 and abs(edge_bb[0][1]) < 0.1
        rep['checks'].append(('Board outline (Edge_Cuts) size %.2f x %.2f mm vs PCB %.2f x %.2f mm; origin at board corner' % (ew, eh, W, H), 'PASS' if ok else 'CHECK'))
    # all layers inside outline
    if edge_bb is not None:
        bad = [L['file'] for L in rep['layers'] if L['objects'] and L['bbox'] and (L['bbox'][0] < edge_bb[0][0] - 0.2 or L['bbox'][1] < edge_bb[0][1] - 0.2 or L['bbox'][2] > edge_bb[1][0] + 0.2 or L['bbox'][3] > edge_bb[1][1] + 0.2)]
        rep['checks'].append(('All layer extents fall inside the board profile (same origin/units = aligned)', 'PASS' if not bad else 'CHECK: ' + ', '.join(bad)))
    # expected layers
    need = ['Copper,L1,Top', 'Copper,L2,Inr', 'Copper,L3,Inr', 'Copper,L4,Bot', 'Soldermask,Top', 'Soldermask,Bot', 'Legend,Top', 'Paste,Top', 'Profile']
    have = ' | '.join(L['function'] for L in rep['layers'])
    miss = [n for n in need if n not in have]
    rep['checks'].append(('Required layers present (4 copper, 2 mask, top legend, top paste, profile); no duplicates: %d files' % len(g), 'PASS' if not miss and len(set(L['function'] for L in rep['layers'])) == len(g) else 'CHECK missing %s' % miss))
    # drills
    n_pth_board = 0; n_npth_board = 0; n_via = 0
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetDrillSize().x > 0:
                if p.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH: n_npth_board += 1
                else: n_pth_board += 1
    for t in b.GetTracks():
        if t.GetClass() == 'PCB_VIA': n_via += 1
    tot = {}
    for f in drl:
        ef = ExcellonFile.open(f)
        hits = len(ef.objects)
        sizes = {}
        for o in ef.objects:
            try: d = round(o.tool.diameter if hasattr(o, 'tool') else 0, 3)
            except Exception: d = 0
            sizes[d] = sizes.get(d, 0) + 1
        kind = 'NPTH' if 'NPTH' in f else 'PTH'
        tot[kind] = hits
        rep['drills'].append(dict(file=os.path.basename(f), hits=hits, tools={str(k): v for k, v in sorted(sizes.items())}))
    rep['checks'].append(('PTH drill hits %d = board PTH pads %d + vias %d' % (tot.get('PTH', 0), n_pth_board, n_via), 'PASS' if tot.get('PTH', 0) == n_pth_board + n_via else 'CHECK'))
    rep['checks'].append(('NPTH drill hits %d = board NPTH pads %d' % (tot.get('NPTH', 0), n_npth_board), 'PASS' if tot.get('NPTH', 0) == n_npth_board else 'CHECK'))
    # gerbv renders
    G = lambda pat: [f for f in g if re.search(pat, f)]
    edge = G('Edge_Cuts')[0]
    pth = [f for f in drl if 'NPTH' not in f][0]; npth = [f for f in drl if 'NPTH' in f][0]
    def render(name, layers):
        args = []
        for f, col in layers: args += ['-f', col, f]
        args = args
        cmd = ['gerbv', '-x', 'png', '-D', '250', '-b', '#FFFFFF', '-o', os.path.join(outdir, name)] + args
        subprocess.run(cmd, capture_output=True)
    # gerbv: first file on top
    render('%s_gerber_top_composite.png' % label, [(edge, '#000000FF'), (pth, '#202020FF'), (npth, '#000000FF'), (G('F_Silkscreen')[0], '#E0E0E0FF'), (G('F_Mask')[0], '#2E8B5780'), (G('F_Cu')[0], '#C87533FF')])
    render('%s_gerber_bottom_composite.png' % label, [(edge, '#000000FF'), (pth, '#202020FF'), (npth, '#000000FF'), (G('B_Mask')[0], '#2E8B5780'), (G('B_Cu')[0], '#3366CCFF')])
    for nm, pat, col in (('L1_F_Cu', 'F_Cu', '#C87533FF'), ('L2_In1_Cu', 'In1_Cu', '#AA7700FF'), ('L3_In2_Cu', 'In2_Cu', '#668800FF'), ('L4_B_Cu', 'B_Cu', '#3366CCFF'),
                         ('F_Mask', 'F_Mask', '#2E8B57FF'), ('F_Paste', 'F_Paste', '#808080FF'), ('F_Silkscreen', 'F_Silkscreen', '#000000FF')):
        render('%s_gerber_%s.png' % (label, nm), [(edge, '#000000FF'), (pth, '#000000FF'), (G(pat)[0], col)])
    json.dump(rep, open(os.path.join(outdir, '%s_gerber_inspection.json' % label), 'w'), indent=1)
    with open(os.path.join(outdir, '%s_gerber_inspection.txt' % label), 'w') as fh:
        fh.write('Gerber/Excellon inspection - %s (gerbonara %s parse + gerbv %s render)\n\n' % (label, '1.6.3', 'gerbv'))
        for L in rep['layers']: fh.write('%-40s %-28s objects=%-6d bbox(mm)=%s\n' % (L['file'], L['function'], L['objects'], L['bbox']))
        fh.write('\n')
        for d in rep['drills']: fh.write('%-40s hits=%d tools(mm)=%s\n' % (d['file'], d['hits'], d['tools']))
        fh.write('\nChecks:\n')
        for c, r in rep['checks']: fh.write('  [%s] %s\n' % (r, c))
    return rep
if __name__ == '__main__':
    r = inspect(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
    for c in r['checks']: print(c)
