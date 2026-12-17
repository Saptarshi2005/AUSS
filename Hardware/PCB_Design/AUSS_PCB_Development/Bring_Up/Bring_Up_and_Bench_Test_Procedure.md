# AUSS Rev A — Board Power-Up, Programming and Bench Test Procedure

**Status: PROTOTYPE — ENGINEERING REVIEW REQUIRED.** All tests below are *planned*; none has been performed. Record results on `Bench_Test_Record.csv`.

## 0. Equipment and safety
- Bench supply 0–30 V / 0–5 A with adjustable current limit; DMM; 4-channel oscilloscope (≥ 100 MHz) with spring ground tips; electronic or resistive loads (5 V/3 A, 16 V/5 A); thermocouple or IR camera; ESD mat and wrist strap.
- Never connect the Li-ion pack until every current-limited step for that board has passed. The battery is connected only through the main fuse F_E (15 A) with the BMS in circuit.
- Work on PCB-03 actuator outputs with the pump/valve replaced by dummy loads first (power resistor for the pump, the real coil or an inductor + resistor for the valve).

## 1. Incoming inspection (each board, unpowered)
1. Visual: solder bridges on U104/U105 (VQFN-24), U106 (VSSOP-10), U103 PowerPAD; polarity of D101 (bidirectional — either way), D102/D105/D302/D303 (band = pin 1 = cathode), D301/D201 (band = cathode), D304 Zener (band toward VCLAMP), C101/C109/C201/C303 electrolytics (+ marking), LEDs.
2. Resistance to GND with DMM (expect > 1 kΩ unless noted): PCB-01 VBAT_E, VIN_PROT, VIN_BUCK, +5V_SYS, VBAT_JET, V_ACT; PCB-02 +5V_CTRL, +3V3_P, +5V_SAT; PCB-03 V_ACT, +5V_DRV. A short here stops the procedure.
3. PCB-02: confirm the Teensy 4.1 VUSB–VIN pads are cut **before** the module is socketed. Confirm module orientation (USB toward the board edge marked “USB”; pin 1 GND at the square pad).

## 2. PCB-01 EPDB (supply on J101, current-limited)
| Step | Action | Acceptance (planned) |
|---|---|---|
| 2.1 | J101 reversed (pad 2 = 0 V, pad 1 = +12 V), limit 100 mA | < 1 mA drawn; VIN_PROT ≈ 0 V |
| 2.2 | Correct polarity, 12.0 V, limit 300 mA, no loads | TP103 +5V_SYS 4.93–5.04 V; D103 lit; input < 40 mA |
| 2.3 | Ramp 8 → 16.8 V slowly | Buck starts at 10.06 V ± 0.5 V, stops at 9.06 V ± 0.5 V (EN UVLO) |
| 2.4 | U104 Jetson branch: TP104 | VBAT_JET follows VIN_PROT above ≈10.1 V; off below ≈9.5 V |
| 2.5 | Raise supply to 19.0 V briefly (limit 300 mA) | VBAT_JET switches OFF above ≈18.7 V (OVP) and EFUSE_FLT_N asserts; restore 16.8 V |
| 2.6 | U105: ACT_PWR_EN low (J105-10 open) | V_ACT (TP105) = 0 V |
| 2.7 | ACT_PWR_EN = 3.3 V via 1 k | V_ACT ramps (≈7.7 ms at 16.8 V) to VIN_PROT |
| 2.8 | 5 V load 0 → 3 A (limit 2 A at input) | +5V_SYS within ±3 %; SW node clean, no sub-harmonic; ripple < 30 mV p-p |
| 2.9 | Load step 0.5 → 2.5 A | Recovery < 200 µs, deviation < 150 mV (loop check, V-06) |
| 2.10 | V_ACT load 0 → 5.5 A (dummy) | Current limit ≈ 5.0 A ± 7 %; latch-off; IMON ≈ 27.9 µA/A × 16.9 kΩ |
| 2.11 | INA228 over I2C (bench Teensy or USB-I2C) at 0x40 | MANUFACTURER_ID 0x5449 read; bus voltage within 0.1 % of DMM |
| 2.12 | Thermal soak 30 min: 3 A on 5 V + 4 A on VBAT_JET at 11.2 V | U103, D102, U104 < 85 °C case at 25 °C ambient |
| 2.13 | Battery connection (only after 2.1–2.12 pass) | Through F_E and BMS; repeat 2.2 at pack voltage |

## 3. PCB-02 CIB (+5V_CTRL from PCB-01 or bench 5.0 V, limit 1 A)
| Step | Action | Acceptance (planned) |
|---|---|---|
| 3.1 | Power without Teensy | +3V3_P 3.25–3.35 V; +5V_SAT on (U202 default ON) |
| 3.2 | Fit Teensy, load a blink sketch over USB | Programs; no back-feed: +5V_CTRL stays 0 V with USB only (VUSB–VIN cut) |
| 3.3 | Drive D10 low/high | +5V_SAT off/on; rise ≈ 28 ms; C201 discharges via R227 |
| 3.4 | D9 high → J202-7 low (< 0.3 V); D9 low → J202-7 floating | Leakage into a 10 MΩ meter from 5 V < 1 µA with Q201 off |
| 3.5 | UART loop-back J202-5 ↔ J202-6, 19 200 Bd | Error-free 10⁵ bytes |
| 3.6 | RockBLOCK connected (bench) | AT → OK; burst current from C201 without +5V_SAT dropping below 4.5 V |
| 3.7 | I2C scan with PCB-01 attached | 0x40 present; SDA/SCL rise time < 300 ns |
| 3.8 | Probe: PWM on D22, electrodes in air / fresh / sea water | Distinct ADC levels; no DC across electrodes (< 1 mV average) |
| 3.9 | D4/D5 toggle | J203-2/4 follow; with Teensy in reset both are < 0.3 V |

## 4. PCB-03 VBED (V_ACT from bench, limit 1 A first; +5V_DRV 5.0 V)
| Step | Action | Acceptance (planned) |
|---|---|---|
| 4.1 | Commands open (J302 unplugged) | Both gates < 0.3 V; outputs off; LEDs off |
| 4.2 | VBE_PUMP = 3.3 V, 10 Ω/50 W dummy | PUMP_N < 50 mV at 1.5 A; D305 lit |
| 4.3 | Valve coil (or equivalent L–R) switching | VALVE_N peak ≤ V_ACT + 26 V (≤ 43 V); decay ≈ 1–2 ms with Zener clamp |
| 4.4 | Thermal at pump placeholder current | Q301 < 60 °C rise |
| 4.5 | Remove +5V_DRV while commanded ON | Outputs turn OFF (pull-downs) |

## 5. Programming requirements
- Teensy 4.1: Arduino IDE 2.x + Teensyduino (or PlatformIO) over the module’s own USB; the PROGRAM pad is reachable as wire-link TP211/J206-1 (not a reset).
- Firmware must leave D9 LOW (modem ON) and D10 HIGH (modem powered) only when SATCOM is wanted; D6 (ACT_PWR_EN) LOW at boot; D4/D5 LOW at boot.
- INA228 configuration: ADCRANGE = 0, SHUNT_CAL = 1875, CURRENT_LSB = 286.1 µA (150 A full scale) — confirm with the selected shunt (D-08).
