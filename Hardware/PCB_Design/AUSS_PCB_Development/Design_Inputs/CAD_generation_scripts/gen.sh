#!/bin/bash
# usage: gen.sh pcb01 AUSS_PCB01_EPDB
B=$1; N=$2
cd /home/claude/cad/tools && python3 -c "
import sys; sys.path.insert(0,'/home/claude/cad/design'); sys.path.insert(0,'.')
from schgen import generate
import $B
b=$B.build(); generate(b,'/home/claude/cad/build/$B'); print('flags',b.pwr_flags)
" || exit 1
cd /home/claude/cad/build/$B && kicad-cli sch export netlist --format kicadxml -o net.xml $N.kicad_sch 2>&1|tail -2
kicad-cli sch export pdf -o sch.pdf $N.kicad_sch 2>&1 | tail -2
pdfinfo sch.pdf | grep Pages
python3 - <<'PY'
import xml.etree.ElementTree as ET
r=ET.parse('net.xml').getroot()
nets=r.find('nets'); print("nets",len(nets),"comps",len(r.find('components')))
for n in nets:
    if len(n)<2 or n.get('name').startswith('unconnected'): print("  single/unconn:",n.get('name'),[(x.get('ref'),x.get('pin')) for x in n])
PY
