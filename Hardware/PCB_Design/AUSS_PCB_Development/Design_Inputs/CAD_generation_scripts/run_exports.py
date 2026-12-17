import sys, os, shutil, json, re; sys.path.insert(0,'/home/claude/cad/tools')
from exports import *
import inspect_gerbers as IG
import pcbnew, warnings
warnings.filterwarnings('ignore')
PK='/home/claude/cad/pkg/AUSS_PCB_Development'
B=(('pcb01','AUSS_PCB01_EPDB','PCB01','Board_01_EPDB'),('pcb02','AUSS_PCB02_CIB','PCB02','Board_02_CIB'),('pcb03','AUSS_PCB03_VBED','PCB03','Board_03_VBED'))
summary={}
for bd,name,lab,folder in B:
    root=os.path.join(PK,folder)
    log=export_all('/home/claude/cad/build/'+bd,name,root,lab)
    nat=os.path.join(root,'Native_CAD'); ver=os.path.join(root,'Verification')
    pcb=os.path.join(nat,name+'.kicad_pcb')
    b=pcbnew.LoadBoard(pcb)
    rpt=os.path.join(ver,'DRC_%s.rpt'%name)
    pcbnew.WriteDRCReport(b,rpt,pcbnew.EDA_UNITS_MILLIMETRES,True)
    shutil.copy('/home/claude/cad/build/%s/ERC_%s.rpt'%(bd,name), os.path.join(ver,'ERC_%s.rpt'%name))
    shutil.copy('/home/claude/cad/build/%s/erc.png'%bd, os.path.join(ver,'ERC_%s_dialog_screenshot.png'%name))
    e=parity(os.path.join(ver,name+'_schematic_netlist.xml'), pcb, os.path.join(ver,'Parity_%s.txt'%name))
    rows=bom(os.path.join(ver,name+'_schematic_netlist.xml'), os.path.join(root,'Assembly',name+'-BOM.csv'), name)
    rep=IG.inspect(os.path.join(root,'Fabrication'), pcb, os.path.join(ver,'gerber_inspection'), lab)
    drc=open(rpt).read()
    summary[name]=dict(parity_errors=e, bom_lines=len(rows), drc=re.findall(r'Found (\d+) (DRC violations|unconnected pads|Footprint errors)',drc),
                       gerber_checks=rep['checks'], missing_3d=log['missing_3d'], export_rc={k:(v[0] if isinstance(v,tuple) else v) for k,v in log.items() if k!='missing_3d'})
    print(name, summary[name]['drc'], 'parity', e, [c[1] for c in rep['checks']])
json.dump(summary,open('/home/claude/cad/pkg/verification_summary.json','w'),indent=1)
