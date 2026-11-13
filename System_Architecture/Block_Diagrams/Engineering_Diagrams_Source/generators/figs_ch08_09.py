from figreg import *
from flowkit import seq, state, diamond
import math

@fig("8.1", "ros2_fusion_architecture", "ROS 2 sensor-fusion and navigation architecture on the Jetson Orin Nano: drivers, topics, robot_localization EKF, Nav2, bridge and MAVROS")
def f():
    c = Canvas(900, 600)
    drv = [("BNO085 driver", "/imu/data · Imu", "tbd", "imu0"), ("PMW3901 twist source", "/optical_flow/twist · TwistWithCov", "tbd", "twist0"),
           ("MS5837 depth source", "/depth/pose · PoseWithCov", "tbd", "pose0")]
    for i, (t, b_, st, inp) in enumerate(drv):
        y = 60 + i * 90
        c.status_box(30, y, 220, 64, t, b_, status=st, tsize=12, bsize=10)
        c.arrow([(250, y + 32), (330, y + 32), (330, 160), (360, 160)], net="DATA")
        c.text(290, y + 26, inp, 10, "middle", fill=C['grey'])
    c.status_box(30, 340, 220, 60, "static_transform_publisher", "base_link→imu_link / optical_flow_link", tsize=11.5, bsize=10)
    c.arrow([(250, 370), (340, 370), (340, 190), (360, 190)], net="DATA", label="/tf_static", lpos=(298, 362))
    c.status_box(360, 110, 200, 110, "ekf_node", "robot_localization\n30 Hz · 3D · world_frame odom\npublish_tf: true", tsize=13, bsize=10.5)
    c.status_box(620, 60, 250, 60, "/odometry/filtered", "nav_msgs/Odometry", tsize=12, bsize=10.5)
    c.status_box(620, 140, 250, 50, "TF odom → base_link", None, tsize=12)
    c.arrow([(560, 140), (620, 90)], net="DATA"); c.arrow([(560, 170), (620, 165)], net="DATA")
    c.status_box(360, 280, 200, 70, "Nav2 (X/Y planner)", "DWB, lateral limits\nglobal frame map/odom (NAV-EVR-02)", tsize=12, bsize=10)
    c.status_box(620, 260, 250, 60, "waypoint commander", "NavigateToPose + /target_depth", status="tbd", tsize=12, bsize=10)
    c.arrow([(745, 120), (745, 140)], net="DATA"); c.arrow([(700, 120), (700, 240), (560, 300)], net="DATA")
    c.arrow([(620, 290), (560, 300)], net="DATA", label="goal", lpos=(595, 286))
    c.status_box(360, 410, 250, 70, "nav2_mavros_bridge", "/cmd_vel + /target_depth → PositionTarget\n10 Hz keep-alive · 0.5 s timeout", tsize=12, bsize=10)
    c.arrow([(460, 350), (460, 410)], net="DATA", label="/cmd_vel", lpos=(500, 384))
    c.arrow([(745, 320), (745, 440), (610, 440)], net="DATA", label="/target_depth", lpos=(690, 434))
    c.status_box(360, 520, 250, 56, "MAVROS", "/mavros/setpoint_raw/local → MAVLink #84", tsize=12, bsize=10)
    c.arrow([(485, 480), (485, 520)], net="DATA")
    c.status_box(660, 520, 210, 56, "ArduSub (Pixhawk 6C)", "GUIDED · needs position_ok()", status="tbd", tsize=12, bsize=10)
    c.arrow([(610, 548), (660, 548)], net="TBD", arrow="both", label="link TBD", lpos=(635, 540))
    c.note(30, 430, ["Sources of /optical_flow/twist and /depth/pose", "in the selected wiring: TBD (MH-EVR-05/06).", "BNO085 electrical: TBD (MH-EVR-27)."], size=10, w=300, stroke=C['warnline'])
    return c

