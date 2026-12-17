#!/bin/bash
# render.sh board.kicad_pcb out.png "F.Cu,F.SilkS,Edge.Cuts" [width_px]
W=${4:-1600}
kicad-cli pcb export svg --layers "$3" --page-size-mode 2 --exclude-drawing-sheet ${5:-} -o /tmp/r_$$.svg "$1" >/dev/null 2>&1
rsvg-convert -w $W -b white /tmp/r_$$.svg -o "$2"; rm -f /tmp/r_$$.svg
