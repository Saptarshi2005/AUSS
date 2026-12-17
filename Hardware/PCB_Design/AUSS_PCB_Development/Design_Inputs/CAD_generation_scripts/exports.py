"""Export the KiCad 7 native design + fabrication/assembly/verification outputs for one AUSS board."""
import os, sys, shutil, subprocess, glob, json, csv, re, datetime
sys.path.insert(0, '/home/claude/cad/tools')
import pcbnew
from pcbgen import parse_netlist
STATUS = 'PROTOTYPE - ENGINEERING REVIEW REQUIRED - NOT RELEASED FOR FABRICATION'
def sh(cmd, cwd=None):
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()

def copy_native(build, name, dst):
    os.makedirs(dst, exist_ok=True)
    for f in glob.glob(os.path.join(build, '*.kicad_sch')) + [os.path.join(build, name + '.kicad_pro'), os.path.join(build, name + '.kicad_pcb'),
              os.path.join(build, 'AUSS_Lib.kicad_sym'), os.path.join(build, 'sym-lib-table'), os.path.join(build, 'fp-lib-table')]:
        shutil.copy(f, dst)
    if os.path.exists(os.path.join(dst, 'AUSS_Lib.pretty')): shutil.rmtree(os.path.join(dst, 'AUSS_Lib.pretty'))
    shutil.copytree(os.path.join(build, 'AUSS_Lib.pretty'), os.path.join(dst, 'AUSS_Lib.pretty'))
    # 3D models -> project-local STEP
    d3 = os.path.join(dst, '3D'); os.makedirs(d3, exist_ok=True)
    pcb = os.path.join(dst, name + '.kicad_pcb')
    missing = []
    txt = open(pcb).read()
    for mm in set(re.findall(r'\(model "(\$\{KICAD\d_3DMODEL_DIR\}/[^"]*?\.wrl)"', txt)):
        step = re.sub(r'\.wrl$', '.step', re.sub(r'\$\{KICAD\d_3DMODEL_DIR\}', '/usr/share/kicad/3dmodels', mm))
        if os.path.exists(step): shutil.copy(step, d3)
        else: missing.append(mm)
    def _repb(mm):
        st = os.path.join(d3, os.path.basename(mm.group(1))[:-4] + '.step')
        return '(model "${KIPRJMOD}/3D/%s"' % os.path.basename(st) if os.path.exists(st) else mm.group(0)
    txt = re.sub(r'\(model "(\$\{KICAD\d_3DMODEL_DIR\}/[^"]*?\.wrl)"', _repb, txt)
    open(pcb, 'w').write(txt)
    for f in glob.glob(os.path.join(dst, 'AUSS_Lib.pretty', '*.kicad_mod')):
        s = open(f).read()
        def _rep(mm):
            st = os.path.join(d3, mm.group(1) + '.step')
            return '(model "${KIPRJMOD}/3D/%s.step"' % mm.group(1) if os.path.exists(st) else mm.group(0)
        s2 = re.sub(r'\(model "?\$\{KICAD\d_3DMODEL_DIR\}/[^"\s]*/([^"/\s]+)\.wrl"?', _rep, s)
        open(f, 'w').write(s2)
    return missing