@fig("8.2", "ekf_flow_state_vector", "EKF state-estimation flow and the 15-element state vector cells updated by each sensor (imu0, twist0, pose0)")
def f():
    c = Canvas(900, 430)
    names = ["x", "y", "z", "roll", "pitch", "yaw", "ẋ", "ẏ", "ż", "roll̇", "pitcḣ", "yaẇ", "ẍ", "ÿ", "z̈"]
    names = ["X", "Y", "Z", "Roll", "Pitch", "Yaw", "Xv", "Yv", "Zv", "Rv", "Pv", "Yv̇", "Xa", "Ya", "Za"]
    names[11] = "Yawv"
    cfg = {"imu0 (BNO085)": [3, 4, 5, 9, 10, 11], "twist0 (PMW3901)": [6, 7], "pose0 (MS5837)": [2]}
    cols = {"imu0 (BNO085)": "#c8e6c9", "twist0 (PMW3901)": "#ffe0b2", "pose0 (MS5837)": "#bbdefb"}
    x0, y0, cw = 180, 60, 46
    for i, n in enumerate(names):
        c.rect(x0 + i * cw, y0, cw, 26, fill=C['navy'], stroke="#ffffff"); c.text(x0 + i * cw + cw / 2, y0 + 17, n, 10, "middle", "bold", "#ffffff")
        c.text(x0 + i * cw + cw / 2, y0 - 6, str(i), 9, "middle", fill=C['grey'])
    for r, (k, idx) in enumerate(cfg.items()):
        y = y0 + 26 + r * 28
        c.text(x0 - 8, y + 18, k, 11, "end", "bold")
        for i in range(15):
            c.rect(x0 + i * cw, y, cw, 28, fill=cols[k] if i in idx else "#ffffff", stroke=C['lgrey'], sw=0.8)
            c.text(x0 + i * cw + cw / 2, y + 18, "true" if i in idx else "–", 9.5, "middle", fill=C['ink'] if i in idx else C['lgrey'])
    c.text(x0, y0 + 26 + 3 * 28 + 18, "X, Y: integrated from velocity only (dead reckoning, NAV-EVR-09) · accelerations not fused", 10.5, fill=C['warnline'])
    yb = 250
    c.status_box(40, yb, 180, 70, "Predict", "x̂⁻ = f(x̂, Δt)\nP⁻ = F P Fᵀ + Q", tsize=12.5, bsize=11)
    c.status_box(270, yb, 200, 70, "Measurement z", "imu0 / twist0 / pose0\nselected by *_config", tsize=12.5, bsize=11)
    c.status_box(520, yb, 200, 70, "Update", "K = P⁻Hᵀ(HP⁻Hᵀ + R)⁻¹\nx̂ = x̂⁻ + K(z − Hx̂⁻)", tsize=12.5, bsize=11)
    c.status_box(760, yb, 120, 70, "Output", "/odometry/filtered\nTF odom→base_link", tsize=12.5, bsize=10)
    c.arrow([(220, yb + 35), (270, yb + 35)], net="DATA"); c.arrow([(470, yb + 35), (520, yb + 35)], net="DATA"); c.arrow([(720, yb + 35), (760, yb + 35)], net="DATA")
    c.poly([(620, yb + 70), (620, yb + 110), (130, yb + 110), (130, yb + 70)], net="DATA", arrow="end"); c.text(375, yb + 126, "P = (I − KH) P⁻ ; repeat at 30 Hz", 10.5, "middle")
    c.text(450, 412, "H = selection matrix from the *_config arrays (rows = enabled states); R = sensor covariance (non-zero).", 10.5, "middle", fill=C['grey'])
    return c

