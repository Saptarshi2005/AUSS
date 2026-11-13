---
title: "AUSS IEEE Manuscript — Research Verification Report"
subtitle: "Evidence classification for every technical claim in AUSS_IEEE_Manuscript.pdf (20 pages)"
author: "Prepared for Saptarshi Majumder, Ambassador of the AICTE IDEA Lab JISCE"
date: "2 November 2026"
geometry: margin=2cm
fontsize: 10pt
mainfont: "DejaVu Serif"
---

# 1. Purpose and evidence classes

This report tells you, claim by claim, what evidence stands behind the manuscript, so that nothing is submitted as stronger than it is. It is not part of the 20-page manuscript.

| Class | Meaning in this report |
|---|---|
| **H** — Handbook | Stated in the AUSS Master Engineering Reference Handbook Rev. 8.0 (AUSS-MERH-001), with its status label (CONFIRMED, CONDITIONAL, EXPERIMENTAL, VERIFY, TBD, SPECIFIED …) |
| **L** — Literature | Supported by an external reference; verification method given in Section 9 |
| **A** — Analytical | Closed-form evaluation in `analysis/auss_analysis.py`; results in `analysis/results.json` |
| **C** — Computational | Numerical simulation, Monte-Carlo run or executed software test performed for this manuscript, with stated assumed parameters |
| **D** — Desk check | Software logic check reported in the handbook (PC execution, scripted modem, test client); not a hardware test |
| **E** — Experimental | Hardware measurement. **No class-E evidence exists.** All handbook test logs (Appendix K: T1–T8, SATCOM/VBE tests 1–10, failsafe stages 1–5, pressure tests) are empty |

# 2. Claims supported directly by the handbook (class H)

| Manuscript claim | Handbook location | Status carried |
|---|---|---|
| Rev. 8.0 configuration: Pixhawk 6C/ArduSub 4.7.x, Pi 4/BlueOS, Jetson Orin Nano, Teensy 4.1, RockBLOCK 9603, 6×T200 vectored, Bar30, BNO085, PMW3901, Ping2, Fathom-X | Table 1.2, §1.4 | As in Table II of the manuscript |
| Superseded items (VN-100, DVL A50, BNO055, 2-thruster drive, Teensy PWM, Swarm M138, Topologies A/C) | Table 0.2 | Mentioned only as superseded (Table II footer) |
| Processor responsibilities; failsafe on Teensy because Jetson most likely to brown out | Table 6.1, §11.5 | CONFIRMED (allocation) |
| Unspecified links MH-EVR-02, -03, -06 | §6.1, §7.2.7, App. I | OPEN |
| 77 open register items (12 Critical, 31 High, 28 Medium, 6 Low) | App. I, Table I.5 (counted) | — |
| Engineering targets: neutral buoyancy, 100 m / 150 m proof, >18 h, >95 % at 30 FPS, <1 m (DVL-era) | Table 1.1 | Targets, not results |
| Hull ID 120 mm, wall 5 mm, L 400 mm, Al 6061-T6, σy 276 MPa, 0.65 mm yield-only sizing | §3.1.1 | Design values |
| Gland: CS 3.53 mm, width 4.75 mm, depth 2.83 mm, groove root 114.24 mm, clearance 0.10 mm | §3.2.2 | VERIFY (O-ring ID) |
| T200 144 A vs PM02 60 A; MOT_BAT_CURR_MAX example 55 A | §5.2–5.3 | MH-EVR-09 OPEN |
| Hotel-load estimates (Jetson 12 W, sonars 5/10 W, lights 9 W, etc.) | Tables 5.1–5.2 | Engineering estimates |
| Candidate pack 4S10P INR18650-35E, 504 Wh, 403 Wh usable | §5.1 (MH-EVR-07) | TO VERIFY |
| AP_Motors6DOF vectored factor table | Table 6.2 | VERIFY (MH-EVR-35) |
| PID form, 100 Hz, ±25 µs deadband, 1100/1500/1900 µs | §6.3, §6.6 | Background / CONFIRMED (PWM) |
| Two-estimator architecture; ekf.yaml (30 Hz, covariances 0.01/0.05/0.01) | §8.1–8.5, App. F | Validation candidate |
| type_mask 2019 discarded; 1479 recommended; double sign inversion | §8.8 (NAV-EVR-16/18) | CRITICAL, desk-checked fix |
| PMW3901 42° FOV, ≥80 mm, flat-port refraction, scaler −250 | §7.3 | EXPERIMENTAL |
| Telemetry v1 bit allocation; scaling; checksum; test vectors | §10.9, App. H | Implemented (desk-checked) |
| SBD AT sequence; raw-byte defect SAT-EVR-01 | §10.6–10.8 | CRITICAL |
| VBE architecture; pump 15 bar, 50–200 mL/min, reservoir 0.8–1.0 L, ≈0.7 L emergence | §3.4, §11.1–11.2 | Quote / estimate (VERIFY) |
| FSM constants: 0.2 m surface threshold, 1 s debounce, 5 s stabilise, 120 s ascent/dive timeouts, 5 m patrol, 5×20 s retries | Listing G.10, §11.6 | Validation candidate |
| Master low-battery sequence; 6×120 s; ACK contract (MT 0x81, CRC, seq, HMAC) | §11.5, §12.5 | SPECIFIED, not implemented |
| Webhook: HTTP 200 within 3 s, 14 retries | §12.4, Table 12.4 | Verified in handbook from vendor docs |
| Thermal bracket (gap pad ≥6 W/mK, 100×80×5 mm plate) | App. A item B-32 | REQUIRED (BOM) |

