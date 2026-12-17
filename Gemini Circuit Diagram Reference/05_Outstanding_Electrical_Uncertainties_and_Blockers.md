# 05 — Outstanding Electrical Uncertainties & Verification Blockers

**STRICT RULE FOR GEMINI:** Every item below is currently **OPEN / UNVERIFIED** in `AUSS-MERH-001 Rev 8.0` Appendix I, `AUSS-BOM-002-VR`, and `AUSS-PCB-PKG-001 Rev A`. When generating circuit diagrams, **annotate these interfaces as "TO VERIFY / PROVISIONAL"** and do not invent unverified pin numbers, fuse values, or connector MPNs as finalized specs.

---

## 1. Critical & High-Severity System Electrical Blockers

| Register ID | Affected Components | Unresolved Uncertainty | Required Action Before Sign-Off |
| :--- | :--- | :--- | :--- |
| **`MH-EVR-09` / `BV-01`** | `A-01` (PM02 V3), `A-10`, `A-11`, `A-14`, `A-16.1`, `A-16.2`, `B-42..45` | 6x T200 max is 144 A theoretical; PM02 V3 XT60/12 AWG leads are rated **30 A continuous** (PCB 60 A). Main fuse `F1`, `SW1`, `PDB`, and wire gauges are unconfirmed. | Bench-test 1 thruster+ESC (`M3`), fix `MOT_BAT_CURR_MAX`, wire ESCs directly to PDB (never through PM02 leads), size `F1` & conductors. |
| **`MH-EVR-25` / `BV-02`** | `A-11` (ESCs) | 30 A vs 50 A ESC variant and thermal margin inside sealed hull unconfirmed; neutral pulse (`1500 us`, `SAT-EVR-16`) to confirm. | Confirm ESC datasheet & measure temperature during `M3` bench run. |
| **`MH-EVR-07` / `BV-03`** | `A-12`, `A-13`, `B-39..41` | Pack P-count (`4S4P` Sc1 vs `4S6P` Sc2 vs `4S10P` Sc3) & BMS continuous trip current must exceed `MOT_BAT_CURR_MAX + hotel`. | Confirm Samsung 35E datasheet (`8 A` cont/cell) and select matching >=60 A BMS. |
| **`MH-EVR-27` / `NAV-EVR-03`** | `A-09` (`BNO085`), `N-02` | Breakout pinout, I2C address (`0x4A`/`0x4B`), whether breakout includes duplicate `I2C` pull-ups, and `INT`/`RST` pin assignments are open. | Inspect chosen `BNO085` board schematic & measure bus pull-up impedance. |
| **`ARD-V-01` / `ARD-V-09`** | `A-01` (Pixhawk 6C), `N-01` | `PWM` breakout silkscreen (`10-pin I/O PWM OUT`) and Pixhawk 6C hardware revision (`I2C2` vs `I2C4` JST-GH wiring) unconfirmed. | Verify with vendor / continuity test before connecting `Bar30` & ESCs. |
| **`MH-EVR-02` / `MH-EVR-03`** | `A-01`, `A-02.1`, `A-04` | Physical link & MAVLink/MAVROS command path (`Teensy -> Pixhawk` thruster-neutral override, `RPi 4 <-> Pixhawk` port `USB` vs `TELEM1`) not finalized. | Assign exact UART/USB ports and verify baud rates in dry bench test. |
| **`MH-EVR-06`** | `A-06` (`Bar30`), `A-04` | One `Bar30` serves Pixhawk EKF; Teensy 4.1 depth read path (via MAVLink from Pi/Pixhawk vs shared I2C) must be fixed. | Confirm Teensy receives depth over MAVLink/serial; do NOT share raw I2C mastership across two MCUs. |
| **`MH-EVR-29` / `B-61`** | `LED-01` / `C-09`, `B-61` | Subsea light PWM control pin & hardware wiring of external magnetic reed kill switch (`B-61`) to Pixhawk safety / relay TBD. | Assign FC AUX PWM channel and define kill-switch relay/latch circuit. |

---

## 2. Custom PCB (`PCB-01` & `PCB-02`) Fabrication Blockers (Scenario 2)

From `PCB Design/AUSS_PCB_Development/Design_Inputs/Design_Input_and_Blocker_Table.csv`:
- **`D-01 / D-02`:** Finalize 4S battery min/max voltage and off-board `15 A` fuse `F_E` feed point (`PCB-01` release).
- **`D-08`:** Select exact `0.5 mOhm` current shunt `RS1` MPN, Kelvin harness (`J102`), and fusible sense links (`PCB-01` release).
- **`D-20`:** Confirm Indian PCB fabricator (LionCircuits/PCBPower) 4-layer stack-up, 2 oz outer copper, and `0.2 mm` min drill rules.
- **`MECH-01`:** Verify board outlines (`95x110 mm`), M3 mounting holes (`5 mm` edge offset), and max component height (`<= 22 mm`) against `R3.2` internal sliding rack CAD.
- **`CONN-01`:** Freeze mating Molex Micro-Fit 3.0 (`43045`/`43025`) and JST-GH MPNs & harness lengths (`W1–W10`).
- **`TEENSY-01`:** Verify Teensy 4.1 `PROGRAM` / `ON-OFF` end-row pad positions against PJRC mechanical drawing (currently wire-linked via `TP211`/`TP212`).
- **External Review Gate:** Prof. Barnali Kundu (GNIT) consultation + `65-page` (16 Nov) vs `60-page` (17 Nov) Rev A package delta reconciliation required before Gerber release.

*(Note: Blockers `D-05` [Jetson], `D-11/12/13` & `SAT-EVR-07` [VBE / `PCB-03`], `D-14` [GNSS], and `D-15` [Waterline probe] apply ONLY if Scenario 3 subsystems are added.)*