@fig("8.3", "tf_tree", "ROS 2 TF transformation tree (REP-105): documented transforms solid; map → odom has no documented publisher")
def f():
    c = Canvas(900, 380)
    n = dict(map=(450, 50), odom=(450, 140), base=(450, 230), imu=(200, 320), flow=(450, 320), sonar=(700, 320))
    lab = dict(map="map", odom="odom", base="base_link", imu="imu_link", flow="optical_flow_link", sonar="sonar_link")
    for k, (x, y) in n.items():
        c.box(x - 85, y - 20, 170, 40, lab[k], None, tsize=12.5, fill=C['tbd'] if k == 'map' else None)
    c.poly([(450, 70), (450, 120)], stroke=C['warnline'], sw=1.6, dash="6,4", arrow="end"); c.text(460, 100, "NO documented publisher (NAV-EVR-02)", 10, fill=C['warnline'])
    c.arrow([(450, 160), (450, 210)], net="DATA"); c.text(460, 190, "ekf_node (publish_tf: true), dynamic", 10.5)
    for k, t in (("imu", "static 0 0 0 0 0 0"), ("flow", "static z = −0.1 m"), ("sonar", "static 0.4 0 0.15 (master)")):
        x, y = n[k]; c.poly([(450, 250), (450, 275), (x, 275), (x, 300)], net="DATA", arrow="end"); c.text(x, 292 - 0, "", 1)
        c.text(x, 358, t, 10.5, "middle", fill=C['grey'])
    c.note(30, 20, ["Legacy positional static_transform_publisher", "args = x y z YAW PITCH ROLL (NAV-EVR-05);", "use --roll/--pitch/--yaw flags."], size=10, w=270)
    c.text(700, 300 - 50, "note: master sonar z = 0.15 'down' given as +0.15", 9.5, "middle", fill=C['warnline'])
    c.text(700, 300 - 36, "(REP-103 z up → check sign, VERIFY)", 9.5, "middle", fill=C['warnline'])
    return c

@fig("8.5", "nav2_mavros_architecture", "Nav2 and MAVROS split-navigation architecture: X/Y via Nav2, Z via depth target, merged into one PositionTarget stream for ArduSub GUIDED")
def f():
    c = Canvas(900, 470)
    c.status_box(30, 60, 190, 70, "Waypoint commander", "nav2_simple_commander\ngoToPose() + /target_depth", status="tbd", tsize=12, bsize=10)
    c.status_box(280, 40, 200, 60, "Nav2 planner", "2D global path (X/Y)", tsize=12, bsize=10.5)
    c.status_box(280, 120, 200, 60, "DWB controller", "/cmd_vel: linear.x, linear.y, angular.z", tsize=12, bsize=10)
    c.arrow([(220, 80), (280, 70)], net="DATA", label="NavigateToPose", lpos=(250, 62)); c.arrow([(380, 100), (380, 120)], net="DATA")
    c.status_box(540, 90, 330, 110, None)
    c.text(705, 110, "nav2_mavros_bridge (validation candidate v2)", 12, "middle", "bold", C['navy'])
    for i, t in enumerate(["frame FRAME_BODY_NED (8) · type_mask 1479", "vx, vy, yaw_rate unchanged (MAVROS converts)", "velocity.z = clamp(kp·(−depth_target − z_EKF))", "10 Hz keep-alive · 0.5 s cmd timeout · ROS clock"]):
        c.text(552, 132 + i * 17, "▪ " + t, 10.5)
    c.arrow([(480, 150), (540, 150)], net="DATA", label="/cmd_vel", lpos=(510, 142))
    c.arrow([(125, 130), (125, 230), (600, 230), (600, 200)], net="DATA", label="/target_depth (Float64, +down)", lpos=(330, 224))
    c.arrow([(800, 260), (800, 200)], net="DATA", label="/odometry/filtered z", lpos=(800, 278))
    c.status_box(540, 300, 330, 60, "MAVROS setpoint_raw", "FLU→FRD, ENU→NED · SET_POSITION_TARGET_LOCAL_NED", tsize=12, bsize=10)
    c.arrow([(705, 200), (705, 300)], net="DATA", label="/mavros/setpoint_raw/local", lpos=(640, 246))
    c.status_box(540, 390, 330, 60, "ArduSub GUIDED", "guided_set_velocity → motor mixer", status="tbd", tsize=12, bsize=10)
    c.arrow([(705, 360), (705, 390)], net="TBD", label="link TBD", lpos=(760, 380))
    c.note(30, 270, ["Source node (Listing G.17): type_mask 2019 →", "  discarded by ArduSub (NAV-EVR-18, Critical);", "  manual y / yaw negation reversed by MAVROS",
                     "  (NAV-EVR-16, Critical).", "GUIDED requires ArduSub position_ok() —", "  ROS EKF not visible unless forwarded (NAV-EVR-20).",
                     "Do not run a second Z bridge on", "  /mavros/setpoint_position/local (NAV-EVR-15)."], size=10.5, w=440, stroke=C['warnline'])
    return c