# 3. Claims supported by external literature (class L)

| Claim | Reference(s) in manuscript |
|---|---|
| AUV roles, design and control challenges | Wynn 2014; Yuh 2000; Sahoo 2019 |
| Hover-capable research AUVs | Ribas 2012 (Girona 500); Carreras 2018 (Sparus II) |
| ROV-to-AUV conversion, BlueROV2 benchmark | Willners 2021; von Benzon 2022 |
| Glider buoyancy engines and surfacing telemetry | Webb 2001; Eriksen 2001; Sherman 2001 |
| Variable-buoyancy systems | Tangirala & Dzielski 2007; Worall 2007 |
| Navigation taxonomy, DVL dominance, unbounded DR covariance | Paull 2014 |
| Kalman / EKF, robot_localization | Kalman 1960; Moore & Stouch 2016 |
| Flat-port refraction | Treibitz 2012 |
| FLS classification and mosaicing | Valdenegro-Toro 2016; Hurtós 2015 |
| Absorption, sound speed, sonar equation | Francois & Garrison 1982; Thorp 1967; Medwin 1975; Urick 1983 |
| CFAR | Rohling 1983 |
| OctoMap log-odds | Hornung 2013 |
| Acoustic communication limits | Stojanovic & Preisig 2009; Akyildiz 2005 |
| RF attenuation in seawater | Al-Shamma'a 2004 |
| ROS 2, Nav2, simulators, Pixhawk lineage | Macenski 2022, 2020; Manhães 2016; Zhang 2022; Meier 2012 |
| 6-DOF model, control allocation | Fossen 2011; Johansen & Fossen 2013 |
| Shell buckling, plates, thick cylinders | Windenburg & Trilling 1934; Timoshenko & Gere 1961; Young et al. (Roark) 2012 |
| Anti-windup | Åström & Hägglund 2006 |
| T200 and Ping2 specifications | Blue Robotics product pages (fetched 2 Nov 2026) |
| Pixhawk 6C, ArduSub, RockBLOCK, Iridium AT commands, Bar30/MS5837, Teensy, REP-103, IPC-2221B, Parker O-ring handbook | Manufacturer / standards documents (URLs as listed in handbook App. L) |

# 4. Analytical results (class A)

All of these come from `analysis/auss_analysis.py`; the key in brackets is the field in `results.json`.

