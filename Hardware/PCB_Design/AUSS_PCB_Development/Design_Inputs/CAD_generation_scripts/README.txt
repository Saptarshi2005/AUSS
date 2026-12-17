Scripts that generated the Rev A KiCad 7 files (kept for traceability; future edits should be made in KiCad).
parts.py / pcb0x.py   : part catalogue and per-board schematic netlists (symbols, values, MPNs, footprints, nets)
schgen.py (+sexp, libsym, symgen, customs): writes the hierarchical .kicad_sch files and the project libraries
gen.sh                : generate schematic + export netlist/PDF with kicad-cli
run_erc.sh            : runs Eeschema 7.0.11 ERC through the GUI (Xvfb + xdotool) and saves the report
layout0x.py           : placement, power zones and net-class patterns per board
build_pcb.py, pcbgen.py, route.py, astar.c : board creation from the kicad-cli netlist, grid router, zones, DRC
exports.py, run_exports.py, inspect_gerbers.py, fabdraw.py, harness.py, netview.py : outputs and checks
Paths inside the scripts refer to the original build machine (/home/claude/cad/...).