def export_all(build, name, root, board_label):
    nat = os.path.join(root, 'Native_CAD'); fab = os.path.join(root, 'Fabrication'); asm = os.path.join(root, 'Assembly')
    mech = os.path.join(root, 'Mechanical'); ver = os.path.join(root, 'Verification'); spdf = os.path.join(root, 'Schematic_PDF')
    for d in (fab, asm, mech, ver, spdf): os.makedirs(d, exist_ok=True)
    log = {}
    missing3d = copy_native(build, name, nat)
    log['missing_3d'] = missing3d
    pcb = os.path.join(nat, name + '.kicad_pcb'); sch = os.path.join(nat, name + '.kicad_sch')
    # schematic outputs
    log['sch_pdf'] = sh('kicad-cli sch export pdf -o "%s" "%s"' % (os.path.join(spdf, name + '_schematic.pdf'), sch))
    sh('kicad-cli sch export netlist --format kicadxml -o "%s" "%s"' % (os.path.join(ver, name + '_schematic_netlist.xml'), sch))
    sh('kicad-cli sch export netlist --format kicadsexpr -o "%s" "%s"' % (os.path.join(nat, name + '.net'), sch))
    # gerbers
    g = os.path.join(fab, 'Gerber'); os.makedirs(g, exist_ok=True)
    layers = 'F.Cu,In1.Cu,In2.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts'
    log['gerbers'] = sh('kicad-cli pcb export gerbers --layers %s --subtract-soldermask --use-drill-file-origin -o "%s/" "%s"' % (layers, g, pcb))
    d = os.path.join(fab, 'Drill'); os.makedirs(d, exist_ok=True)
    log['drill'] = sh('kicad-cli pcb export drill --format excellon --drill-origin plot --excellon-units mm --excellon-separate-th --generate-map --map-format pdf -o "%s/" "%s"' % (d, pcb))
    # IPC-D-356
    b = pcbnew.LoadBoard(pcb)
    w = pcbnew.IPC356D_WRITER(b)
    ipc = os.path.join(fab, name + '-IPC-D-356.ipc')
    try:
        w.Write(ipc); log['ipc356'] = 'ok'
    except Exception as e:
        log['ipc356'] = 'failed: %s' % e
    # positions
    log['pos'] = sh('kicad-cli pcb export pos --format csv --units mm --side both --use-drill-file-origin -o "%s" "%s"' % (os.path.join(asm, name + '-pos-both.csv'), pcb))
    # assembly drawings (PDF): F.Fab + Edge, with title block
    log['asm_top'] = sh('kicad-cli pcb export pdf --layers F.Fab,Edge.Cuts,F.SilkS --ibt -o "%s" "%s"' % (os.path.join(asm, name + '-assembly-top.pdf'), pcb))
    log['asm_bot'] = sh('kicad-cli pcb export pdf --layers B.Fab,Edge.Cuts,B.SilkS --ibt -m -o "%s" "%s"' % (os.path.join(asm, name + '-assembly-bottom.pdf'), pcb))
    # mechanical
    log['step'] = sh('kicad-cli pcb export step --subst-models --drill-origin -f -o "%s" "%s"' % (os.path.join(mech, name + '.step'), pcb), cwd=nat)
    log['dxf'] = sh('kicad-cli pcb export dxf --layers Edge.Cuts,F.CrtYd --output-units mm -o "%s" "%s"' % (os.path.join(mech, name + '-outline.dxf'), pcb))
    # per-layer PDF copper views for review
    lv = os.path.join(ver, 'layer_views'); os.makedirs(lv, exist_ok=True)
    for ln in ('F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu'):
        sh('kicad-cli pcb export svg --layers %s,Edge.Cuts --page-size-mode 2 --exclude-drawing-sheet -o /tmp/lv.svg "%s"' % (ln, pcb))
        sh('rsvg-convert -w 1600 -b white /tmp/lv.svg -o "%s"' % os.path.join(lv, '%s_%s_copper.png' % (board_label, ln.replace('.', '_'))))
    sh('kicad-cli pcb export svg --layers F.Cu,F.SilkS,F.Fab,Edge.Cuts --page-size-mode 2 --exclude-drawing-sheet -o /tmp/lv.svg "%s"' % pcb)
    sh('rsvg-convert -w 1600 -b white /tmp/lv.svg -o "%s"' % os.path.join(lv, '%s_top_routed_with_silk.png' % board_label))
    sh('kicad-cli pcb export svg --layers F.SilkS,F.CrtYd,F.Fab,Edge.Cuts --page-size-mode 2 --exclude-drawing-sheet -o /tmp/lv.svg "%s"' % pcb)
    sh('rsvg-convert -w 1600 -b white /tmp/lv.svg -o "%s"' % os.path.join(lv, '%s_placement_top.png' % board_label))
    json.dump(log, open(os.path.join(ver, 'export_log.json'), 'w'), indent=1, default=str)
    return log

