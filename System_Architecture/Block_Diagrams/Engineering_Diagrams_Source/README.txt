AUSS — Master Engineering Reference Handbook (AUSS-MERH-001 Rev 8.0, 01 Nov 2026)
Editable diagram sources — figure index

Each chapter folder holds the editable SVG (vector; open in Inkscape, Illustrator, draw.io import or any browser)
and the 2400/3300 px PNG used in the handbook. Text in the SVGs is live text, not outlines.

generators/ contains the Python sources that produce every figure (svgkit.py drawing kit, symbols.py schematic
symbols, flowkit.py flowchart kit, figreg.py registry/renderer, figs_*.py one module per chapter group).
To regenerate: python3 -c "import importlib,glob,figreg; [importlib.import_module(f[:-3]) for f in sorted(glob.glob('figs_*.py'))]; figreg.render()"
(requires cairosvg for PNG export; figs_plots.py requires numpy + matplotlib; set OUT in figreg.py / figs_plots.py).

Orientation: L = landscape page in the handbook, P = portrait.

Figure  | O | File (SVG)                                              | Title
1.1     | P | ch01/Fig_1-1_overall_vehicle_electronics.svg            | Overall AUSS vehicle electronics block diagram (selected configuration, Rev 8.0)
1.2     | L | ch01/Fig_1-2_mission_control_c2_architecture.svg        | AUSS Mission Control and End-to-End Command & Control Architecture
2.1     | P | ch02/Fig_2-1_fbd_cb_cg.svg                              | Free-body diagram of the submerged AUSS: centre of buoyancy (CB), centre of gravity (CG) and metacentric separation BG
2.2     | P | ch02/Fig_2-2_surfaced_stability.svg                     | Surfaced stability geometry: keel K, centre of gravity G, centres of buoyancy B and B′, metacentre M and righting arm GZ
2.3     | P | ch02/Fig_2-3_hydrodynamic_fairing.svg                   | Hydrodynamic hull and fairing representation: flooded streamlined fairing over cylindrical pressure vessels, with the fixed SATCOM mast contributing frontal area
2.4     | P | ch02/Fig_2-4_rf_attenuation_seawater.svg                | Plane-wave RF attenuation in seawater versus frequency (computed from Eq. 2.8, σ = 3–5 S/m, εr = 81)
3.1     | P | ch03/Fig_3-1_pressure_hull_section.svg                  | Main pressure-hull cross-section and longitudinal section (Al 6061-T6, hard-anodised)
3.2     | P | ch03/Fig_3-2_mass_properties_workflow.svg               | SolidWorks mass-properties and dummy-water-body workflow for CG, CB and trim
3.3     | P | ch03/Fig_3-3_oring_gland.svg                            | Radial O-ring gland geometry for the 120 mm end-cap: dual 3.53 mm CS glands, extrusion gap and lead-in chamfer
3.4     | P | ch03/Fig_3-4_endcap_tierod.svg                          | Flanged end-cap and 316L tie-rod structural assembly (side elevation)
3.5     | P | ch03/Fig_3-5_vbe_hydraulic.svg                          | Variable Buoyancy Engine hydraulic architecture: reservoir, pump, check valve, solenoid valve, bulkhead fitting and external bladder
3.6     | P | ch03/Fig_3-6_potted_penetrator.svg                      | Cross-section of a potted cable penetrator (hollow anodised-aluminium bolt, face-seal O-ring, epoxy plug)
3.7     | P | ch03/Fig_3-7_radome_mast_assembly.svg                   | SATCOM radome and fixed surfacing-mast assembly (Topology B): GRP radome, RockBLOCK 9603, GNSS patch, conductivity probe, nylon collar and feedline penetrator
4.1     | L | ch04/Fig_4-1_complete_electrical_architecture.svg       | Complete AUSS electrical architecture: power domains, processors, buses and connectors (system level; supply connections shown by net labels)
4.2     | L | ch04/Fig_4-2_pixhawk_port_map.svg                       | Pixhawk 6C connector and pin-out reference for AUSS (pin 1 marked ▲; signal pins 3.3 V, pin-1 VCC +5 V)
4.3     | P | ch04/Fig_4-3_grounding_isolation.svg                    | Grounding and domain-isolation diagram: PDB star point, power ground (PGND) and digital ground (DGND) domains and the PWM signal-ground reference
4.4     | P | ch04/Fig_4-4_esc_signal_isolation.svg                   | Digital-isolator signal interface for Teensy-generated PWM (master §3.4): ISO77x-family isolator with isolated 5 V supply (pin numbers per datasheet — VERIFY)
5.1     | L | ch05/Fig_5-1_power_distribution_propulsion.svg          | AUSS electrical schematic, Sheet 1 of 2: main battery, power distribution, Pixhawk 6C power and propulsion (6 × ESC / T200)
5.2     | P | ch05/Fig_5-2_pixhawk_power_detail.svg                   | Pixhawk 6C power connections: PM02 V3 to POWER1, servo-rail and USB supply rules
5.3     | P | ch05/Fig_5-3_battery_monitoring.svg                     | Battery management and battery-monitoring arrangement: PM02 V3 analog sensing to the Pixhawk and BMS / INA228 state-of-charge path to the Teensy
5.4     | L | ch05/Fig_5-4_power_conditioning.svg                     | Regulated supply input stage: transient suppression, ideal-diode reverse-polarity protection, LC π-filters, synchronous buck, SATCOM reservoir and 3.3 V LDO (master §3.5)
5.5     | P | ch05/Fig_5-5_satcom_power_distribution.svg              | SATCOM / actuator power distribution (SATCOM handbook Diagram 4): battery, BMS, kill switch, fused branches and regulated rails
5.6     | P | ch05/Fig_5-6_pcb_stackup.svg                            | Custom 4-layer FR4 motherboard stack-up (2 oz outer / 1 oz inner)
6.1     | P | ch06/Fig_6-1_controller_comm_flow.svg                   | Controller communication flow between Pixhawk 6C, Raspberry Pi 4, Jetson Orin Nano and Teensy 4.1 (documented links solid; unspecified links dashed)
6.2     | P | ch06/Fig_6-2_vectored_frame.svg                         | Vectored frame (FRAME_CONFIG = 1): thruster positions, motor numbering and AP_Motors6DOF motor factors
6.3     | L | ch06/Fig_6-3_pwm_to_esc.svg                             | Pixhawk 6C I/O PWM OUT to PWM breakout, six Basic ESCs and six T200 thrusters (pin-level)
6.4     | P | ch06/Fig_6-4_pwm_pulse_definition.svg                   | ESC pulse-width definition: 1100 µs full reverse, 1500 µs stop (±25 µs deadband), 1900 µs full forward; 3.3 V pulse level
6.5     | L | ch06/Fig_6-5_sensors_companion_tether_sheet2.svg        | AUSS electrical schematic, Sheet 2 of 2: Pixhawk 6C sensor ports, companion computer and Fathom-X tether communication
6.6     | P | ch06/Fig_6-6_pid_loop.svg                               | Discrete-time PID control loop with integral anti-windup and output clamping (100 Hz, Δt = 0.01 s)
6.7     | P | ch06/Fig_6-7_microros_client_agent.svg                  | micro-ROS client–agent integration: Teensy 4.1 client (static memory, rclc executor) and Jetson micro_ros_agent bridging to the ROS 2 DDS graph
6.8     | P | ch06/Fig_6-8_teensy_firmware_arch.svg                   | Teensy 4.1 firmware architecture: non-blocking loop, micro-ROS executor, sensor inputs, surfacing FSM, SBD job and VBE outputs
7.1     | P | ch07/Fig_7-1_sensor_architecture.svg                    | AUSS sensor architecture: each sensor, its physical host, driver and consumers (selected configuration)
7.2     | P | ch07/Fig_7-2_bar30_i2c.svg                              | MS5837-30BA (Bar30) to Pixhawk 6C I²C interface (straight-through, pin n ↔ pin n)
7.3     | P | ch07/Fig_7-3_ms5837_option_b.svg                        | Option B (CONDITIONAL): bare MS5837-30BA on a custom PCB with 3.3 V LDO and decoupling (ArduSub handbook Sheet 2 inset)
7.4     | P | ch07/Fig_7-4_depth_architecture.svg                     | MS5837-30BA depth-sensor architecture: hydrostatic principle, surface tare and the ArduSub / ROS 2 depth paths
7.5     | P | ch07/Fig_7-5_optical_flow_architecture.svg              | PMW3901 optical-flow measurement architecture: image motion, rotation compensation and range scaling to horizontal velocity (not a DVL)
7.6     | P | ch07/Fig_7-6_flat_port_fov.svg                          | Narrowing of the PMW3901 field of view behind a flat port in water (Snell's law, n ≈ 1.333)
7.7     | P | ch07/Fig_7-7_pmw3901_uart.svg                           | Holybro PMW3901 (UART) to Pixhawk 6C TELEM2 interface (UART crossover) — EXPERIMENTAL
7.8     | P | ch07/Fig_7-8_ping2_uart.svg                             | Blue Robotics Ping2 sonar to Pixhawk 6C TELEM3 via BR-100112 adapter (OPTIONAL, recommended for optical-flow scaling)
7.9     | P | ch07/Fig_7-9_ping2_range_reference.svg                  | Ping2 range-reference arrangement: depth below surface (Bar30) versus altitude above seabed (Ping2) used to scale optical flow
7.10    | P | ch07/Fig_7-10_bno085_architecture.svg                   | BNO085 sensor architecture: orientation, angular-velocity and acceleration fields, covariance check and EKF fusion selection
7.11    | P | ch07/Fig_7-11_bno085_interface.svg                      | BNO085 integration interface to the Jetson Orin Nano (electrical bus, pins, address and supply NOT specified in source — no pin-level schematic drawn)
7.12    | P | ch07/Fig_7-12_covariance_gnss_collapse.svg              | Position covariance growth across a submerged transit and its collapse on the first accepted surface GNSS fix (illustrative, not measured)
8.1     | P | ch08/Fig_8-1_ros2_fusion_architecture.svg               | ROS 2 sensor-fusion and navigation architecture on the Jetson Orin Nano: drivers, topics, robot_localization EKF, Nav2, bridge and MAVROS
8.2     | P | ch08/Fig_8-2_ekf_flow_state_vector.svg                  | EKF state-estimation flow and the 15-element state vector cells updated by each sensor (imu0, twist0, pose0)
8.3     | P | ch08/Fig_8-3_tf_tree.svg                                | ROS 2 TF transformation tree (REP-105): documented transforms solid; map → odom has no documented publisher
8.4     | P | ch08/Fig_8-4_frame_conventions.svg                      | Coordinate-frame conventions: ROS (ENU world, FLU body) versus MAVLink (NED local, FRD body) and the sign mapping applied by MAVROS
8.5     | P | ch08/Fig_8-5_nav2_mavros_architecture.svg               | Nav2 and MAVROS split-navigation architecture: X/Y via Nav2, Z via depth target, merged into one PositionTarget stream for ArduSub GUIDED
9.1     | P | ch09/Fig_9-1_sonar_pipeline.svg                         | Sonar processing pipeline: FLS acoustic image → speckle filter → CFAR → polar-to-Cartesian → PointCloud2 (+ EKF depth) → OctoMap
9.2     | P | ch09/Fig_9-2_polar_to_cartesian.svg                     | Acoustic image to point-cloud geometry: range r and azimuth θ in the FLS fan, Cartesian conversion and the missing elevation angle
9.3     | P | ch09/Fig_9-3_octomap_raycasting.svg                     | OctoMap voxel-grid construction by ray-casting: free voxels along the ray, occupied voxel at the return
9.4     | P | ch09/Fig_9-4_tensorrt_pipeline.svg                      | C++ TensorRT inference pipeline on the Jetson: host pre-processing, device buffers, asynchronous CUDA stream execution and CPU NMS
9.5     | P | ch09/Fig_9-5_yolov8_threat_pipeline.svg                 | YOLOv8 threat-classification pipeline and its mapping into the telemetry threat field and operator alerts
10.1    | P | ch10/Fig_10-1_bimodal_comms.svg                         | Communication architecture: live tether link (development / tethered trials), acoustic link (submerged, low rate), Iridium SBD (surfaced, event messages) and dock Ethernet (bulk offload)
10.2    | P | ch10/Fig_10-2_satcom_topologies.svg                     | SATCOM topology selection: (A) acoustic hop to a surface relay buoy, (B) integrated surfacing mast — SELECTED, (C) expendable message capsule — rejected
10.3    | P | ch10/Fig_10-3_mast_surfaced_attitude.svg                | Topology B surfacing mast in the surfaced attitude: radome clearance ≥ 300 mm above the nominal waterline, mast attachment to the fairing frame and feedline route to the aft end-cap penetrator
10.4    | L | ch10/Fig_10-4_teensy_rockblock_uart.svg                 | Teensy 4.1 to RockBLOCK 9603 UART interface (SATCOM HB Diagram 2): Serial2 at 19 200 Bd 8N1, 3-wire, flow control disabled (AT&K0)
10.5    | L | ch10/Fig_10-5_satcom_hw_interconnection.svg             | SATCOM and VBE hardware interconnection (SATCOM HB Diagrams 1 and 5, reconciled with the selected Pixhawk / ArduSub configuration)
10.6    | P | ch10/Fig_10-6_sbd_handshake_sequence.svg                | RockBLOCK 9603 message-handling sequence: non-blocking AT / +SBDWB / +SBDIX handshake, satellite session, webhook delivery and dashboard broadcast
10.7    | P | ch10/Fig_10-7_satcom_ack_sequence.svg                   | SATCOM message sequence from failsafe trigger to dive release (master §7.4.4): constellation delivery status versus application-level acknowledgement — v2 contract, SPECIFIED, not implemented in v1
10.8    | P | ch10/Fig_10-8_packet_64bit_layout.svg                   | 64-bit (8-byte) bit-packed telemetry layout used by the acoustic frame (master §7.2.2) and the SBD v1 payload (SATCOM HB Ch. 8): bit positions, scaling and little-endian byte order
10.9    | L | ch10/Fig_10-9_lcc_lcc_wpt.svg                           | LCC-LCC resonant compensation network for docking wireless power transfer (85 kHz, master §7.3): topology only — component values not specified in the source
11.1    | P | ch11/Fig_11-1_vbe_working_cycle.svg                     | VBE hydraulic working cycle (SATCOM HB Fig. 6): stages 1–7 from neutral, pumping and ascent to valve opening, oil return and restored buoyancy
11.2    | P | ch11/Fig_11-2_vbe_pump_driver.svg                       | Teensy 4.1 VBE pump-driver circuit (SATCOM HB Diagram 3, stage 1): low-side logic-level MOSFET Q1 switching micro-gear pump MP1 from pin 4
11.3    | P | ch11/Fig_11-3_vbe_solenoid_driver.svg                   | Teensy 4.1 VBE solenoid-driver circuit (SATCOM HB Diagram 3, stage 2): low-side logic-level MOSFET Q2 switching return valve L1 from pin 5
11.4    | P | ch11/Fig_11-4_lowbatt_failsafe_fsm.svg                  | Low-battery failsafe state machine (master §4.7, normative): acknowledgement gate between AWAIT_ACK and DOCK_TRANSIT and the bounded ACK_TIMEOUT bypass
11.5    | P | ch11/Fig_11-5_surfacing_fsm.svg                         | Autonomous surfacing finite-state machine (Listing G.10, validation candidate): source transitions solid, recommended timeouts and fault paths dashed
11.6    | P | ch11/Fig_11-6_surfacing_sequence_timeline.svg           | Surfacing sequence timeline (illustrative, not to scale): depth, actuator states and SBD activity through PATROL → ASCENT → SURFACE_LOCK → TRANSMIT → DIVE
12.1    | L | ch12/Fig_12-1_backend_architecture.svg                  | Cloud backend and Mission Control Dashboard architecture: ingestion endpoints, decoding, persistence, WebSocket broadcast, acknowledgement service, alerting, replay and security boundaries
12.2    | P | ch12/Fig_12-2_payload_v2_byte_map.svg                   | SATCOM payload v2 (master §9.3, specified): byte map of the 26-byte mobile-originated low-battery alert and of the mobile-terminated acknowledgement
12.3    | P | ch12/Fig_12-3_ingestion_persistence.svg                 | Telemetry ingestion and persistence: the rare, flight-critical satellite event stream versus periodic bulk offload, joined by reconciliation
12.4    | P | ch12/Fig_12-4_ack_contract_flow.svg                     | Acknowledgement contract (master §9.3, payload v2): vehicle-side acceptance checks, discard paths for stale and malformed acknowledgements, and disposition codes
12.5    | P | ch12/Fig_12-5_mission_replay.svg                        | Mission replay architecture: reconstruction of a dive from the bulk offload, with the surface GNSS drift jump marked and SBD events reconciled
12.6    | L | ch12/Fig_12-6_dashboard_layout.svg                      | Mission Control Dashboard functional layout (requirements wireframe, not a visual design): module placement and the data-freshness state carried by every value
13.1    | P | ch13/Fig_13-1_software_deployment.svg                   | Software and firmware deployment map: what runs on each processor, the documented version baseline, and the inter-processor links
13.2    | P | ch13/Fig_13-2_network_addressing.svg                    | Network, link and addressing map: documented addresses and ports, and those still to be assigned
14.1    | P | ch14/Fig_14-1_staged_integration_flow.svg               | Staged integration and test flow: each gate depends only on hardware already proven; a failure returns to the troubleshooting tables of the same stage
14.2    | P | ch14/Fig_14-2_gazebo_sitl.svg                           | Gazebo software-in-the-loop (SITL) architecture: hydrodynamic plugins, simulated sensors, the unchanged ROS 2 node graph, and the SATCOM / surface-detection stubs needed to exercise the failsafe
14.3    | P | ch14/Fig_14-3_bench_validation.svg                      | Bench and hardware-in-the-loop validation arrangements documented in the source handbooks (propellers removed for every powered bench test)
15.1    | P | ch15/Fig_15-1_build_sequence.svg                        | AUSS build sequence: the master development roadmap phases mapped to the physical build procedures of Chapter 15 and their hold points