@fig("8.4", "frame_conventions", "Coordinate-frame conventions: ROS (ENU world, FLU body) versus MAVLink (NED local, FRD body) and the sign mapping applied by MAVROS")
def f():
    c = Canvas(900, 340)
    def axes(x, y, ax, title):
        c.text(x, y - 70, title, 12, "middle", "bold", C['navy'])
        for (dx, dy, lab, col) in ax:
            c.line(x, y, x + dx, y + dy, stroke=col, sw=2, arrow="end"); c.text(x + dx * 1.18, y + dy * 1.18 + 4, lab, 11, "middle", "bold", col)
    axes(150, 170, [(70, 0, "x fwd", C['tx']), (0, -70, "y left", C['okline']), (-40, 40, "z up (out)", C['warnline'])], "ROS base_link (FLU)")
    axes(450, 170, [(70, 0, "x fwd", C['tx']), (0, 70, "y right", C['okline']), (-40, 40, "z down (in)", C['warnline'])], "MAVLink body (FRD)")
    c.text(150, 270, "yaw + = CCW", 11, "middle"); c.text(450, 270, "yaw + = CW", 11, "middle")
    c.note(600, 70, ["MAVROS setpoint_raw (FRAME_BODY_NED):", "  vy_FRD = −vy_FLU,  vz_FRD = −vz_FLU", "  yaw_rate_NED = −yaw_rate_ENU",
                     "→ publish ROS-convention values;", "  never negate in the bridge (NAV-EVR-16).", "",
                     "ArduSub: body-frame positions are", "offsets from current position (NAV-EVR-17).", "",
                     "Depth: publish /depth/pose z = −depth in", "odom (REP-103); +down only on MAVLink", "side (NAV-EVR-11)."], size=10.5, w=280)
    return c

# ---------------- Chapter 9 ----------------
@fig("9.1", "sonar_pipeline", "Sonar processing pipeline: FLS acoustic image → speckle filter → CFAR → polar-to-Cartesian → PointCloud2 (+ EKF depth) → OctoMap")
def f():
    c = Canvas(900, 330)
    steps = [("FLS frame", "10–15 Hz · Ethernet\nmodel TBD"), ("Speckle filter", "median / Lee / Kuan\n(OpenCV)"), ("CFAR threshold", "keep bright returns"),
             ("Polar → Cartesian", "X = r cos θ\nY = r sin θ"), ("Assign Z", "EKF absolute depth"), ("PointCloud2", "frame sonar_link"), ("OctoMap", "octomap_server\nraycast")]
    for i, (t, b_) in enumerate(steps):
        x = 15 + (i % 4) * 222; y = 50 if i < 4 else 190
        if i >= 4: x = 15 + (i - 4) * 222 + 111
        c.status_box(x, y, 190, 80, t, b_, status="tbd" if i == 0 else "ok", tsize=12.5, bsize=10.5)
    for i in range(3): c.arrow([(205 + i * 222, 90), (237 + i * 222, 90)], net="DATA")
    c.arrow([(791, 130), (791, 160), (221, 160), (221, 190)], net="DATA")
    for i in range(2): c.arrow([(316 + i * 222, 230), (348 + i * 222, 230)], net="DATA")
    c.status_box(15, 190, 90, 80, "EKF", "/odometry/\nfiltered", tsize=11.5, bsize=10)
    c.arrow([(105, 230), (126, 230)], net="DATA")
    c.text(450, 310, "r = c·t/2 (c ≈ 1500 m/s); FLS image lacks elevation φ → points projected at vehicle depth (§9.2).", 10.5, "middle")
    return c

