#!/bin/bash
# Run KiCad 7 Eeschema ERC through the GUI (no CLI ERC in 7.0) and save the report.
# usage: run_erc.sh <projdir> <name> <report.rpt> <screenshot.png>
export DISPLAY=:99
pgrep Xvfb >/dev/null || (Xvfb :99 -screen 0 1600x1000x24 >/dev/null 2>&1 &) ; sleep 1
pkill -f eeschema; sleep 1
cd "$1" && (eeschema "$2.kicad_sch" > /tmp/ee_$2.log 2>&1 &)
for i in $(seq 1 40); do xdotool search --name "Schematic Editor" >/dev/null 2>&1 && break; sleep 1; done
sleep 4
xdotool mousemove 1038 42 click 1; sleep 3
xdotool mousemove 923 540 click 1; sleep 8
import -window root -crop 680x400+300+165 "$4"
xdotool mousemove 923 491 click 1; sleep 3
xdotool key ctrl+a; xdotool type --delay 20 "$3"; sleep 1; xdotool key Return; sleep 3
import -window root /tmp/erc_after_save.png
pkill -f eeschema
ls -la "$3"
