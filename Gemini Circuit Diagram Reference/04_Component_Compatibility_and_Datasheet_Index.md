# 04 — Component Compatibility Status & Manufacturer/Vendor Reference Index

All verified manufacturer datasheets and supplier links below are extracted from `AUSS_Final_Master_BOM.xlsx` (checked 29 Oct / 02 Nov 2026) and `AUSS_PCB_Design_Fabrication_Assembly_BringUp_Package_RevA`.

---

## 1. Core Essential Components & Verified Links

| BOM ID | Component | Manufacturer / MPN | Verified Source / Datasheet Link | Compatibility Status |
| :--- | :--- | :--- | :--- | :--- |
| `A-01` | Pixhawk 6C + PM02 V3 | Holybro `FMUv6C` + `PM02 V3` | https://docs.holybro.com/autopilot/pixhawk-6c / https://www.robozar.com/products/holybro-pixhawk-6c-pm02 | **PARTIAL HOLD (`BV-01`, `ARD-V-01/09`)** — PM02 leads 30A cont vs PCB 60A; check I2C2/I2C4 serial revision |
| `A-01 (Sc1)` | Matek H743-WING V3 / Pixhawk 4 (Sc1 alt) | Matek / Holybro | https://www.mateksys.com/?portfolio=h743-wing-v3 | **COMPATIBLE (ArduSub)** — Verified ArduSub H743 target for cost-optimized Scenario 1 |
| `A-02.1` | Raspberry Pi 4 Model B (4 GB) | Raspberry Pi Ltd | https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-datasheet.pdf / https://robocraze.com/products/raspberry-pi-4-model-b-4gb-ram | **COMPATIBLE (`BV-04`)** — Requires `5.1 V >= 3.0 A` supply; runs BlueOS |
| `A-04` | Teensy 4.1 | PJRC `TEENSY41` | https://www.pjrc.com/store/teensy41.html | **COMPATIBLE (`TEENSY-01`)** — **3.3 V GPIO only**; carrier socketed on `PCB-02 CIB` |
| `A-05` | PJRC Ethernet Kit for Teensy 4.1 | PJRC | https://www.pjrc.com/store/ethernet_kit.html | **COMPATIBLE (Sc2)** — Ribbon interface to Teensy 4.1 6-pin Ethernet header |
| `A-06` | Bar30 Depth/Pressure Sensor | Blue Robotics (`MS5837-30BA`) | https://bluerobotics.com/store/sensors-cameras/sensors/bar30-sensor-r1/ | **COMPATIBLE (`MH-EVR-06`)** — `3.3 V I2C` (`0x76`) to Pixhawk FC |
| `A-09` | BNO085 9-DOF AHRS Breakout | Adafruit `4754` | https://www.adafruit.com/product/4754 | **HOLD (`MH-EVR-27`, `NAV-EVR-03`)** — Verify onboard pull-ups, I2C address (`0x4A`/`0x4B`), INT/RST pins |
| `A-10/11` | BLDC Thrusters & Bidirectional ESCs | Indian IP68 BLDC (Sc1/2) / BR T200 (`BR-100344` 30A ESC) | https://bluerobotics.com/store/thrusters/t100-t200-thrusters/t200-thruster-r2-rp/ | **HOLD (`MH-EVR-09/25/35`)** — Bench-test 1 unit current & neutral pulse (`1500 us`) before full buy |
| `A-12` | Samsung INR18650-35E Li-ion Cells | Samsung SDI | https://www.samsung.com / Indian battery distributors | **HOLD (`MH-EVR-07`, `BV-03`)** — `8 A` cont/cell (`32 A` 4S4P, `48 A` 4S6P); match `MOT_BAT_CURR_MAX` |
| `C-08/D-01` | BR Low-Light HD USB Camera (`D-01`) / IMX322 | Blue Robotics / Sony `IMX322` UVC | https://bluerobotics.com/store/sensors-cameras/cameras/cam-usb-low-light-r1/ | **COMPATIBLE (`MH-EVR-32`)** — USB 2.0 UVC direct to RPi 4 |
| `B-59` | Internal Hull Sensor (`BME280`) | Bosch `BME280` breakout | https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/ | **COMPATIBLE** — Keep on separate I2C bus from `Bar30` (both default `0x76`) |

---

## 2. Custom PCB Key ICs (Scenario 2: `PCB-01 EPDB` & `PCB-02 CIB`)

| Board | RefDes | MPN / Part | Function | Interface / Notes |
| :--- | :--- | :--- | :--- | :--- |
| `PCB-01` | `U101` | `TPS25982` / `LM74700` + `Q101` | Ideal-diode reverse polarity + TVS `SMCJ18CA` (`D101`) | Protects `VBAT_E` input `11.2–16.8 V` |
| `PCB-01` | `U102` | `TPS54560` | `5 V` (`4.98 V`) `3–5 A` synchronous buck (`+5V_SYS`/`+5V_CTRL`) | Feeds RPi 4 & PCB-02 CIB (`F101 3A`, `F102 2A`) |
| `PCB-01` | `U103` | `INA228` (`0x40`) | Pack voltage/current/power I2C monitor | Kelvin sense `J102` to off-board `0.5 mOhm` shunt `RS1` (`D-08`) |
| `PCB-02` | `A201` | Teensy 4.1 (`TEENSY41`) | Safety & telemetry FSM MCU on 2x24 `Samtec SSW-124-01-T-S` | `3.3 V` logic; `TLV75533` (`+3V3_P`) |
| `PCB-02` | `D202/D205/D206` | `BAT54S` + `PESD5V0S1BB` | Input clamp & ESD protection | Protects Teensy `3.3 V` GPIOs |
| `PCB-02` | `J201` | Molex Micro-Fit 3.0 `43045-1200` (2x6) | Inter-board power & I2C/control harness `W2` to `PCB-01 J105` | 1:1 netlist parity `PASS` |
| `PCB-02` | `J204` | JST-GH 4-pin `BM04B-GHS-TBT` | External `I2C` port (`+3V3_P`, `SCL`, `SDA`, `GND`) | `2.2 kOhm` pull-ups (`design_calcs.txt` I-01/I-02) |