@fig("9.2", "polar_to_cartesian", "Acoustic image to point-cloud geometry: range r and azimuth θ in the FLS fan, Cartesian conversion and the missing elevation angle")
def f():
    c = Canvas(900, 380)
    ox, oy = 120, 320
    c.path(f"M{ox},{oy} L{ox + 600 * math.cos(math.radians(-25))},{oy + 600 * math.sin(math.radians(-25))} A600,600 0 0 1 {ox + 600 * math.cos(math.radians(25))},{oy + 600 * math.sin(math.radians(25))} Z", fill="#e3f2fd", stroke=C['tx'], sw=1)
    c.add(f'<clipPath id="cp"><rect x="0" y="0" width="900" height="345"/></clipPath>')
    c.rect(ox - 30, oy - 15, 30, 30, fill=C['fill'], stroke=C['navy']); c.text(ox - 15, oy + 34, "sonar_link", 10.5, "middle")
    px, py = ox + 380 * math.cos(math.radians(-12)), oy + 380 * math.sin(math.radians(-12))
    c.line(ox, oy, px, py, stroke=C['navy'], sw=1.6); c.dot(px, py, 5, C['warnline'])
    c.text((ox + px) / 2, (oy + py) / 2 - 8, "r = c·t / 2", 12, "middle", "bold", C['navy'])
    c.line(ox, oy, ox + 420, oy, stroke=C['grey'], dash="4,3"); c.path(f"M{ox+120},{oy} A120,120 0 0 0 {ox + 120 * math.cos(math.radians(-12))},{oy + 120 * math.sin(math.radians(-12))}", stroke=C['ink'])
    c.text(ox + 130, oy - 8, "θ", 13, weight="bold")
    c.text(px + 10, py - 8, "bright CFAR return (r, θ)", 11, fill=C['warnline'])
    c.note(560, 40, ["X = r · cos θ   (Eq. 9.2)", "Y = r · sin θ   (Eq. 9.3)", "Z := EKF absolute depth (assigned)", "",
                     "Elevation φ is not measured by a 2D FLS:", "obstacle may be anywhere in the vertical", "beam — projection assumption, not data."], size=11, w=310)
    return c

@fig("9.3", "octomap_raycasting", "OctoMap voxel-grid construction by ray-casting: free voxels along the ray, occupied voxel at the return")
def f():
    c = Canvas(900, 330)
    s = 34; x0, y0 = 120, 40
    for i in range(18):
        for j in range(7):
            c.rect(x0 + i * s, y0 + j * s, s, s, fill="#ffffff", stroke=C['lgrey'], sw=0.8)
    ray = [(0, 5), (1, 5), (2, 4), (3, 4), (4, 4), (5, 3), (6, 3), (7, 3), (8, 2), (9, 2), (10, 2), (11, 1)]
    for i, j in ray[:-1]: c.rect(x0 + i * s, y0 + j * s, s, s, fill="#c8e6c9", stroke=C['lgrey'], sw=0.8)
    i, j = ray[-1]; c.rect(x0 + i * s, y0 + j * s, s, s, fill="#ef9a9a", stroke=C['warnline'], sw=1.4)
    for i in range(12, 18): c.rect(x0 + i * s, y0 + 1 * s, s, s, fill="#eceff1", stroke=C['lgrey'], sw=0.8)
    c.line(x0 + s / 2, y0 + 5.5 * s, x0 + 11.5 * s, y0 + 1.5 * s, stroke=C['navy'], sw=2, arrow="end")
    c.text(x0 - 6, y0 + 5.5 * s + 4, "sonar_link", 10.5, "end")
    c.legend(120, 290 - 30, [("box", ("#c8e6c9", C['lgrey'], None), "FREE (water along ray)"), ("box", ("#ef9a9a", C['warnline'], None), "OCCUPIED (wall / obstacle)"), ("box", ("#eceff1", C['lgrey'], None), "UNKNOWN (behind return)")], cols=3, colw=230, box=False, title="")
    return c

