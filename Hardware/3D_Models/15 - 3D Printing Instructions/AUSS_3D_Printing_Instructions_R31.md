# AUSS Rev R3.1 — 3D Printing & Slicing Preparation Instructions

> **CRITICAL NOTICE:** No machine-specific `.gcode` has been generated because the exact AICTE IDEA Lab JISCE 3D printer model, nozzle diameter, and filament batch are unconfirmed. All 35 custom parts are sized to fit even a conservative `250 x 220 x 250 mm` build volume (as well as `300 x 300 x 300 mm`).

## 1. Summary Metrics (Analytical Estimates)
- **Unique Custom Parts:** 35 designs (68 printed pieces total)
- **Estimated Net Filament:** 4196.8 g (~4.83 kg procurement target including +15% purge/brims/coupons)
- **Estimated Print Time:** ~307.2 hr total across all 68 parts (uncalibrated baseline assumption)

## 2. Material & Hardware Setup Rules
| Material | Target Nozzle | Bed / Chamber | Required Nozzle | Application in AUSS |
|---|---|---|---|---|
| **ASA** | 255–265 C | 95–105 C / Enclosed 50–60 C | Brass or Steel 0.4/0.6 mm | Flooded fairings (`EXT01..08`), external clips (`CBL02`), `MST03` mock-up |
| **PETG** | 240–250 C | 75–80 C / Open or Vent | Brass 0.4 mm | Internal electronics rack (`INT01..05`), `PCB01..03`, `BAT01/02`, `SNS02` |
| **PETG-CF** | 250–260 C | 80–85 C / Dry-box (<15% RH) | **Hardened Steel Mandatory** | `THR01/02` pylons, `EXT06` couplers, `MST01` mast clamp, `SNS01` |
| **PLA / PETG** | 210 / 245 C | 60 / 80 C | Standard 0.4–0.6 mm | **Bench jigs (`FIX01..04`) & mock-ups ONLY — NEVER submerge PLA** |

## 3. Recommended Execution Sequence (Mandatory Gating)
1. **Priority 1 — Calibration & Fit Coupons:** Print `FIX03` (interlock + insert + rod gauge coupon) and `FIX04` (Ø120 mm pressure-hull sleeve). Measure with calipers before starting production runs.
2. **Priority 2 — Non-Critical Internal Mounts:** Print `INT01`, `PCB01`, `PCB02`, `CBL01`, `CBL02`, `SNS02`. Test-fit actual KiCad/COTS boards and Ø8 mm rails inside `FIX04`.
3. **Priority 3 — External Flooded Fairings:** Print `EXT01` through `EXT07` vertically in ASA with 8–10 mm brim. Dry-mate all 5 axial segments over 4x M6 tie-rods (`PCD 140 mm`) to verify 900.0 +/- 0.5 mm total length.
4. **Priority 4 — Assembly Accessories:** Print `FIX01` cradle stands (x2) and `FIX02` avionics bench jig.
5. **ON HOLD — Engineering Review Required:** Do NOT print `THR01/02` for wet propulsion, `EXT08` foam pods, `BAT01/02`, `PCB03`, `PWR01`, `SNS01/03`, `MST01..03`, or `PRV01` until structural review, COTS pack measurement, and VBE architecture (`R31-NEW-03`) are signed off.

