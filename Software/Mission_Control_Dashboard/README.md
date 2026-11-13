# AUSS | NAVAL MISSION CONTROL CENTER
### Autonomous Underwater Surveillance Submarine — Engineering Prototype
**Final-Year ECE Project Mission Control & Surveillance Dashboard**

---

## 1. Project Overview

The **AUSS (Autonomous Underwater Surveillance Submarine)** Mission Control Center is a defense-grade, high-fidelity command and surveillance web application designed for a shore-based naval operations center. It provides real-time telemetry monitoring, acoustic/RF communications decoding, interactive tactical mapping with EKF uncertainty, sector-scan sonar rendering, YOLOv8 AI threat classification, battery endurance management, autonomous waypoint planning, and complete technical document inspection.

This system is built directly from the specifications, schematics, and empirical parameters documented in:
* **`UPDATED_MASTER_ENGINEERING_REFERENCE_HANDBOOK.docx`** (9 Chapters, 1,097 paragraphs)
* **`AUSS_Hardware_BOM.xlsx`** (11 Subsystem Sheets & Master Hardware Inventory)
* **Visual Reference Images**:
  * *Ref 1*: 4-panel Naval System & Multi-Sensor UI Layout
  * *Ref 2*: 24V Schematic & Visual Wiring Diagram
  * *Ref 3*: 48V Electronics Architecture & Power Distribution
  * *Ref 4*: 4-Compartment Exploded Submarine Anatomical Layout

---

## 2. Quickstart & Execution

### Prerequisites
* Node.js v18+ or v20+ (Verified on Node v20.18.0)
* npm v9+ (Verified on npm v10.8.2)

### Running the Application
```bash
# 1. Install dependencies (if not already installed)
npm install

# 2. Start the Mission Control Center in development mode
npm run dev

# 3. Access the dashboard in your browser
# URL: http://127.0.0.1:3000/
```

### Production Build
```bash
# Compile TypeScript and bundle optimized production assets
npm run build

# Preview production build locally
npm run preview
```

---

## 3. Operational Modules (14 Distinct Pages)

