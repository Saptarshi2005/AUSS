import sys, os, csv, json
sys.path.insert(0, '/home/claude/cad/tools')
from pcbgen import parse_netlist
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
PK = '/home/claude/cad/pkg/AUSS_PCB_Development'
NL = {'PCB-01': PK + '/Board_01_EPDB/Verification/AUSS_PCB01_EPDB_schematic_netlist.xml',
      'PCB-02': PK + '/Board_02_CIB/Verification/AUSS_PCB02_CIB_schematic_netlist.xml',
      'PCB-03': PK + '/Board_03_VBED/Verification/AUSS_PCB03_VBED_schematic_netlist.xml'}
pinmap = {}
comps_all = {}
for bd, f in NL.items():
    comps, nets = parse_netlist(f)
    comps_all[bd] = comps
    for nn, nodes in nets.items():
        for ref, pin in nodes:
            if ref.startswith('J'):
                short = nn.split('/')[-1]
                pinmap[(bd, ref, pin)] = 'NC' if nn.startswith('unconnected') else short
rows = []
for (bd, ref, pin), net in sorted(pinmap.items(), key=lambda t: (t[0][0], t[0][1], int(t[0][2]) if t[0][2].isdigit() else 0)):
    c = comps_all[bd][ref]
    rows.append(dict(Board=bd, Connector=ref, Pin=pin, Net=net, Part=c['fields'].get('MPN', ''), Description=c['fields'].get('Description', '')))
with open(PK + '/Bring_Up/Connector_Pinouts_all_boards.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# harness definitions (straight-through unless stated)
H = [('W1', 'Battery branch (F_E 15 A) -> PCB-01 J101', [('BAT+ (via F_E)', ('PCB-01', 'J101', '2')), ('BAT-', ('PCB-01', 'J101', '1'))], '14 AWG pair, XT60 female, <= 0.5 m'),
     ('W2', 'PCB-01 J105 <-> PCB-02 J201 (2x6 Micro-Fit, 1:1)', [(str(i), ('PCB-01', 'J105', str(i)), ('PCB-02', 'J201', str(i))) for i in range(1, 13)], '22 AWG (pins 1-4, 7), 24 AWG signals, <= 15 cm'),
     ('W3', 'PCB-01 J104 <-> PCB-03 J301 (2x2 Micro-Fit, 1:1)', [(str(i), ('PCB-01', 'J104', str(i)), ('PCB-03', 'J301', str(i))) for i in range(1, 5)], '16-18 AWG per D-11'),
     ('W4', 'PCB-02 J203 <-> PCB-03 J302 (JST-GH 6, 1:1)', [(str(i), ('PCB-02', 'J203', str(i)), ('PCB-03', 'J302', str(i))) for i in range(1, 7)], '26 AWG, <= 30 cm'),
     ('W5', 'PCB-01 J103 -> Jetson carrier DC input', [('VBAT_JET', ('PCB-01', 'J103', '1')), ('VBAT_JET', ('PCB-01', 'J103', '2')), ('GND', ('PCB-01', 'J103', '3')), ('GND', ('PCB-01', 'J103', '4'))], '16 AWG pair to carrier plug (D-05)'),
     ('W6', 'Shunt RS1 Kelvin pair -> PCB-01 J102', [('SENSE+ (shunt F1 side)', ('PCB-01', 'J102', '1')), ('SENSE- (shunt PM02 side)', ('PCB-01', 'J102', '2'))], '26 AWG twisted pair, fusible links at shunt (D-08)'),
     ('W7', 'PCB-02 J202 -> mast / RockBLOCK 9603 (PicoBlade 10)', [('RB pin 8 (5V In)', ('PCB-02', 'J202', '1')), ('RB pin 8 (5V In)', ('PCB-02', 'J202', '2')), ('RB pin 10 (GND)', ('PCB-02', 'J202', '3')), ('RB pin 10 (GND)', ('PCB-02', 'J202', '4')),
        ('RB pin 6 (TXD, input to RB)', ('PCB-02', 'J202', '5')), ('RB pin 1 (RXD, output from RB)', ('PCB-02', 'J202', '6')), ('RB pin 7 (OnOff)', ('PCB-02', 'J202', '7')), ('RB pin 4 (NetAv)', ('PCB-02', 'J202', '8')),
        ('GNSS VCC (D-14)', ('PCB-02', 'J202', '9')), ('GNSS TX (D-14)', ('PCB-02', 'J202', '10')), ('GNSS RX (D-14)', ('PCB-02', 'J202', '11')), ('Shield drain (PCB-02 end only)', ('PCB-02', 'J202', '12')),
        ('Probe electrode A', ('PCB-02', 'J202', '13')), ('Probe electrode B', ('PCB-02', 'J202', '14'))], '>= 12-core shielded 24 AWG, ~2 m'),
     ('W8', 'PCB-03 J303 -> pump; J304 -> NC valve', [('Pump + (V_ACT)', ('PCB-03', 'J303', '1')), ('Pump - (switched)', ('PCB-03', 'J303', '2')), ('Valve + (V_ACT)', ('PCB-03', 'J304', '1')), ('Valve - (switched)', ('PCB-03', 'J304', '2'))], 'Gauge per D-11/D-12'),
     ('W9', 'PCB-02 J204 -> external I2C (Pixhawk-style GH 4)', [(str(i), ('PCB-02', 'J204', str(i))) for i in range(1, 5)], '26 AWG <= 30 cm (D-24)'),
     ('W10', 'PCB-02 J205 -> Jetson UART (GNSS option, D-14)', [(str(i), ('PCB-02', 'J205', str(i))) for i in range(1, 5)], '26 AWG')]
checks = []; out = []
for wid, desc, pins, cable in H:
    for p in pins:
        if len(p) == 3:
            a, bq = pinmap.get(p[1]), pinmap.get(p[2])
            ok = (a == bq)
            checks.append((wid, '%s.%s-%s = %s  <->  %s.%s-%s = %s' % (p[1][0], p[1][1], p[1][2], a, p[2][0], p[2][1], p[2][2], bq), 'MATCH' if ok else 'MISMATCH'))
            out.append(dict(Harness=wid, Description=desc, Wire=p[0], From='%s %s-%s' % p[1], From_net=a, To='%s %s-%s' % p[2], To_net=bq, Cable=cable))
        else:
            out.append(dict(Harness=wid, Description=desc, Wire=p[0], From='%s %s-%s' % p[1], From_net=pinmap.get(p[1]), To='(off-board)', To_net='', Cable=cable))
with open(PK + '/Bring_Up/Harness_Wiring_List.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
with open(PK + '/Bring_Up/Interboard_Interface_Check.txt', 'w') as fh:
    fh.write('Inter-board connector consistency check (scripted, from the three schematic netlists)\n')
    fh.write('Rule: for each 1:1 harness, net name at pin n of one board must equal net name at pin n of the mating board.\n\n')
    for c in checks: fh.write('[%s] %s  %s\n' % (c[2], c[0], c[1]))
    fh.write('\nRESULT: %s\n' % ('PASS' if all(c[2] == 'MATCH' for c in checks) else 'FAIL'))
json.dump(dict(checks=checks), open(PK + '/Bring_Up/interface_check.json', 'w'), indent=1)
# harness drawing
fig, ax = plt.subplots(figsize=(16.54, 11.69)); ax.axis('off'); ax.set_xlim(0, 100); ax.set_ylim(0, 70)
def box(x, y, w, h, t, c):
    ax.add_patch(plt.Rectangle((x, y), w, h, fc=c, ec='k', lw=1.2)); ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=10, weight='bold')
box(38, 40, 22, 14, 'PCB-01 EPDB\n95 x 110 mm', '#F9D9B0'); box(70, 40, 22, 14, 'PCB-02 CIB\n95 x 110 mm', '#CFE2F3'); box(38, 12, 22, 12, 'PCB-03 VBED\n60 x 80 mm', '#D9EAD3')
box(5, 44, 14, 6, 'Battery branch\n(F_E 15 A, 4S)', '#EEEEEE'); box(5, 56, 14, 6, 'Shunt RS1\n0.5 mOhm', '#EEEEEE'); box(70, 56.5, 22, 5.5, 'Jetson carrier DC input', '#EEEEEE')
box(75, 12, 18, 8, 'Mast: RockBLOCK 9603,\nGNSS, probe electrodes', '#EEEEEE'); box(5, 12, 16, 8, 'VBE pump\n+ NC valve', '#EEEEEE'); box(85, 27, 14, 6, 'Ext. I2C /\nJetson UART', '#EEEEEE')
def wire(x1, y1, x2, y2, lab, c='k'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='-', lw=2.2, color=c))
    ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.8, lab, ha='center', fontsize=8.5, bbox=dict(fc='white', ec='none', pad=0.5))
