# AUSS — Autonomous Underwater Surveillance Submarine

[![Repository](https://img.shields.io/badge/Repository-Private-red.svg)](#)
[![Status](https://img.shields.io/badge/Project%20Status-Design%20Complete%20%7C%20Pre--Fabrication-blue.svg)](#current-development-status)
[![Academic Affiliation](https://img.shields.io/badge/Institution-JIS%20College%20of%20Engineering-orange.svg)](#institutional-context-and-project-team)
[![Department](https://img.shields.io/badge/Department-ECE-green.svg)](#institutional-context-and-project-team)
[![Handbook](https://img.shields.io/badge/Master%20Handbook-Rev%208.0%20(Nov%202026)-purple.svg)](Documentation/Master_Handbook/)
[![License](https://img.shields.io/badge/License-Proprietary%20%2F%20Unpublished%20IP-lightgrey.svg)](#intellectual-property-and-licensing)

> **Verified B.Tech Prototype Baseline (17 Dec 2026 Clean-Up):** This repository has been audited and cleaned to reflect **only** the verified B.Tech AUSS functional prototype (`Scenario A: ₹2,28,836.50` incl. 5% contingency; enhanced `Scenario B: ₹2,99,633.37`). Historical **AUSD** documents, corporate CSR/DPR packages, 24V/48V Arduino Mega schematics, and the inflated ₹20,08,295 Rev B procurement rollup have been archived outside the active workspace. Start with [AUSS_Authoritative_Document_Index.md](Budget%20Audit%20and%20Cost%20Optimization/AUSS_Authoritative_Document_Index.md), [AUSS_Final_Verified_Procurement_BOM.xlsx](Budget%20Audit%20and%20Cost%20Optimization/AUSS_Final_Verified_Procurement_BOM.xlsx), and [Gemini Circuit Diagram Reference/README.md](Gemini%20Circuit%20Diagram%20Reference/README.md).
>
> **Latest Repository Sync (01 Jan 2027 — 317 Verified New Files):** Added the **Rev R3.2 Mechanical Design & Construction Package** ([`Hardware/Mechanical_Design/R32_Complete_Mechanical_Package/`](Hardware/Mechanical_Design/R32_Complete_Mechanical_Package/)), **R3.2-KIT Modular 3D-Printable Internal Chassis** ([`Hardware/3D_Models/AUSS 3D Print/`](Hardware/3D_Models/AUSS%203D%20Print/)), **EPDB Fabrication Gerber Archive** (`Board_01_EPDB/Fabrication/Gerber.zip`), **Electrical Diagram Verification & Final Procurement Audit** ([`Hardware/Electrical_Verification_and_Procurement/`](Hardware/Electrical_Verification_and_Procurement/)), **ACMESGA 2K27 Conference Research Paper Package** ([`Documentation/Research_Papers/ACMESGA_2K27_Research_Paper/`](Documentation/Research_Papers/ACMESGA_2K27_Research_Paper/)), **Made in JIS Funding Submission** (`Scenario B`), and **Scenario A/B Corporate Sponsorship & Funding System** ([`Documentation/Grant_Proposals_and_Pitch/`](Documentation/Grant_Proposals_and_Pitch/)).

---

## 1. Project Title & Overview

**Full Project Title:** Architecture, Embedded Control, and Telemetry Integration of an Autonomous Underwater Surveillance Submarine (AUSS)

The **Autonomous Underwater Surveillance Submarine (AUSS)** is an advanced, multi-disciplinary engineering project developed within the Department of Electronics and Communication Engineering at JIS College of Engineering. Engineered specifically for persistent, GPS-denied underwater operations, AUSS combines hovering-capable vectored propulsion, variable-buoyancy energy-efficient surfacing, dual-domain edge intelligence, and bi-modal (acoustic and Iridium SATCOM) telemetry.

This repository serves as the centralized engineering repository for the entire lifecycle of the AUSS platform, consolidating hardware schematics, mechanical specifications, firmware, ROS2 software, Mission Control Center web applications, simulation datasets, research manuscripts, and institutional project documentation.

---

## 2. Problem Statement

Harbour, coastal, and littoral security requires sustained underwater monitoring to detect unauthorized sub-surface incursions, inspect marine infrastructure, and track environmental anomalies. Existing commercial solutions present critical operational bottlenecks:

1. **Remotely Operated Vehicles (ROVs):** Highly maneuverable and hovering-capable, but tethered to support vessels, severely limiting operating range, operational stealth, and deployment flexibility.
2. **Autonomous Underwater Gliders:** Capable of long-endurance ocean transit via buoyancy engines, but lack precise 6-DoF station-keeping, rapid trajectory adjustments, and high-bandwidth close-proximity payload delivery.
3. **High-End Autonomous Underwater Vehicles (AUVs):** Torpedo-style AUVs possess long survey ranges but cannot hover at low or zero forward speed, and cost hundreds of thousands of dollars, making multi-vehicle deployments cost-prohibitive.
4. **Subsea Communication Blackouts:** High-frequency RF signals attenuate within millimeters of water, stranding subsea platforms without positioning updates or telemetry unless specialized surface gateway buoys are maintained.

---

## 3. Project Objectives

The AUSS project addresses these operational challenges through a modular, cost-engineered architecture based on commercial-off-the-shelf (COTS) components and rigorous systems engineering:

- **6-DoF Hover and Maneuverability:** Implement a multi-thruster vectored propulsion arrangement supporting independent surge, sway, heave, roll, pitch, and yaw control.
- **Energy-Efficient Depth Control:** Integrate a Variable Buoyancy Engine (VBE) to enable static neutral buoyancy and low-power surfacing without thruster reliance.
- **Dead-Reckoning Navigation in GPS-Denied Environments:** Fuse a 9-DOF Inertial Measurement Unit (IMU) with a Doppler Velocity Log (DVL) via an Extended Kalman Filter (EKF).
- **Real-Time Edge Artificial Intelligence:** Execute lightweight deep-learning computer vision models (YOLOv8) on an embedded edge computing processor for subsea object detection.
- **Bi-Modal Surface and Subsea Telemetry:** Combine short-range underwater acoustic communications with global Iridium Short Burst Data (SBD) satellite uplinks upon surfacing.
- **Integrated Command & Control (C2):** Provide a real-time Mission Control Dashboard for mission planning, telemetry visualization, system health diagnostics, and emergency override.

---

## 4. Key Features & Intended Capabilities

- **Vectored BLDC Propulsion:** High-thrust brushless DC underwater motors paired with bi-directional Electronic Speed Controllers (ESCs).
- **Active Variable Buoyancy:** Solenoid-actuated or piston-driven oil displacement system providing fine buoyancy trimming and passive emergency positive buoyancy.
- **Dual-Processor Computing Architecture:**
  - High-Level: NVIDIA Jetson Orin Nano for ROS2, SLAM, image processing, and threat classification.
  - Low-Level: Teensy 4.1 microcontroller (600 MHz ARM Cortex-M7) handling high-rate discrete-time PID flight control loops, sensor polling, and hardware failsafe state machines.
- **ArduSub / Pixhawk Compatibility:** Dual-option low-level control pathway supporting Pixhawk hardware running ArduSub firmware alongside custom Teensy firmware.
- **Sensor Suite:** 9-DOF IMU (VectorNav VN-100 / BNO085), Doppler Velocity Log (Water Linked DVL A50), high-resolution pressure/depth sensor (Keller / Bar30), internal temperature/humidity environmental monitors, and forward-looking optical camera.
- **Failsafe Surfacing Sequence:** Automated hardware watchdog that triggers VBE buoyancy purging and surfaces the vehicle upon low battery voltage, loss of telemetry, or internal pressure anomalies.

---

## 5. System Architecture

AUSS utilizes a hierarchical, distributed embedded architecture divided into clear functional layers:

```mermaid
flowchart TD
    subgraph Sensors ["Sensors & Perception"]
        IMU["9-DOF IMU (VN-100 / BNO085)"]
        DVL["Doppler Velocity Log (DVL A50)"]
        DEPTH["Bar30 Depth / Pressure Sensor"]
        CAM["Subsea Optical Camera"]
        ENV["Internal Hull Temp / Humidity"]
    end

    subgraph Compute ["Dual-Processor Embedded Compute"]
        TEENSY["Low-Level MCU: Teensy 4.1\n- Real-Time PID Loops\n- PWM Thruster Control\n- Sensor Polling & Safety FSM"]
        JETSON["High-Level Compute: Jetson Orin Nano\n- Ubuntu 22.04 LTS + ROS2 Humble\n- EKF Navigation & SLAM\n- YOLOv8 Object Classification"]
    end

    subgraph Actuation ["Propulsion & Buoyancy"]
        ESCS["Bi-Directional ESCs"]
        THRUSTERS["Brushless Underwater Thrusters"]
        VBE["Variable Buoyancy Engine (VBE)\n- Solenoid Valve Driver\n- Oil Bladder / Pump"]
    end

    subgraph Comms ["Bi-Modal Telemetry"]
        ACOUSTIC["Subsea Acoustic Modem (Seatrac)"]
        SATCOM["Iridium 9603 SBD (RockBLOCK)"]
        WIFI["Surface WiFi / Ethernet Tether"]
    end

    subgraph Ground ["Mission Control Center (C2)"]
        DASH["Mission Control Web Dashboard\n- React + TypeScript + Vite\n- FastAPI Python Backend\n- Telemetry Stream & Three.js 3D Visualizer"]
    end

    Sensors -->|SPI / I2C / UART| TEENSY
    CAM -->|CSI / USB 3.0| JETSON
    DVL -->|Ethernet / UART| JETSON
    TEENSY <-->|High-Speed UART / ROS2 Micro-XRCE| JETSON
    TEENSY -->|PWM| ESCS --> THRUSTERS
    TEENSY -->|Relay / Driver| VBE
    JETSON <-->|RS-232 / UART| ACOUSTIC
    JETSON <-->|AT Commands / UART| SATCOM
    JETSON <-->|TCP/IP / WebSocket| WIFI
    WIFI <--> DASH
    SATCOM -.->|Iridium Satellite Network| DASH
    ACOUSTIC -.->|Acoustic Link| DASH
```

---

## 6. Hardware Architecture & Electronics

The hardware stack is documented in detail in the [Master Engineering Reference Handbook](Documentation/Master_Handbook/AUSS_Final_Master_Engineering_Handbook.pdf) and the [Final Master BOM](Hardware/BOM_and_Procurement/AUSS_Final_Master_BOM.xlsx).

### Key Subsystems:
- **Compute Stack:** NVIDIA Jetson Orin Nano Developer Kit + Teensy 4.1 development board.
- **Flight Controller Alternative:** Pixhawk 4 / 6C running ArduSub firmware for standard mission mode execution.
- **Power Architecture:**
  - Primary Battery: High-discharge 4S / 6S Lithium-Polymer (LiPo) pack (14.8V – 22.2V nominal).
  - Main Power Bus: 24V bus supplying ESCs and thruster bank.
  - Regulated Logic Rails: Synchronous buck regulators providing 5V (5A) for MCU and sensors, and 12V (5A) for Jetson Orin Nano.
  - Protection: Transient Voltage Suppressors (TVS), reverse-polarity Schottky diodes, and opto-isolated signal paths separating power MOSFETs from digital logic.
- **Custom Wiring & Power PCB:** Custom 4-layer power-conditioned distribution board ensuring strict ground separation between high-current propulsion return and sensitive analog sensor grounds.

---

## 7. Software Architecture

### Low-Level Firmware (Embedded MCU)
- **Primary Source:** [`Software/Embedded_Systems/Arduino_Mega_Firmware/meaga_code_for_AUSD.ino`](Software/Embedded_Systems/Arduino_Mega_Firmware/meaga_code_for_AUSD.ino)
- **Features:**
  - Multi-rate scheduling loop for IMU acquisition, depth calculation, and motor PWM updates.
  - Discrete-time PID flight stabilization for pitch, roll, yaw, and depth hold.
  - Command interpreter parsing telemetry packets and safety override commands.
  - Autonomous safety watchdogs monitoring battery cutoff, water ingress, and heartbeat loss.

### High-Level Robotics Software (ROS2 Pipeline)
- Operating System: Ubuntu 22.04 LTS (Jammy Jellyfish).
- Framework: ROS2 Humble Hawksbill.
- Perception: YOLOv8 model quantized with TensorRT for target identification and classification.
- State Estimation: `robot_localization` package running Extended Kalman Filter (EKF) combining IMU angular rates, linear accelerations, and DVL bottom-track velocity vectors.
- Telemetry Bridge: Micro-XRCE-DDS agent interfacing Teensy low-level states to ROS2 topics.

---

## 8. Sensors & Instrumentation

| Sensor | Model / Interface | Purpose |
|---|---|---|
| **Inertial Measurement Unit (IMU)** | VectorNav VN-100 / Bosch BNO085 (SPI / I2C) | 9-DOF orientation, angular rate, and acceleration estimation |
| **Doppler Velocity Log (DVL)** | Water Linked DVL A50 (Ethernet / UART) | 3D acoustic bottom-tracking velocity in GPS-denied depths |
| **Depth / Pressure Sensor** | Keller / Blue Robotics Bar30 (I2C) | Hydrostatic depth calculation accurate to ±2 mm water column |
| **Optical Camera** | Sony IMX sensor / Low-light USB subsea camera | Forward obstacle avoidance and real-time vision telemetry |
| **Internal Environment** | Sensirion SHT31 (I2C) | Internal hull temperature and relative humidity leak detection |
| **Current / Voltage Monitor** | Hall-effect current sensor (Analog / I2C) | Battery state-of-charge, power consumption, and draw tracking |

---

## 9. Propulsion, Buoyancy & Mechanical Design

### Propulsion System
- **Configuration:** 6-DoF or 8-thruster vectored configuration capable of zero-radius turns, lateral crabbing, and precision station-keeping.
- **Actuators:** Brushless DC underwater thrusters (T200-class) paired with 30A–45A bi-directional ESCs flashed with custom motor firmware.

### Variable Buoyancy Engine (VBE)
- **Operational Principle:** Electromechanical pump moving non-compressible hydraulic fluid into an external compliant bladder, modulating vehicle displacement without requiring propellant or compressed gas.
- **Surfacing Safeguard:** Fail-open solenoid valve connected to a high-pressure spring-return circuit, ensuring positive buoyancy upon total electrical power loss.

### Mechanical Pressure Hull
- **Enclosure:** Cast acrylic / 6061-T6 hard-anodized aluminum cylindrical pressure hull rated for shallow-to-medium coastal operating depths.
- **End-Caps & Sealing:** CNC-machined aluminum end-caps fitted with dual radial O-rings and face seals ([Mechanical Reference Guide](Hardware/Mechanical_Design/What_is_a_Face_Seal.docx)).
- **Cable Penetrators:** Wet-mateable or potted aluminum penetrators preventing water ingress along wiring harnesses.

---

## 10. Communication & Telemetry

### 1. Submerged Mode: Acoustic Telemetry
- Transceiver: Seatrac / Blueprint Subsea acoustic modem.
- Protocol: Low-frequency acoustic packet transmission exchanging critical vehicle status, depth, battery voltage, and emergency commands over ranges up to 1–2 km.

### 2. Surface Mode: Satellite Telemetry (SATCOM)
- Transceiver: RockBLOCK 9603 (Iridium Short Burst Data modem).
- Protocol: Direct AT-command interface communicating with the Iridium low-Earth orbit satellite constellation.
- Operational Role: When the vehicle surfaces, it transmits compressed GPS coordinates, mission completion reports, or anomaly alarms to global endpoints ([SATCOM Integration Guide](System_Architecture/Integration_Documentation/AUSS_SATCOM_Integration_Handbook.pdf)).

### 3. Dockside / Development Mode: High-Speed RF & Tether
- High-bandwidth 2.4 GHz / 5.8 GHz WiFi link and dry tether Ethernet for firmware flashing, rosbag recording, and real-time camera feed streaming.

---

## 11. Mission Control Dashboard

The repository includes a modern Command and Control (C2) web application located in [`Software/Mission_Control_Dashboard/`](Software/Mission_Control_Dashboard/):

- **Frontend:** React 18, TypeScript, Vite, Tailwind CSS, Lucide icons, independent panel scrolling, and tactical cross-browser scrollbar controls.
- **3D Telemetry:** Three.js-powered real-time 3D vehicle attitude indicator (pitch, roll, yaw visualization).
- **Geospatial Mapping:** Leaflet / OpenStreetMap integration displaying vehicle surface coordinates, planned waypoints, and acoustic tracking vectors.
- **Dual-Backend Support:**
  - **FastAPI Python Backend:** Serving high-performance async REST APIs, WebSocket streaming endpoints (`/api/v1/telemetry/ws`), and SQLite mission storage.
  - **Native XAMPP PHP & MySQL Backend (`api/`):** Dedicated Apache/PHP REST API with Server-Sent Events (SSE) streaming (`api/telemetry.php?stream=1`), MySQL persistence (`storage/auss_mysql_schema.sql`), `.htaccess` routing, and one-click deployment scripts (`DEPLOY_TO_XAMPP.sh`, `DEPLOY_TO_XAMPP.bat`).
- **Simulation & Testing:** Built-in mock telemetry generators supporting both FastAPI and PHP simulation control endpoints for complete offline validation without hardware.

---

## 12. Repository Directory Structure

```
AUSS/
├── README.md                                     # Primary engineering handbook & repository overview
├── MIGRATION_MANIFEST.md                         # Detailed file inventory and migration traceability
├── .gitignore                                    # Multi-stack Git ignore rules
├── .gitattributes                               # Line ending normalization & Git LFS tracking rules
│
├── Budget Audit and Cost Optimization/           # Authoritative index, verified BOM & sync audit log
├── Gemini Circuit Diagram Reference/             # Curated prototype architecture & component index
│
├── Documentation/                                # Formal technical & academic documentation
│   ├── Master_Handbook/                          # Master Reference Handbook (Rev 8.0) & addenda
│   ├── Research_Papers/                          # IEEE LaTeX manuscript, templates & ACMESGA_2K27_Research_Paper/
│   ├── Technical_Reports/                        # Phase I/II progress reports, viva points & technical docs
│   ├── Presentations/                            # Evaluation decks, technical briefings & leadership deck
│   ├── Grant_Proposals_and_Pitch/                # Made_in_JIS_Funding_Submission/ & Corporate_Sponsorship_and_Funding_Research/
│   ├── Official_College_Documents/               # MoMs, institutional applications & approvals
│   ├── Progress_Reports/                         # Official progress reports
│   ├── Project_Consolidation/                    # Revision logs & consolidation records
│   ├── Publication_Strategy/                     # Target venue analysis & strategy notes
│   └── Thesis_and_Dissertation/                  # Preliminary thesis drafts & reports
│
├── System_Architecture/                          # Complete architectural blueprints & integration guides
│   ├── Block_Diagrams/                           # 176 high-resolution engineering diagrams (Ch01–Ch14 PNG/SVG)
│   ├── Diagrams/                                 # Repaired concept derivatives & audited Gemini source diagram
│   ├── System_Design/                            # Architecture schematics & UI concept design notes
│   └── Integration_Documentation/                # BNO085 ROS2 guide, SATCOM handbook, ArduSub installation guide
│
├── Hardware/                                     # Physical, electrical & mechanical engineering files
│   ├── 3D_Models/                                # R31/R32 CAD models, modular parts & AUSS 3D Print/ (R3.2-KIT chassis)
│   ├── BOM_and_Procurement/                      # Historical BOM archive (kept remote-only for traceability)
│   ├── CAD_Design/                               # Blender concept source & Rev 3 CAD review extracts
│   ├── Electrical_Verification_and_Procurement/  # 17–19 Dec 2026 diagram audit, corrected wiring & verified procurement
│   ├── Mechanical_Design/                        # Face seal notes & R32_Complete_Mechanical_Package/ (DWG-001..008, CAD, calcs)
│   └── PCB_Design/                               # KiCad Rev A PCB packages & Board_01_EPDB fabrication Gerber.zip
│
├── Software/                                     # Source code for mission applications
│   └── Mission_Control_Dashboard/                # Full-stack React + FastAPI + XAMPP PHP Mission Control Center
│
├── Simulation/                                   # Simulation models & analytical calculations
│   └── Simulation_Results/                       # Power vs. endurance curves and hydrodynamic analytical results
│
├── Testing_and_Validation/                       # Pre-fabrication review extracts
├── Images_and_Media/                             # High-resolution 3D hull renders and concept imagery
└── References/                                   # Academic literature & cited marine engineering papers
```

---

## 13. Technologies & Development Tools

- **Programming Languages:** C / C++ (Embedded Arduino & Teensy), Python 3.10+ (FastAPI, ROS2, ML inference), TypeScript / JavaScript (Dashboard frontend), LaTeX (Academic publishing).
- **Frameworks & Libraries:** ROS2 Humble, OpenCV, PyTorch, YOLOv8, React 18, Vite, Tailwind CSS, Three.js, Lucide React, FastAPI, Uvicorn, SQLite.
- **CAD & Simulation Tools:** SolidWorks / Fusion 360 (Mechanical hull), KiCad (Schematics and PCB routing), MATLAB / Simulink (Hydrodynamic simulation).
- **Embedded Toolchains:** Arduino IDE / PlatformIO, Teensyduino, ArduSub / QGroundControl, Micro-XRCE-DDS.
- **Hardware Interfaces:** I2C, SPI, UART / RS-232, RS-485, PWM, USB 3.0, Gigabit Ethernet.

---

## 14. Testing, Validation & Current Development Status

In adherence to scientific integrity and rigorous engineering practices, the operational status of all subsystems is explicitly classified below:

| Subsystem / Capability | Engineering Status | Verification Method |
|---|---|---|
| **Mechanical Hull & Hydrodynamics** | Design Complete (Rev R3.2) | Engineering blueprints (DWG-001..008), R3.2-KIT manifold STL verification (23/23 watertight), analytical calculations |
| **Power Distribution & Circuit Schematics** | Design Audited (Pre-Fab) | 17 Dec 2026 electrical diagram audit, corrected wiring & PCB grounding diagrams, Board_01_EPDB Gerber export (`Gerber.zip`) |
| **Embedded Flight Control Firmware** | Implemented (Benchtop) | Unit testing on development boards, mock sensor injection |
| **ROS2 Navigation & SLAM Pipeline** | Architecture Specified | Simulated node graph, mathematical EKF modeling, message definition |
| **Mission Control Web Dashboard** | Operational (Offline Sim) | Validated via FastAPI / PHP backends, synthetic telemetry streams, and mock data |
| **Research Documentation** | Manuscript Packages Prepared | IEEE LaTeX manuscript + ACMESGA 2K27 conference manuscript package (analytical & CAD-based; no sea-trial claims) |
| **Physical Prototype Fabrication** | Awaiting Fabrication | Components specified in verified Scenario A/B procurement lists; Made in JIS application submitted (awaiting outcome) |
| **Underwater Tank / Field Testing** | Planned (Not Yet Conducted) | Requires physical vehicle assembly, pressure chamber testing, and pool trials |

> **Notice:** The AUSS vehicle has **not yet completed submerged underwater sea trials**. All performance metrics (depth rating, endurance curves, acoustic range) represent analytical models, component specifications, and benchtop software simulations.

---

## 15. Future Development Roadmap

1. **Phase 1 (Completed):** Complete engineering specification, 225-page Master Handbook (Rev 8.0), IEEE research manuscript, patent drafting, and Mission Control Dashboard.
2. **Phase 2 (In Progress):** Institutional grant procurement, component ordering from Master BOM Rev. B, and custom PCB fabrication.
3. **Phase 3 (Planned):** Physical hull assembly, pressure seal hydrostatic testing in dry and submerged chambers, and sensor bench calibration.
4. **Phase 4 (Planned):** In-pool testing for buoyancy engine balancing, PID attitude tuning, and acoustic modem packet verification.
5. **Phase 5 (Planned):** Open-water autonomous mission trials with active Iridium satellite surface reporting.

---

## 16. Institutional Context & Project Team

This project is conducted as an undergraduate Capstone / Final-Year Engineering Project within:

- **Institution:** JIS College of Engineering, Kalyani, Nadia, West Bengal, India.
- **Department:** Department of Electronics and Communication Engineering (ECE).
- **Academic Cycle:** B.Tech (2023–2027).
- **Project Guide & Head of Department:** Dr. Moumita Pal.
- **Project Team Members:**
  - Saptarshi Majumder (Lead Student Engineer, Roll No. 123231202072)
  - Sneha kumari Shaw
  - samridhya Das
  - Debanjan Biswas
  - Ayantika Biswas 

---

## 17. Intellectual Property & Licensing

- **Patent Status:** Indian Patent Application (Form 2 Complete Specification) titled *"Autonomous Underwater Surveillance Drone (AUSD)"*, JIS College of Engineering.
- **Intellectual Property Protection:** All designs, schematics, source code, manuscripts, and documentation contained herein are the proprietary intellectual property of the authors and JIS College of Engineering.
- **License:** **All Rights Reserved.** No open-source license is granted for public redistribution or commercial exploitation without prior written consent from the rights holders.
