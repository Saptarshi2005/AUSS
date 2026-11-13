import { 
  NavigationTelemetry, 
  PowerTelemetry, 
  SensorTelemetry, 
  CommunicationTelemetry, 
  SubsystemHealthGrid, 
  SystemEvent,
  AcousticPackedFrame,
  SatcomMobileOriginatedAlert,
  SatcomMobileTerminatedAck
} from '../types/telemetry';
import { MissionPlan, MissionExecutionProgress } from '../types/mission';
import { ThreatDetectionRecord } from '../types/hardware';
import { ref1Img } from '../assets/images';

export const INITIAL_NAVIGATION: NavigationTelemetry = {
  latitude: 18.922,
  longitude: 72.8258,
  depthM: 14.0,
  depth: 14.0,
  speedMps: 0.71,
  speed: 0.71,
  headingDeg: 3.0,
  heading: 3.0,
  pitchDeg: 0.0,
  pitch: 0.0,
  rollDeg: 0.0,
  roll: 0.0,
  xM: 542.1,
  yM: 223.5,
  uncertainty1SigmaM: 9.4,
  uncertainty1Sigma: 9.4,
  positionUncertaintyRadiusM: 9.4,
  linearVelocity: { u: 0.71, v: 0.02, w: -0.01 },
  angularVelocity: { p: 0.001, q: -0.002, r: 0.005 },
  dvlVelocity: { vx: 0.71, vy: 0.02, vz: -0.01, valid: true },
  positionSource: 'DVL_AIDED_EKF',
  gnssAvailable: false,
  gnssFixQuality: 0,
  dvlBottomTrackLock: true,
  dvlAltitudeM: 4.5,
  lastSurfaceFixTimestamp: '2026-10-30T11:45:00Z',
};

export const INITIAL_POWER: PowerTelemetry = {
  socPct: 77.3,
  soc: 77.3,
  packVoltageV: 16.16,
  voltage: 16.16,
  currentDrawA: 3.92,
  packCurrentA: 3.92,
  current: 3.92,
  powerDrawWatts: 63.8,
  powerW: 63.8,
  remainingEnergyWh: 389.0,
  estimatedEnduranceHours: 4.1,
  enduranceHours: 4.1,
  bmsTemperatureC: 28.4,
  cellVoltages: [4.04, 4.03, 4.05, 4.04],
  bmsFaultStatus: 'NOMINAL_NO_FAULTS',
  configuredVoltageStandard: '4S_14.4V',
};

export const INITIAL_SENSORS: SensorTelemetry = {
  pressureBar: 5.23,
  calculatedDepthM: 42.3,
  waterTemperatureC: 24.8,
  waterDensityKgM3: 1025.0, // Standard seawater
  acousticVelocityMps: 1500.0,
  forwardSonarStatus: 'ONLINE',
  opticalCameraStatus: 'STREAMING',
  lowLightCameraStatus: 'STREAMING',
  thermalCameraStatus: 'DEMO_MODE',
  storageNvmeFreeGb: 884.2,
  storageSdFreeMb: 28450,
};

export const INITIAL_COMMUNICATION: CommunicationTelemetry = {
  acousticModemStatus: 'CONNECTED',
  acousticBitrateBps: 64, // Water Linked Modem-M64 standard
  acousticQueueLength: 0,
  lastAcousticTimestamp: '14:32:15 UTC',
  satcomStatus: 'SUBMERGED_DISABLED', // Submerged at 42.3m, mast not breached
  satcomAttemptsRemaining: 6,
  lastSatcomUplinkTime: '11:46:12 UTC',
  lastAckReceivedTime: '11:47:04 UTC',
  lastAckDisposition: '0x00_PROCEED_TO_DOCK',
  groundStationStatus: 'INGESTION_NOMINAL',
};

