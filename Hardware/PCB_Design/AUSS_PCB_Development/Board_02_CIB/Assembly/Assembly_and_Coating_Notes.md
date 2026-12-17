# Assembly and coating notes — AUSS Rev A (PROTOTYPE — ENGINEERING REVIEW REQUIRED)

**Files in this folder**
- `*-BOM.csv` — bill of materials generated from the schematic netlist (manufacturer, MPN, quantity, references, footprint, DNP status). Lines marked *DNP* must not be fitted.
- `*-pos-both.csv` — pick-and-place file (KiCad 7 CSV). Units **mm**, origin = **lower-left board corner** (same origin as Gerber and drill files), rotation in degrees counter-clockwise as seen from the top (KiCad convention; bottom-side parts would be mirrored — there are none in Rev A). DNP and non-BOM items (mounting holes, fiducials, wire-link pads) are excluded where flagged.
- `*-assembly-top.pdf` — top assembly drawing (fabrication layer outlines with reference designators, silkscreen, board outline).
- `*-assembly-bottom.pdf` — bottom view; **no components on the bottom side in Rev A**.

**Process**
1. All SMD parts on the top side; single reflow, SAC305, stencil 0.12 mm (0.10 mm acceptable for 0.5 mm-pitch parts). Fiducials FIDx01–x03 on top.
2. Exposed pads (U103, U104, U105): use window-pane paste (≈50–60 % coverage) to avoid floating; thermal vias are 0.2 mm and should be plugged/tented by the fabricator.
3. Through-hole parts (connectors, test points, Teensy sockets) hand-soldered after reflow. Ground pins on outer layers use thermal reliefs; inner planes connect through thermals.
4. Polarity/pin-1: diodes — band = pin 1 = cathode (D102, D105, D201, D301, D302, D303, D304); TVS D101 is bidirectional; electrolytic capacitors — “+” mark = pin 1; ICs — pin-1 dot on silkscreen/fab layer; Micro-Fit headers — latch side per footprint, pin 1 square pad; XT60PW — pad 2 is **+**, pad 1 is **−** (silkscreen “+/−”).
5. Inspection: AOI or 10× optical on all fine-pitch parts; X-ray recommended for VQFN-24 (U104/U105) if available.
6. Cleaning: no-clean flux acceptable for bench bring-up; clean with IPA before any conformal coating.

**Conformal coating (optional, after bring-up tests pass)**
- Coating reduces condensation and salt-film leakage inside the sealed hull; **it is not waterproofing** and does not make a board survivable if the hull floods.
- Acrylic (IPC-CC-830 / UL 746E type AR) is preferred because it can be removed for rework.
- Mask before coating: all connector contact areas (J1xx/J2xx/J3xx housings and mating faces), test-point loops, Teensy sockets and the Teensy module, mounting-hole pads, fuse F201 if a PTC is to be replaced, and the INA228 sense input pins only if the coating is shown to be conductive when wet (not expected).
- Re-run bench tests 2.2/3.1/4.1 after coating.