wire(19, 47, 38, 47, 'W1  XT60  -> J101 (pad 2 = +)', 'firebrick'); wire(19, 59, 38, 52, 'W6  Kelvin pair -> J102', 'purple')
wire(60, 47, 70, 47, 'W2  J105 <-> J201\n2x6 Micro-Fit 1:1', 'navy'); wire(55, 54, 72, 56.5, 'W5  J103 -> Jetson', 'firebrick')
wire(45, 40, 45, 24, 'W3  J104 <-> J301  V_ACT', 'darkorange'); wire(75, 40, 56, 24, 'W4  J203 <-> J302  GH-6', 'green')
wire(79, 40, 79, 20, 'W7  J202 -> mast\n(>=12 core shielded)', 'black'); wire(38, 16, 21, 16, 'W8  J303/J304', 'darkorange'); wire(91, 40, 91, 33, 'W9/W10', 'gray')
ax.text(2, 68, 'AUSS Rev A - INTER-BOARD HARNESS DIAGRAM (conceptual routing; pin-level wiring list in Harness_Wiring_List.csv)', fontsize=14, weight='bold')
ax.text(2, 65.5, 'PROTOTYPE - ENGINEERING REVIEW REQUIRED. 1:1 harness pin consistency verified by script (Interboard_Interface_Check.txt). Cable lengths/gauges provisional.', fontsize=10, color='firebrick')
ax.text(2, 4, 'Propulsion current (PM02, ESCs, T200) never passes through these PCBs. Star ground at the PDB negative bus; shield drain of W7 bonded at PCB-02 J202-12 only.', fontsize=10)
fig.savefig(PK + '/Bring_Up/Harness_Diagram.pdf'); fig.savefig(PK + '/Bring_Up/Harness_Diagram.png', dpi=80); plt.close(fig)
print('interface check:', all(c[2] == 'MATCH' for c in checks), len(checks))