* Hydrostatics: 1.005 / 1.508 MPa at 100 / 150 m; hull displacement 5.31 L → 53.4 N; tube mass 2.12 kg.
* Hull: thin-wall hoop 12.6 MPa; Lamé hoop −13.6 MPa; axial −6.80 MPa; von Mises 11.8 MPa; yield SF 23.5 / 15.6 [`SF_yield_*`].
* Buckling: long tube 9.90 MPa; Windenburg–Trilling 17.6 MPa; SF 17.6 / 11.7; 0.65 mm wall collapses at 24 kPa / 117 kPa; minimum wall for SF 3 is 2.43 mm (W–T) or 3.33 mm (long tube).
* Compressibility: hull −3.89×10⁻⁴ vs seawater +4.30×10⁻⁴ at 100 m → +0.002 N.
* End-cap: 11.4 kN axial; minimum thickness 7.0 mm (simply supported) / 5.4 mm (clamped). Tie-rods: 1.13 kN per bar → 14.1 MPa in 4×M6.
* O-ring: squeeze 18.4 %, fill 71.5 %, ID 108.8–112.0 mm for 2–5 % stretch.
* Propulsion: ideal disc power 121 W, η₀ = 0.31; surge capacity 113.7–145.6 N; heave 103 N; 804 W available at 55 A; 93.6 N current-limited surge; u_max 1.35–4.27 m/s; propulsion power bands; Re 3×10⁵–1.2×10⁶.
* Mixer: rank 5, pitch column zero, orthogonal columns, horizontal singular values {2,2,2}, null vector (1,1,1,1).
* Pitch requirement example: BG ≥ 108 mm per 100 N weight (F_x 93.6 N, h_T 20 mm, θ_max 10°).
* Energy: hotel loads 49.6 / 75.9 W; endurance 8.1 / 5.3 h with no propulsion; 18 h needs 1.71 kWh (2.16 kWh with 20 W propulsion); sensitivity around the 3.08 h reference.
* Protection: F1 ≥ 60.1 A continuous (≈75 A rating at 0.8 derating); 0.18 V drop for a 1 m loop of 10 AWG at 55 A; IPC-2221 widths 12.7 / 33.1 mm.
* Thermal: R_wall 1.9×10⁻⁴ K/W; R_ext 0.012–0.061 K/W; R_air 0.66–2.2 K/W; air-only ΔT 51–172 K; conductive Jetson path ≈10 K (12 W) and 20–21 K (25 W); internal pressure +3.4 / 6.8 / 10.2 kPa.
* Acoustics: absorption 3.1 / 44.9 / 237 / 408 dB/km at 25 / 115 / 750 / 1200 kHz; ranges at FOM 80/100 dB; c = 1534.4 m/s → 2.3 % bias at 1500 m/s; CFAR α 8.64 / 7.71; RF loss 535–864 dB/m at 1.621 GHz (100 dB in 14 cm).
* Optics: half-angle 21° → 15.6°; FOV 31.2°; footprint 0.768H → 0.558H; κ ≈ 0.750.
* Telemetry: resolution 11.1 / 10.3 m; quantisation ≤ 5.6 m; checksum 0x03E3; transmission times; 62-bit information content.
* SBD: p_min 0.393 (N = 6), 0.451 (N = 5); Gilbert–Elliott P₆ = 0.984 / 0.881 / 0.705 / 0.613 for λ = 0 / 0.5 / 0.8 / 0.9 at p̄ = 0.5; p̄_min 0.65 (λ = 0.5), 0.87 (λ = 0.8); hold energy 9.9–15.2 Wh; session ≤ 135 J.
* VBE: 10.05 N/L; Δp 0.50 / 10.05 bar; P_hyd 3.35 W; E_hyd 804 / 40 J; emergence 7.04 N; fill 840 / 420 / 210 s; 350 mL/min needed for 120 s; thrust-hold 13.9–53.3 W.

# 5. Computational results actually executed (class C)