@fig("9.4", "tensorrt_pipeline", "C++ TensorRT inference pipeline on the Jetson: host pre-processing, device buffers, asynchronous CUDA stream execution and CPU NMS")
def f():
    c = Canvas(900, 360)
    c.rect(20, 40, 400, 290, fill="#f5f8fc", stroke=C['navy'], dash="5,3", rx=5); c.text(30, 58, "HOST (CPU)", 12, weight="bold", fill=C['navy'])
    c.rect(480, 40, 400, 290, fill="#f4fbf6", stroke=C['okline'], dash="5,3", rx=5); c.text(490, 58, "DEVICE (GPU) — shared RAM, zero-copy possible", 12, weight="bold", fill=C['okline'])
    c.status_box(40, 75, 360, 56, "1 Pre-process (OpenCV)", "despeckle → resize 640×640 → float32 [0, 1]", tsize=12, bsize=10.5)
    c.status_box(40, 160, 360, 56, "4 Non-Maximum Suppression", "keep highest-confidence box per target", tsize=12, bsize=10.5)
    c.status_box(40, 245, 360, 56, "Classify: Diver / Mine / USO", "→ threat code (2-bit) → telemetry", tsize=12, bsize=10.5)
    c.status_box(500, 75, 360, 56, "2 cudaMalloc buffers[in], buffers[out]", "execution context from .engine (FP16)", tsize=11.5, bsize=10.5)
    c.status_box(500, 160, 360, 56, "3 enqueueV2(buffers, stream)", "async; CPU continues ROS 2 work", tsize=12, bsize=10.5)
    c.arrow([(400, 103), (500, 103)], net="DATA", label="cudaMemcpyAsync H→D", lpos=(450, 95))
    c.arrow([(680, 131), (680, 160)], net="DATA")
    c.arrow([(500, 188), (400, 188)], net="DATA", label="cudaMemcpyAsync D→H", lpos=(450, 180))
    c.arrow([(220, 216), (220, 245)], net="DATA")
    c.text(680, 280, "target: 30+ FPS (FP16) — not yet measured", 11, "middle", fill=C['warnline'])
    return c

@fig("9.5", "yolov8_threat_pipeline", "YOLOv8 threat-classification pipeline and its mapping into the telemetry threat field and operator alerts")
def f():
    c = Canvas(900, 300)
    st = [("FLS image /\ncamera frame", "tbd"), ("YOLOv8 TensorRT\nFP16 engine", "ok"), ("NMS + class", "ok"), ("Threat class", "ok"), ("Jetson → Teensy\nthreat flag", "ok"), ("Payload v1\nthreat 2 bits", "ok")]
    for i, (t, s_) in enumerate(st):
        c.status_box(15 + i * 148, 60, 132, 70, t, None, status=s_, tsize=11.5)
        if i < 5: c.arrow([(147 + i * 148, 95), (163 + i * 148, 95)], net="DATA")
    c.note(20, 160, ["Codes (backend map): 0 Clear · 1 Diver · 2 Mine · 3 USO. Source firmware sends only 0/1 (threat ? 1 : 0) → map class IDs to 0–3 (SAT-EVR-11).",
                     "'> 95 % accuracy' is a requirement target from the master, not a measured result. Detection records + boxes travel by tether / dock offload, never SBD.",
                     "Surfacing on threat (SATCOM FSM) vs surfacing only for low battery (master §7.1): decision required (MH-EVR-14)."], size=10.5, w=860)
    return c

if __name__ == "__main__":
    render()