def bom(netxml, out_csv, board):
    comps, nets = parse_netlist(netxml)
    groups = {}
    for ref, c in comps.items():
        f = c['fields']
        mpn = f.get('MPN', '-')
        dnp = c['dnp']
        key = (c['value'], c['fp'], mpn, f.get('Manufacturer', ''), dnp)
        groups.setdefault(key, []).append(ref)
    def nat(r):
        m = re.match(r'([A-Z]+)(\d+)', r); return (m.group(1), int(m.group(2))) if m else (r, 0)
    rows = []
    for (val, fp, mpn, mfr, dnp), refs in groups.items():
        refs = sorted(refs, key=nat)
        if mpn == '-' and not refs[0].startswith('TP'): continue  # mounting holes, fiducials, wire pads
        desc = comps[refs[0]]['fields'].get('Description', '')
        st = comps[refs[0]]['fields'].get('Status', '')
        rows.append(dict(Item=0, Qty=len(refs), References=' '.join(refs), Value=val, Footprint=fp.split(':')[-1], Manufacturer=mfr, MPN=mpn,
                         Description=desc, Fitted='DNP' if dnp else 'Fit', Status=st))
    rows.sort(key=lambda r: (r['Fitted'] == 'DNP', nat(r['References'].split()[0])))
    for i, r in enumerate(rows): r['Item'] = i + 1
    with open(out_csv, 'w', newline='') as fh:
        fh.write('# %s BOM - %s - generated %s from schematic netlist\n' % (board, STATUS, datetime.date(2026, 11, 17)))
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    return rows

def parity(netxml, pcbfile, out):
    comps, nets = parse_netlist(netxml)
    b = pcbnew.LoadBoard(pcbfile)
    lines = []; errs = 0
    node_net = {}
    for nn, nodes in nets.items():
        for ref, pin in nodes: node_net[(ref, pin)] = nn
    fps = {fp.GetReference(): fp for fp in b.GetFootprints()}
    for r in comps:
        if r not in fps: lines.append('MISSING ON PCB: %s' % r); errs += 1
    for r in fps:
        if r not in comps: lines.append('EXTRA ON PCB: %s' % r); errs += 1
    npad = 0
    for r, fp in fps.items():
        c = comps.get(r)
        if not c: continue
        if c['fp'] != fp.GetFPIDAsString(): lines.append('FOOTPRINT MISMATCH %s: sch %s pcb %s' % (r, c['fp'], fp.GetFPIDAsString())); errs += 1
        if c['value'] != fp.GetValue(): lines.append('VALUE MISMATCH %s' % r); errs += 1
        if fp.GetPath().AsString() != c['sheet_ts'] + c['tstamp']: lines.append('PATH MISMATCH %s' % r); errs += 1
        for pad in fp.Pads():
            num = pad.GetNumber()
            if num == '': continue
            exp = node_net.get((r, num))
            got = pad.GetNetname()
            npad += 1
            if exp is None or exp.startswith('unconnected-'):
                if got not in ('',): lines.append('PAD %s.%s: expected no net, board has %s' % (r, num, got)); errs += 1
            elif exp != got:
                lines.append('PAD %s.%s: expected %s, board has %s' % (r, num, exp, got)); errs += 1
    # pins in netlist not present as pads
    padset = {(r, p.GetNumber()) for r, fp in fps.items() for p in fp.Pads()}
    for (r, pin), nn in node_net.items():
        if (r, pin) not in padset: lines.append('NETLIST PIN WITHOUT PAD %s.%s (%s)' % (r, pin, nn)); errs += 1
    hdr = ['Schematic-to-PCB parity check (scripted; compares kicad-cli schematic netlist with the routed .kicad_pcb)',
           'Schematic netlist: %s' % os.path.basename(netxml), 'PCB: %s' % os.path.basename(pcbfile),
           'Components in schematic: %d, footprints on PCB: %d, pads compared: %d' % (len(comps), len(fps), npad),
           'RESULT: %s (%d discrepancies)' % ('PASS' if errs == 0 else 'FAIL', errs), '']
    open(out, 'w').write('\n'.join(hdr + lines) + '\n')
    return errs