export const INITIAL_HEALTH_GRID: SubsystemHealthGrid = {
  powerSystem: {
    state: 'HEALTHY',
    message: 'BMS 4S balanced (3.81V avg). Pack temp 28.4°C. 76% SOC.',
    lastCheckTime: '14:32:17 UTC',
  },
  propulsion: {
    state: 'HEALTHY',
    message: '2x T200 thrusters operational. Basic ESC 500 PWM 1640 μs active.',
    lastCheckTime: '14:32:16 UTC',
  },
  flightController: {
    state: 'HEALTHY',
    message: 'Teensy 4.1 running 100 Hz PID loops. Failsafe State: ST_NOMINAL.',
    lastCheckTime: '14:32:17 UTC',
  },
  companionComputer: {
    state: 'HEALTHY',
    message: 'Jetson Orin Nano Super running ROS 2 Humble. TensorRT @ 32 FPS.',
    lastCheckTime: '14:32:17 UTC',
  },
  navigationSensors: {
    state: 'HEALTHY',
    message: 'VN-100 AHRS tracking. DVL A50 4-beam bottom lock confirmed (18.5m altitude).',
    lastCheckTime: '14:32:16 UTC',
  },
  sonarAndImaging: {
    state: 'HEALTHY',
    message: 'Ping360 scanning @ 750 kHz. exploreHD 1080p stream live.',
    lastCheckTime: '14:32:17 UTC',
  },
  communicationAcoustic: {
    state: 'HEALTHY',
    message: 'Modem-M64 acoustic link stable. SNR: +18 dB, packet loss: 0%.',
    lastCheckTime: '14:32:15 UTC',
  },
  communicationSatcom: {
    state: 'HEALTHY',
    message: 'RockBLOCK 9603 standby. Waterline conductivity probe submerged (wet).',
    lastCheckTime: '14:32:10 UTC',
  },
  variableBallastSystem: {
    state: 'HEALTHY',
    message: 'Hydraulic bladder trim neutral (0.0 L). Solenoid valve sealed.',
    lastCheckTime: '14:32:12 UTC',
  },
  dataLogging: {
    state: 'HEALTHY',
    message: 'NVMe 1TB drive logging rosbag & H.264 video. SPI SD card redundant log OK.',
    lastCheckTime: '14:32:17 UTC',
  },
};

export const INITIAL_EVENTS: SystemEvent[] = [
  {
    id: 'EVT-101',
    timestamp: '14:32:12 UTC',
    category: 'AI_THREAT',
    severity: 'CRITICAL',
    description: 'AI Threat Pipeline (TensorRT YOLOv8): High-confidence underwater object detected on Sonar sector (Bearing 284°, Range 185m). Classification: Submarine / Contact.',
    subsystem: 'AI Inference Engine',
    acknowledged: false,
    actionRequired: 'Verify contact bounding box and update track classification.',
  },
  {
    id: 'EVT-102',
    timestamp: '14:28:45 UTC',
    category: 'NAVIGATION',
    severity: 'INFO',
    description: 'Reached Waypoint 4 (Depth: 42.0m). Initiated Surveillance Sector Leg 5.',
    subsystem: 'Mission Executive',
    acknowledged: true,
    acknowledgedBy: 'Commander R. Sharma',
  },
  {
    id: 'EVT-103',
    timestamp: '14:25:03 UTC',
    category: 'SENSOR',
    severity: 'INFO',
    description: 'DVL A50 acquired solid 4-beam acoustic bottom-lock at 18.2m altitude. Covariance reset.',
    subsystem: 'Navigation Sensors',
    acknowledged: true,
  },
  {
    id: 'EVT-104',
    timestamp: '14:20:17 UTC',
    category: 'COMMUNICATION',
    severity: 'INFO',
    description: 'Acoustic telemetry frame (8-byte packed struct) acknowledged by Topside Hydrophone.',
    subsystem: 'Modem-M64',
    acknowledged: true,
  },
  {
    id: 'EVT-105',
    timestamp: '14:15:42 UTC',
    category: 'POWER',
    severity: 'INFO',
    description: 'Automated battery health check: SOC 76%, pack 15.24V, cell delta < 20 mV.',
    subsystem: 'Power / BMS',
    acknowledged: true,
  },
  {
    id: 'EVT-106',
    timestamp: '14:10:05 UTC',
    category: 'SAFETY',
    severity: 'ADVISORY',
    description: 'Thermal camera uninstrumented; operating in simulation demonstration mode.',
    subsystem: 'Thermal Sensor',
    acknowledged: true,
  },
];