## 4. Complete Part Print Matrix
| Part ID | Component Name | Qty | Mat. | Bed Orientation | Layer (mm) | Walls | Infill | Supports | Est. g (Total) |
|---|---|---|---|---|---|---|---|---|---|
| EXT01 | Fairing Nose Cone | 1 | ASA | Aft flange down (Z=0), tip up; tree support under camera/FLS ports | 0.2 | 5 | 40% Gyroid / 100% nose ring | Tree supports (touching buildplate only) | 132.2 |
| EXT02 | Fairing Forward Body | 1 | ASA | Vertical cylinder axis along Z, male lip down with 6 mm brim | 0.2 | 5 | 40% Gyroid | Minimal under pylon pad overhangs (>50 deg) | 265.3 |
| EXT03 | Fairing Mid Body | 1 | ASA | Vertical cylinder axis along Z, male lip down with 6 mm brim | 0.2 | 5 | 40% Gyroid | Tree supports at hatch window & pylon pads | 261.1 |
| EXT04 | Fairing Aft Body | 1 | ASA | Vertical cylinder axis along Z, male lip down with 6 mm brim | 0.2 | 5 | 40% Gyroid | Minimal at mast bore & pylon pads | 265.6 |
| EXT05 | Fairing Tail Cone | 1 | ASA | Wide forward male flange down on Z=0, taper up | 0.2 | 5 | 100% Rectilinear | None (taper angle self-supporting) | 187.5 |
| EXT06 | Fairing Coupler Ring | 4 | PETG-CF | Flat ring face on bed (Z=0) | 0.2 | 6 | 100% Rectilinear | None | 511.6 |
| EXT07 | Mid Service Access Hatch | 1 | ASA | Curved arc standing vertically on axial edge with 5 mm brim | 0.16 | 5 | 100% Rectilinear | Minimal under tab lips | 32.2 |
| EXT08 | Buoyancy Saddle Pod | 2 | ASA | Flat mounting flange face down or nose-up vertical with brim | 0.2 | 5 | 35% Gyroid | Minimal internal overhang | 379.0 |
| INT01 | Rack End Bulkhead Ring | 4 | PETG | Flat ring face on bed (Z=0) | 0.2 | 5 | 60% Gyroid | None | 278.0 |
| INT02 | Compute Bay Tray | 1 | PETG | Flat tray base on bed (Z=0) | 0.2 | 4 | 40% Gyroid | None | 27.6 |
| INT03 | Autopilot Upper Deck | 1 | PETG | Flat deck plate on bed (Z=0) | 0.2 | 4 | 40% Gyroid | None | 58.0 |
| INT04 | ESC Thermal Side Carrier | 2 | PETG-CF | Flat back plate on bed (Z=0), divider ribs up | 0.2 | 5 | 60% Gyroid | None | 29.6 |
| INT05 | RPi4 Upper SubDeck | 1 | PETG | Flat deck plate on bed (Z=0) | 0.2 | 4 | 40% Gyroid | None | 18.2 |
| PCB01 | PCB01 EPDB Carrier | 1 | PETG | Flat tray face on bed (Z=0), standoffs up | 0.2 | 4 | 45% Gyroid | None | 21.9 |
| PCB02 | PCB02 CIB Carrier | 1 | PETG | Flat tray face on bed (Z=0), standoffs up | 0.2 | 4 | 45% Gyroid | None | 21.3 |
| PCB03 | PCB03 VBED FathomX Deck | 1 | PETG | Flat deck face on bed (Z=0), standoffs up | 0.2 | 4 | 45% Gyroid | None | 25.1 |
| BAT01 | Battery Support Cradle | 1 | PETG | Flat cradle floor on bed (Z=0), sidewalls up | 0.2 | 5 | 60% Gyroid | None | 113.6 |
| BAT02 | Battery Top Retainer Saddle | 1 | PETG | Flat saddle face on bed (Z=0) | 0.2 | 4 | 50% Gyroid | None | 52.7 |
| PWR01 | Main Switch Fuse Holder | 1 | PETG | Flat base on bed (Z=0), cradle walls up | 0.2 | 4 | 50% Gyroid | None | 14.8 |
| THR01 | T200 Horizontal Pylon Bracket | 4 | PETG-CF | 4-bolt base flange flat on bed (Z=0), arm pointing up | 0.16 | 8 | 100% Rectilinear | Minimal snug support under 45 deg tilted T200 head | 309.6 |
| THR02 | T200 Vertical Pylon Bracket | 2 | PETG-CF | 4-bolt base flange flat on bed (Z=0) | 0.16 | 8 | 100% Rectilinear | Snug support under perpendicular T200 flange overhang | 119.2 |
| SNS01 | Forward Camera Light Rig | 1 | PETG | Flat plate on bed (Z=0), clamp collars up | 0.2 | 5 | 80% Rectilinear | None | 41.5 |
| SNS02 | Ventral Ping2 Bar30 Shoe | 1 | PETG-CF | Flat base plate on bed (Z=0), skid rails & Ping2 collar up | 0.2 | 5 | 80% Gyroid | None | 56.8 |
| SNS03 | FLS SSS Modular Bracket | 1 | PETG-CF | Flat slotted base on bed (Z=0), cradle uprights up | 0.2 | 5 | 80% Rectilinear | None | 49.3 |
| MST01 | Dorsal Mast Saddle Clamp | 1 | PETG-CF | Flat base flange on bed (Z=0), collar up | 0.16 | 6 | 100% Rectilinear | Minimal inside pinch lug bore | 55.5 |
| MST02 | Radome Internals Carrier | 1 | PETG | Base disc flat on bed (Z=0), GNSS bridge up | 0.2 | 4 | 50% Gyroid | Minimal under GNSS upper bridge | 29.0 |
| MST03 | Radome FitCheck Mockup | 1 | PLA / PETG | Open base rim flat on bed (Z=0), dome up | 0.2 | 4 | 40% Gyroid | None (internal dome overhang progressive) | 141.7 |
| CBL01 | Internal Harness Comb Clip | 6 | PETG | Flat side face on bed (Z=0) | 0.2 | 4 | 100% Rectilinear | None | 36.6 |
| CBL02 | External Fairlead Clip | 8 | ASA | Flat side face on bed (Z=0) | 0.2 | 4 | 100% Rectilinear | None | 29.6 |
| CBL03 | TieRod Isolating Bushing | 8 | PETG / PA6 | Flange flat on bed (Z=0), shoulder sleeve up | 0.12 | 4 | 100% Rectilinear | None | 4.8 |
| FIX01 | Vehicle Assembly Cradle Stand | 2 | PETG | Flat side face on bed (Z=0), saddle arc opening in +Y | 0.24 | 4 | 25% Gyroid | None | 359.0 |
| FIX02 | Internal Rack Bench Jig | 2 | PETG | Flat side face on bed (Z=0) | 0.24 | 4 | 25% Gyroid | None | 95.4 |
| FIX03 | Tolerance Interlock Test Coupon | 1 | ASA / PETG | Flat base on bed (Z=0) | 0.2 | 4 | 50% Gyroid | None | 44.2 |
| FIX04 | Pressure Hull FitCheck Sleeve | 1 | PLA / PETG | Ø150 mm flange flat on bed (Z=0), tube stub up | 0.24 | 4 | 30% Gyroid | None | 80.6 |
| PRV01 | VBE Reservoir Pump Bracket | 1 | PETG | Flat base on bed (Z=0), saddle ribs up | 0.2 | 4 | 50% Gyroid | None | 48.7 |
