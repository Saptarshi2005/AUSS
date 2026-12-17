# 02 — Final Essential Electrical Component List (Markdown Summary)

See companion CSV [`02_Final_Essential_Component_List.csv`](02_Final_Essential_Component_List.csv) for machine-readable fields.

## Critical Bus & Interface Rules for Circuit Drawing

1. **Ground & Isolation Topology:**
   - Maintain a **single-point star ground** between high-current propulsion ground (`PDB` / `ESCs` / `Battery B-`) and logic/sensor ground (`FC`, `RPi 4`, `Teensy 4.1`, `I2C`).
   - Do **NOT** connect the `+5V` red BEC wires from the 6 ESCs to the Flight Controller PWM rail (`N-01`); route **PWM Signal + Signal Ground only**.
2. **Strict 3.3 V Logic Safety on Teensy 4.1:**
   - `Teensy 4.1` GPIO, UART, and I2C pins are **3.3 V ONLY and NOT 5 V tolerant**. All external interfaces (e.g., `BNO085`, `BME280`, `INA228`, `Leak Sensor`) must operate at `3.3 V` (`+3V3_P`) or pass through clamp/level-shifting protection (`BAT54S` / `SN74LV1T125` as implemented on `PCB-02 CIB`).
3. **I2C Address Conflict Check (`Bar30` vs `BME280`):**
   - Blue Robotics `Bar30` (`MS5837-30BA`) has a fixed I2C address `0x76`.
   - `BME280` default I2C address is also `0x76` (alternate `0x77`). Keep `Bar30` on the **Flight Controller I2C port** and `BME280` on the **Teensy 4.1 I2C port** (or strap `BME280 SDO` to `+3V3_P` for `0x77`).
4. **USB & Serial Links:**
   - `RPi 4` <-> `Flight Controller`: USB-C/USB-A (or `TELEM1` UART) — primary MAVLink link.
   - `RPi 4` <-> `Teensy 4.1`: USB-Serial (Sc1) or Ethernet/UART (Sc2).
   - `RPi 4` <-> `USB UVC Camera`: Direct USB 2.0 port on RPi 4.
5. **Unpopulated / Deferred Blocks (Scenario 1 & 2):**
   - Omit `Jetson Orin Nano` (`J103`), `VBE` / `PCB-03 VBED` (`J104`), `RockBLOCK 9603` (`J202` pins 1–8), `GNSS` (`J202` pins 9–11), `Waterline Probe` (`J202` pins 13–14), `Ping2`, `Fathom-X`, and `Acoustic/Imaging Sonars` from the active B.Tech prototype schematic (or draw them strictly inside a dashed **"DEFERRED — PHASE 2 / SCENARIO 3"** box).