export const INITIAL_THREAT_DETECTIONS: ThreatDetectionRecord[] = [
  {
    id: 'TR-2026-001',
    timestamp: '14:32:12 UTC',
    category: 'SUBMARINE',
    confidencePct: 92.4,
    estimatedRangeM: 185,
    bearingDeg: 284,
    depthM: 45.0,
    sensorSource: 'FORWARD_LOOKING_SONAR_TENSORRT',
    modelDetails: {
      architecture: 'YOLOv8n-underwater',
      runtime: 'NVIDIA TensorRT 8.6 (FP16)',
      platform: 'Jetson Orin Nano (Super Dev Kit)',
      inferenceTimeMs: 14.2,
      fps: 32.5,
    },
    reviewStatus: 'UNVERIFIED',
    boundingBox: { x: 38, y: 32, width: 28, height: 22 },
    snapshotUrl: ref1Img,
    acousticSignatureFrequencyHz: 420,
  },
  {
    id: 'TR-2026-002',
    timestamp: '14:18:30 UTC',
    category: 'NAVAL_MINE',
    confidencePct: 88.6,
    estimatedRangeM: 42,
    bearingDeg: 195,
    depthM: 38.2,
    sensorSource: 'FORWARD_LOOKING_SONAR_TENSORRT',
    modelDetails: {
      architecture: 'YOLOv8n-underwater',
      runtime: 'NVIDIA TensorRT 8.6 (FP16)',
      platform: 'Jetson Orin Nano (Super Dev Kit)',
      inferenceTimeMs: 13.8,
      fps: 33.1,
    },
    reviewStatus: 'CONFIRMED_NEUTRAL',
    reviewedBy: 'Chief Operator K. Rao',
    reviewTimestamp: '14:22:10 UTC',
    boundingBox: { x: 62, y: 48, width: 14, height: 16 },
  },
  {
    id: 'TR-2026-003',
    timestamp: '13:55:10 UTC',
    category: 'DIVER',
    confidencePct: 96.1,
    estimatedRangeM: 18,
    bearingDeg: 45,
    depthM: 12.0,
    sensorSource: 'OPTICAL_CAMERA_YOLOV8',
    modelDetails: {
      architecture: 'YOLOv8n-underwater',
      runtime: 'NVIDIA TensorRT 8.6 (FP16)',
      platform: 'Jetson Orin Nano (Super Dev Kit)',
      inferenceTimeMs: 12.5,
      fps: 35.0,
    },
    reviewStatus: 'FALSE_POSITIVE',
    reviewedBy: 'Surveillance Officer M. Iyer',
    reviewTimestamp: '13:58:00 UTC',
    boundingBox: { x: 44, y: 36, width: 20, height: 35 },
  },
];

export const INITIAL_MISSION_PLAN: MissionPlan = {
  id: 'MSN-2026-04',
  name: 'Harbor Perimeter Autonomous Surveillance Patrol',
  code: 'PATROL-BRAVO-7',
  objective: 'Execute clandestine perimeter patrol along coastal defense boundary, map seabed bathymetry with forward-looking sonar, detect unidentified acoustic contacts, and verify variable ballast depth-holding.',
  priority: 'TACTICAL',
  state: 'EXECUTING',
  createdAt: '2026-10-29T11:00:00Z',
  plannedStartTime: '2026-10-29T13:08:00Z',
  estimatedDurationSec: 8100, // 02:15:00
  totalDistanceM: 16200,
  estimatedEnergyWh: 159.9,
  assignedVehicleId: 'AUSS-AUV-01',
  dockTargetId: 101,
  notes: 'Autonomous mission execution under Jetson Orin Nano path planner. Low-battery failsafe set at 20% SOC per §4.7.',
  waypoints: [
    { id: 'WP-1', order: 1, name: 'Harbor Launch Gate', latitude: 12.9850, longitude: 80.2500, targetDepthM: 5.0, targetSpeedMps: 1.5, loiterTimeSec: 60, action: 'SURFACE_GNSS_FIX', status: 'REACHED', distanceFromPreviousM: 0 },
    { id: 'WP-2', order: 2, name: 'Shallow Shelf Descent', latitude: 12.9800, longitude: 80.2450, targetDepthM: 20.0, targetSpeedMps: 2.0, loiterTimeSec: 120, action: 'SONAR_BATHYMETRY', status: 'REACHED', distanceFromPreviousM: 800 },
    { id: 'WP-3', order: 3, name: 'Channel Deep Patrol Alpha', latitude: 12.9750, longitude: 80.2400, targetDepthM: 35.0, targetSpeedMps: 2.2, loiterTimeSec: 180, action: 'SURVEILLANCE', status: 'REACHED', distanceFromPreviousM: 950 },
    { id: 'WP-4', order: 4, name: 'Seabed Anomaly Checkpoint', latitude: 12.9716, longitude: 80.2371, targetDepthM: 42.3, targetSpeedMps: 2.1, loiterTimeSec: 300, action: 'MINE_RECON', status: 'REACHED', distanceFromPreviousM: 620 },
    { id: 'WP-5', order: 5, name: 'Southern Patrol Boundary (Active)', latitude: 12.9650, longitude: 80.2320, targetDepthM: 45.0, targetSpeedMps: 2.2, loiterTimeSec: 180, action: 'SURVEILLANCE', status: 'ACTIVE', distanceFromPreviousM: 1100 },
    { id: 'WP-6', order: 6, name: 'Reconnaissance Loop Turn', latitude: 12.9600, longitude: 80.2250, targetDepthM: 40.0, targetSpeedMps: 2.0, loiterTimeSec: 60, action: 'SONAR_BATHYMETRY', status: 'PENDING', distanceFromPreviousM: 1250 },
    { id: 'WP-7', order: 7, name: 'Northward Return Ingress', latitude: 12.9720, longitude: 80.2300, targetDepthM: 25.0, targetSpeedMps: 2.2, loiterTimeSec: 60, action: 'SURVEILLANCE', status: 'PENDING', distanceFromPreviousM: 1400 },
    { id: 'WP-8', order: 8, name: 'Subsea Docking Gate Alpha', latitude: 12.9820, longitude: 80.2460, targetDepthM: 15.0, targetSpeedMps: 1.0, loiterTimeSec: 300, action: 'DOCKING_APPROACH', status: 'PENDING', distanceFromPreviousM: 1500 },
  ],
  geofence: [
    {
      id: 'GEO-01',
      name: 'Harbor Defense Operational Corridor',
      type: 'OPERATIONAL_BOUNDARY',
      coordinates: [
        [12.9900, 80.2550],
        [12.9850, 80.2200],
        [12.9550, 80.2200],
        [12.9550, 80.2450],
        [12.9900, 80.2550],
      ],
      minDepthM: 0,
      maxDepthM: 75,
    }
  ],
};