| Computation | Method | Assumptions (all labelled in the manuscript) |
|---|---|---|
| Telemetry codec round trip | Independent Python encoder/decoder; 3 handbook vectors re-encoded bit-exactly; 10⁵ random states | None beyond the handbook format |
| VBE ascent (Table X, Fig. 16b) | 1-DOF explicit Euler, 10 ms, quadratic drag, pump stops at z ≤ 0.2 m | C_DA_v 0.02–0.08 m², m_eff 20–80 kg, neutral start (plus a 1 N heavy case), constant Q |
| Dead-reckoning drift (Fig. 12a) | Monte-Carlo, 2000 transects, 0.5 m/s | ε_s 1–5 %, σ_ψ 1–5°, σ_v² 0.05 (m/s)² at 30 Hz |
| Depth-control illustration (Fig. 9a) | 100 Hz discrete PID, saturation, deadband, quadratic damping | m+m_a 40 kg, d_l 20 N·s/m, quadratic 40 N·s²/m², δB 3 N, gains as stated; **not ArduSub's controller** |
| Correlated SBD sessions (Fig. 9b) | Exact two-state Markov-chain evaluation | p_G = 1, p_B = 0 |

No Gazebo/DAVE SITL, CFD, FEA or ArduSub SITL was run for this manuscript, and none is reported.

# 6. Documented experimental results

**None.** The manuscript reports no measured hardware value. The only executed evidence besides the computations above is the handbook's desk checks (class D): the SBD job and FSM run on a PC with a scripted modem, the FastAPI test-client checks, and the MAVROS bridge mock check. Section VIII of the manuscript labels them as such.

# 7. Ongoing implementation activities (as positioned in the manuscript)

Procurement and fabrication start: hull and end-cap machining, anodising, harness construction, power-system assembly, autopilot flashing and configuration, sensor installation, VBE/mast/radome build, ROS 2 workspace, Teensy firmware (Listings G.9/G.10 are validation candidates), FastAPI backend (Listing G.13, validation candidate). None of these is described as complete.

# 8. Unresolved engineering validation items carried into the manuscript

Critical (Table XIII of the manuscript): MH-EVR-02, -09, -13, -14, -33; SAT-EVR-01, -08, -09, -17; NAV-EVR-16, -18, -20.
High items explicitly discussed: MH-EVR-03, -05, -06, -07, -08, -17, -19, -23, -24, -31, -34; SAT-EVR-06, -07, -10, -12, -13; NAV-EVR-02, -07, -11; ARD-V-02, -09.
Decisions required: MH-EVR-12 (motherboard scope), -14 (surfacing policy), -26 (tethered vs untethered concept), SAT-EVR-07 (pump return mechanism).

# 9. References: verification status and items for author checking

**Crossref-verified on 2 Nov 2026 (authors, title, venue, volume, issue, pages, DOI):** Wynn 2014; Yuh 2000; Sahoo 2019; Ferri 2017; Ribas 2012; Carreras 2018; Willners 2021; von Benzon 2022; Webb 2001; Eriksen 2001; Sherman 2001; Tangirala 2007 (DOI …911596); Worall 2007 (DOI …4302317); Paull 2014; Kalman 1960; Moore & Stouch 2016; Macenski 2022; Macenski 2020; Meier 2012; Manhães 2016; Zhang 2022; Fossen 2011 (DOI 10.1002/9781119994138); Johansen & Fossen 2013; Windenburg & Trilling 1934; Stojanovic & Preisig 2009; Akyildiz 2005; Francois & Garrison 1982; Medwin 1975; Thorp 1967; Al-Shamma'a 2004; Treibitz 2012; Valdenegro-Toro 2016; Hurtós 2015; Hornung 2013; Rohling 1983.

**Manufacturer pages fetched directly:** Blue Robotics T200 (5.25 / 4.1 kgf, 390 W, 24 A at 16 V; 76 mm propeller); Blue Robotics Ping2 (115 kHz, 25°, 0.3–100 m, 0.5 % of range, 4.5–5.5 V, 100 mA typ / 900 mA peak).