| Page | Identifier | Module Name | Core Capabilities |
|:---|:---|:---|:---|
| **P.1** | `dashboard` | **Command Dashboard** | Primary ops overview: 3-state hardware status, mission clock, live tactical mini-map, quick telemetry pills, real-time AI threat ticker, audio alarm synthesizer, and emergency mission abort/loiter controls. |
| **P.2** | `telemetry` | **Live Telemetry & Sensor Suite** | 3D attitude (Pitch, Roll, Yaw) with graphic attitude indicator, depth/pressure (Keller 7LD & Bar30), DVL 3-axis bottom velocity, internal hull environment (temp, humidity, leak sensors with immediate red warning), CPU/GPU thermal monitors, and power rail voltages. |
| **P.3** | `map` | **Map & Navigation** | Full-screen interactive Leaflet tactical map with custom dark maritime tiles, vehicle heading marker, 90-min historical track trail, 2σ EKF covariance uncertainty ellipse, waypoint path, geofence corridors, bathymetry cross-section profile under keel, and dual coordinate formats (DD / DDM). |
| **P.4** | `sonar` | **Sonar & Underwater Imaging** | Interactive sector-scan sonar display with animated beam sweep, gain/range adjustments (10m–100m), and color palettes; optical HD camera with AI bounding box overlays; simulated low-light imaging; DVL bottom-track velocity vectors; and explicit demonstration label for uninstalled thermal imaging. |
| **P.5** | `threats` | **AI Threat Detection** | NVIDIA Jetson Orin Nano (Super Dev Kit) YOLOv8n-underwater model specifications (35.0 FPS, 12.5 ms inference latency, FP16 TensorRT), confidence threshold filter slider, filterable threat event log, and human-in-the-loop manual review workflow (`Confirm Hostile`, `Confirm Neutral`, `False Positive`). |
| **P.6** | `power` | **Power & Battery Management** | 4S10P Li-ion battery pack (14.4V nom, 16.8V max, 35Ah / 504Wh), cell voltages, state of charge gauge, discharge curve projection, subsystem power draw breakdown, mission endurance calculator, and interactive **Section 4.7 Failsafe State Machine Simulator** (`ST_NOMINAL` → `ST_LOW_BATT_ASCENT` → `ST_SATCOM_TX` → `ST_AWAIT_ACK` → `ST_DOCK_TRANSIT` → `ST_CHARGING`). |
| **P.7** | `communication` | **Comms & Command Status** | Multi-channel link monitor (Water Linked M64 Acoustic Modem, Long-Range RF/Wi-Fi, RockBLOCK 9603 Iridium SBD SATCOM, Tether), **8-byte acoustic framing bitfield decoder** (§7.2.2), Table 9.1 Mobile-Originated Alert (0x01) and Mobile-Terminated ACK (0x81) payload visualizers, 2s dry-sensor transmission interlock, and command queue. |
| **P.8** | `planner` | **Mission Planner** | Waypoint sequence builder (latitude, longitude, target depth, cruising speed, loiter duration, sensor mode), click-to-add/drag waypoint editing on Leaflet tactical map, pre-loaded mission templates (Harbor Perimeter Patrol, Pipeline Inspection, Trench Bathymetry), geofence boundaries, and safety feasibility verification. |
| **P.9** | `logs` | **Logs & Dive Replay** | Comprehensive event and error log filterable by category and severity; chronological **Dive Replay Scrubber** with variable speeds (1x, 2x, 5x, 10x) allowing scrubbing across past telemetry; log export to JSON and CSV; and engineering error code reference dictionary. |
| **P.10** | `alerts` | **Alerts, Failsafes & Safety** | Active alarm feed with Web Audio tactical alert chimes, silence/mute toggle, severity filters, time-since-trigger counter, safety threshold matrix (Hull Breach, Critical Battery, Comms Loss, Depth Limit, Thruster Stall), emergency command triggers with confirmation dialogs (Emergency Blow Ballast, Immediate Surface, Abort Mission, Safe Loiter), and immutable operator audit logs. |
| **P.11** | `docs` | **Document Library** | Comprehensive technical document archive organized across **all 17 categories** requested in the engineering specifications. Includes document metadata cards, download/external preview links, BOM component viewer, and an **In-App Handbook Reader** containing the full text of all 9 chapters extracted from `UPDATED_MASTER_ENGINEERING_REFERENCE_HANDBOOK.docx`. |
| **P.12** | `circuits` | **Circuit Diagrams & Architecture** | Interactive system architecture diagrams, high-resolution visual reference viewers with zoom/pan for **Ref 2 (24V Schematic)**, **Ref 3 (48V Electronics Design)**, and the **4S10P Standardized BOM**, consolidated 22-component hardware inventory table, and pinout/power rail inspector. |
| **P.13** | `submarine` | **Submarine Digital Twin** | Interactive anatomical model with clickable inspection hotspots across 4 key compartments: Nose Cone (forward sonar/cameras), Forward Sensor Suite, Main Electronics Bay (Jetson Orin Nano, Teensy 4.1, IMU/DVL), Battery Compartment (4S10P Li-ion), and Tail Section (thrusters, actuators). Live telemetry mapping and physical specifications panel. |
| **P.14** | `settings` | **System Configuration & Settings** | **Architectural Decisions & Conflict Resolution Panel** documenting C1 through C15 and all 8 open questions from the BOM, display unit toggles (Decimal Degrees vs. Degrees Minutes Seconds), telemetry update rates, sensor calibration offsets, backend connection parameters (`http://localhost:8000/api/v1/telemetry`), and role-based access control selector. |

---

## 4. Hardware Conflicts (C1–C15) & Open Questions Resolution

In strict accordance with project honesty rules, the dashboard documents all historical schematic discrepancies without silently blending incompatible hardware:

1. **C1 — Main Battery Voltage Bus Discrepancy**: Ref 2 shows 24V; Ref 3 shows 48V; Blue Robotics T200 thrusters have a 20V maximum rating (Handbook §4.3). **Resolution**: Standardized on **4S10P Li-ion (14.4V nominal, 16.8V max)**, with 24V and 48V preserved as selectable alternative configurations in settings.
2. **C2 — Primary SBC Processor**: Reference diagrams listed Jetson Nano (Maxwell GPU); ROS 2 Humble requires Ubuntu 22.04 (JetPack 6), which Nano cannot run. **Resolution**: Upgraded to **NVIDIA Jetson Orin Nano (Super Dev Kit)** with 8GB RAM and Ampere GPU architecture.
3. **C3 — Microcontroller Integration**: Arduino Mega (5V logic, 16 MHz) lacks the processing power and native CAN-FD required for complex marine sensor buses. **Resolution**: Standardized on **Teensy 4.1 (Cortex-M7 @ 600 MHz)** running micro-ROS.
4. **C4 — Propulsion Architecture**: Handbook §4.3 models 2 differential drive thrusters with Variable Buoyancy Engine (VBE); Ref 1 & 2 show 4 BLDC thrusters for 6-DOF vectored maneuvering. **Resolution**: Dashboard supports configurable thruster configurations in System Settings.
5. **C5 — Depth Sensor Selection**: Handbook lists Bar30 (0.2 mbar resolution, 300m depth); BOM lists Keller 7LD (piezoresistive, high precision I2C). **Resolution**: Both sensors integrated redundantly—Keller 7LD as primary navigation depth, Bar30 as internal/external pressure cross-check.
6. **C6 — Acoustic Telemetry Bandwidth**: Water Linked M64 modem operates at 64 bps net throughput. Standard NMEA 0183 strings exceed channel capacity. **Resolution**: Implemented Handbook §7.2.2 8-byte bit-packed acoustic frames (1.00s transmission time).
7. **C7 — SATCOM Transmission Protocol**: RockBLOCK 9603 SBD transmission is physically impossible underwater. **Resolution**: Integrated Handbook Table 9.1 Mobile-Originated Alert (0x01) with mandatory 2-second continuous dry sensor interlock and Mobile-Terminated ACK (0x81) gate before submerging.
8. **C8 to C15 & Open Questions Q1–Q8**: Fully tabulated and explained on **Page 14 (System Configuration)**.

---

## 5. Defense-Style UI/UX Design System

* **Color Palette**:
  * Deep Midnight Navy (`#040711`, `#090e1c`, `#0d1527`, `#121d34`)
  * Tactical Cyan (`#00f0ff` / `#22d3ee`) for active navigation lines, primary status, and telemetry vectors
  * Amber Caution (`#f59e0b`) for advisory states, simulation indicators, and failsafe warnings
  * Alert Red (`#ef4444`) for critical alarms, leak detection, and boundary violations
  * Radar Emerald (`#10b981`) for nominal systems, acoustic telemetry locks, and mission clearance
* **Typography**:
  * Headings & Vehicle Badges: **Orbitron**
  * Numerical Telemetry & Hex Bitfields: **JetBrains Mono**
  * Body & Interactive Controls: **Inter**
* **Audio Synthesis**:
  * Web Audio API synthesized tactical tones (warning double-beep, critical pulsed klaxon, ack confirmation chirp) with global mute switch.

---

## 6. ROS 2 & Live Hardware Integration Pathway

The Mission Control Center supports seamless transition from synthetic simulation to live vehicle hardware:
1. Toggle the **OPERATING MODE** switch in the top header from `SIMULATION` to `LIVE HARDWARE`.
2. The dashboard connects via WebSocket or REST polling to the ROS 2 Web Bridge:
   * **Endpoint**: `http://localhost:8000/api/v1/telemetry`
   * **ROS 2 Topics Subscribed**:
     * `/auss/navigation/odometry` (`nav_msgs/msg/Odometry`)
     * `/auss/sensors/depth` (`sensor_msgs/msg/FluidPressure`)
     * `/auss/sensors/dvl` (`geometry_msgs/msg/TwistWithCovarianceStamped`)
     * `/auss/power/battery` (`sensor_msgs/msg/BatteryState`)
     * `/auss/ai/threats` (`vision_msgs/msg/Detection2DArray`)
     * `/auss/comms/acoustic_frame` (`std_msgs/msg/ByteMultiArray`)
3. When the ROS 2 node is not publishing, the interface displays an honest, prominent **`Not Connected / Awaiting Integration`** status banner.

---
**AUSS Project Team — Final-Year ECE Project**
*Defense Systems & Autonomous Marine Robotics Laboratory*