export const INITIAL_MISSION_PROGRESS: MissionExecutionProgress = {
  missionId: 'MSN-2026-04',
  currentWaypointIndex: 4, // heading to WP 5
  elapsedTimeSec: 5057, // 01:24:17
  remainingTimeSec: 3043, // ~50 min to 02:15:00
  distanceCoveredM: 10530,
  remainingDistanceM: 5670,
  percentComplete: 65,
  progressPercentage: 65,
  currentLegSpeedMps: 2.1,
  positionUncertaintyM: 4.8,
};

// Generates historical telemetry data points for charts (0 to 100 minutes)
export function generateHistoricalTelemetry(minutes: number = 90) {
  const points = [];
  const now = Date.now();
  for (let i = minutes; i >= 0; i--) {
    const t = new Date(now - i * 60 * 1000);
    const progressFrac = (minutes - i) / minutes;
    
    // Depth profile: starts surface, descends to 20m, 35m, then stays 42m
    let depth = 5.0;
    if (i < 80 && i >= 60) depth = 18.0 + Math.sin(i * 0.1) * 2;
    else if (i < 60 && i >= 40) depth = 35.0 + Math.sin(i * 0.15) * 1.5;
    else if (i < 40) depth = 42.3 + Math.sin(i * 0.2) * 0.8;

    // Battery SOC: linear discharge with small thruster variations
    const soc = Math.max(20, 100 - (progressFrac * 24) - (Math.sin(i) * 0.3));
    const voltage = 14.0 + (soc / 100) * 2.6; // 14.0V to 16.6V
    const power = 65 + (Math.sin(i * 0.3) * 8) + (depth > 30 ? 5 : 0);
    const speed = 2.0 + Math.sin(i * 0.2) * 0.3;
    const temp = 25.5 - (depth * 0.02);

    points.push({
      time: t.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      timestamp: t.toISOString(),
      depth: parseFloat(depth.toFixed(1)),
      battery: parseFloat(soc.toFixed(1)),
      soc: parseFloat(soc.toFixed(1)),
      voltage: parseFloat(voltage.toFixed(2)),
      power: parseFloat(power.toFixed(1)),
      powerW: parseFloat(power.toFixed(1)),
      speed: parseFloat(speed.toFixed(2)),
      heading: parseFloat((3.0 + Math.sin(i * 0.1) * 2).toFixed(1)),
      pitch: parseFloat((Math.sin(i * 0.1) * 0.5).toFixed(1)),
      roll: parseFloat((Math.cos(i * 0.1) * 0.5).toFixed(1)),
      temperature: parseFloat(temp.toFixed(1)),
    });
  }
  return points;
}