**Require author verification before submission:**

1. Windenburg & Trilling 1934: Crossref lists the container as *Journal of Fluids Engineering* (digitisation of *Trans. ASME*, vol. 56, no. 8). The manuscript cites *Transactions of the ASME*; confirm against the journal's preferred form.
2. Books without DOIs: Timoshenko & Gere (1961), Young/Budynas/Sadegh (2012), Urick (1983), Åström & Hägglund (2006). These are standard editions; confirm edition and publisher details against the copies you use.
3. Online and manufacturer sources that were taken from handbook Appendix L and not re-fetched here: ArduSub documentation and source, Holybro Pixhawk 6C ports, Bar30 page, TE MS5837-30BA datasheet (generic te.com URL; replace it with the exact datasheet link), RockBLOCK 9603 developers guide, Ground Control webhook page, NAL Research AT command manual, PJRC Teensy 4.1, REP-103 (author attribution Foote & Purvis), Ultralytics YOLOv8 (version string "8.0.0" is the initial release tag; cite the version you actually use), IPC-2221B, Parker ORD 5700 (2021 edition assumed).
4. Literature named in the handbook but **not** cited because it could not be verified: "AquaYOLO" (MDPI 2025), "AUV navigation via sensors maximum-ratio combining" (IEEE 2026), "Energy-sharing WPT system for AUVs" (IEEE 2025) and the unidentified Iridium-SBD survey. Add them only after confirming their bibliographic records.
5. Self-citation of the handbook as an internal technical report: some journals do not accept unpublished reports. Be ready to supply it as supplementary material.

# 10. Missing experimental data (placeholders in Table XII)

Proof-test leakage and hold at 1.51 MPa; bus current and sag under the limiter; T200 thrust and power vs PWM for M1–M6; depth error with uncertainty at 0.50/1.00 m; Depth-Hold RMS error and settling time; optical-flow scale error ε_s and drift per metre; VBE fill/return times and achieved Q at Z ≈ 0 and at depth; surfaced roll period and decay; SBD sessions, successes and MOMSN log (and the success/failure **sequence**, to estimate λ); failsafe stage runs/passes.

# 11. Additional experiments recommended before journal submission

The manuscript is defensible as an engineering-development paper without data, but its acceptance chances rise sharply with even a small measured dataset. In priority order:

1. **Hydrostatic proof test** of the empty hull and of at least one potted penetrator (closes MH-EVR-20 evidence; replaces the analytical-only hull margin).
2. **T200 bollard-pull and power map** at 16 V for PWM 1100–1900 µs, at least 5 repetitions. This collapses the order-of-magnitude power band of Fig. 8 and the endurance sensitivity.
3. **VBE bench test**: Q under back-pressure, and oil-return time at Z ≈ 0 (SAT-EVR-08). This directly tests the timeout conflict reported in Table X.
4. **Depth-sensor tank calibration (T6)** and **Depth Hold (T7)**, with uncertainty per Eq. (56).
5. **Codec on target**: encode on the Teensy and decode with the backend (SATCOM test 1), turning the class-C codec result into an embedded-target result.
6. If time allows: optical-flow hand-push traverses (T8) to measure ε_s and replace the assumed values in Fig. 12a.

Each completed test should replace the corresponding placeholder in Table XII. Any change in total length should then be rebalanced against the 20-page limit.

# 12. Other points for the author

* **Co-authors and supervisor**: the manuscript lists only you. Add your guide, co-investigators and acknowledgements (including any funding or lab support) before submission.
* **Target journal template**: the manuscript uses IEEEtran (journal mode). If the chosen Scopus-indexed journal requires another template, its instructions take precedence and the page count must be re-established.
* **Regulatory**: the Iridium terminal requires prior DoT permission in India (MH-EVR-33). The manuscript states that no live SBD test has been run.
* **Status wording**: the manuscript says that procurement and fabrication "are starting". If physical work has progressed by submission time, update Section III-D and Section XII with what has actually been completed and logged.
