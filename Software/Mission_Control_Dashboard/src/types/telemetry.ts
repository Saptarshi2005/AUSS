// Telemetry & Hardware Types for AUSS Naval Mission Control Center
// Primary reference: UPDATED_MASTER_ENGINEERING_REFERENCE_HANDBOOK.docx & AUSS_Hardware_BOM.xlsx

export type VehicleOperatingMode = 
  | 'AUTONOMOUS' 
  | 'SURVEILLANCE_PATROL' 
  | 'STATION_KEEPING' 
  | 'FAILSAFE_ASCENT' 
  | 'SATCOM_HOLD' 
  | 'DOCK_APPROACH' 
  | 'CHARGING' 
  | 'MANUAL_OVERRIDE';

export type SystemConnectionState = 
  | 'SIMULATED' 
  | 'CONNECTED' 
  | 'DISCONNECTED' 
  | 'LINK_TIMEOUT' 
  | 'AWAITING_INTEGRATION'
  | 'LIVE'
  | 'ONLINE'
  | 'OFFLINE';

// Failsafe State Machine per Handbook §4.7 & Table 4.1
export type FailsafeState = 
  | 'ST_NOMINAL'          // Power-on default; normal mission execution
  | 'ST_LOW_BATT_ASCENT'  // SOC <= 20%; positive-buoyancy ascent
  | 'ST_SATCOM_TX'        // Surfaced; burst Mobile-Originated Alert (Table 9.1)
  | 'ST_AWAIT_ACK'        // Station-keeping; 120s retry interval, max 6 attempts (12 min)
  | 'ST_DOCK_TRANSIT'     // Submerge and transit to dock upon ACK or ACK_TIMEOUT
  | 'ST_CHARGING';        // Coupled to dock via LCC-LCC Resonant WPT

export type PositionSource = 
  | 'DEAD_RECKONING' 
  | 'DVL_AIDED_EKF' 
  | 'SURFACE_GNSS_FIX' 
  | 'SIMULATED_SITL';

export interface NavigationTelemetry {
  latitude: number;
  longitude: number;
  depthM: number;
  depth: number;
  speedMps: number;
  speed: number;
  headingDeg: number;
  heading: number;
  pitchDeg: number;
  pitch: number;
  rollDeg: number;
  roll: number;
  xM: number;
  yM: number;
  uncertainty1SigmaM: number;
  uncertainty1Sigma: number;
  positionUncertaintyRadiusM: number; // Covariance growth underwater per §5.3
  linearVelocity: { u: number; v: number; w: number }; // Surge, Sway, Heave (m/s)
  angularVelocity: { p: number; q: number; r: number }; // Roll, Pitch, Yaw rate (rad/s)
  dvlVelocity: { vx: number; vy: number; vz: number; valid: boolean };
  positionSource: PositionSource;
  gnssAvailable: boolean;
  gnssFixQuality: number; // HDOP / satellites
  dvlBottomTrackLock: boolean;
  dvlAltitudeM: number;
  lastSurfaceFixTimestamp: string | null;
}

export interface PowerTelemetry {
  socPct: number; // State of Charge 0-100%
  soc: number;
  packVoltageV: number; // 14.4V nominal 4S, 16.8V max
  voltage: number;
  currentDrawA: number;
  packCurrentA: number;
  current: number;
  powerDrawWatts: number;
  powerW: number;
  remainingEnergyWh: number;
  estimatedEnduranceHours: number;
  enduranceHours: number;
  bmsTemperatureC: number;
  cellVoltages: [number, number, number, number]; // 4S cells
  bmsFaultStatus: string;
  configuredVoltageStandard: '4S_14.4V' | '6S_22.2V' | '24V_INDUSTRIAL' | '48V_LEGACY';
}

export interface SensorTelemetry {
  pressureBar: number;
  calculatedDepthM: number;
  waterTemperatureC: number;
  waterDensityKgM3: number;
  acousticVelocityMps: number; // 1500 m/s standard
  forwardSonarStatus: 'ONLINE' | 'STANDBY' | 'DEGRADED' | 'NOT_INSTALLED';
  opticalCameraStatus: 'STREAMING' | 'RECORDING' | 'OFFLINE';
  lowLightCameraStatus: 'STREAMING' | 'STANDBY' | 'NOT_INSTALLED';
  thermalCameraStatus: 'DEMO_MODE' | 'NOT_INSTALLED' | 'ONLINE';
  storageNvmeFreeGb: number;
  storageSdFreeMb: number;
}

export interface CommunicationTelemetry {
  acousticModemStatus: 'CONNECTED' | 'TRANSMITTING' | 'RECEIVING' | 'IDLE' | 'TIMEOUT';
  acousticBitrateBps: number; // 64 bps (Water Linked M64) to 500 bps
  acousticQueueLength: number;
  lastAcousticTimestamp: string;
  satcomStatus: 'SURFACED_READY' | 'SUBMERGED_DISABLED' | 'TRANSMITTING' | 'AWAITING_ACK' | 'NOT_PERMITTED';
  satcomAttemptsRemaining: number; // out of 6 attempts
  lastSatcomUplinkTime: string | null;
  lastAckReceivedTime: string | null;
  lastAckDisposition: '0x00_PROCEED_TO_DOCK' | '0x01_REDIRECTED' | '0x02_HOLD_ON_SURFACE' | null;
  groundStationStatus: 'INGESTION_NOMINAL' | 'DEGRADED' | 'STANDBY';
}

export interface SubsystemStatus {
  state: 'HEALTHY' | 'WARNING' | 'FAULT' | 'OFFLINE' | 'UNVERIFIED';
  message: string;
  lastCheckTime: string;
  errorCode?: string;
}

export interface SubsystemHealthGrid {
  powerSystem: SubsystemStatus;
  propulsion: SubsystemStatus;
  flightController: SubsystemStatus; // Teensy 4.1
  companionComputer: SubsystemStatus; // Jetson Orin Nano
  navigationSensors: SubsystemStatus; // VN-100 & DVL A50
  sonarAndImaging: SubsystemStatus;
  communicationAcoustic: SubsystemStatus;
  communicationSatcom: SubsystemStatus;
  variableBallastSystem: SubsystemStatus;
  dataLogging: SubsystemStatus;
}

// 8-Byte Bit-Packed Acoustic Telemetry Struct per Handbook §7.2.2
export interface AcousticPackedFrame {
  rawHex: string;
  threatType: '00_CLEAR' | '01_DIVER' | '10_MINE' | '11_USO';
  batteryLvl: number; // 0-63 (6 bits)
  depthM: number; // 0-1023 m (10 bits)
  latScaled: number; // 23 bits
  lonScaled: number; // 23 bits
  decodedLat: number;
  decodedLon: number;
  timestamp: string;
}

// Mobile-Originated Low-Battery Alert Schema per Handbook Table 9.1
export interface SatcomMobileOriginatedAlert {
  msgType?: number;
  messageType?: number;
  vehicleId: number; // Hull number
  seq: number; // Monotonic sequence number (idempotency key)
  timestamp: number; // Unix epoch seconds
  latitude: number; // Fixed-point degrees from surface GNSS fix
  longitude: number;
  fixQuality: { satCount: number; hdop: number };
  socPct: number;
  dockId: number;
  attempt: number; // 1 to 6
  crc16: string;
  hmacVerified: boolean;
}

// Mobile-Terminated Acknowledgement Contract per Handbook §9.3
export interface SatcomMobileTerminatedAck {
  msgType?: number;
  messageType?: number;
  echoVehicleId: number;
  echoSeq: number;
  dispositionCode: 0x00 | 0x01 | 0x02; // 0x00=dock, 0x01=redirect, 0x02=hold surface
  substituteDockId?: number;
  crc16: string;
  hmacSignature: string;
  dispositionDescription: string;
}

export interface SystemEvent {
  id: string;
  timestamp: string;
  category: 'NAVIGATION' | 'POWER' | 'SENSOR' | 'COMMUNICATION' | 'SAFETY' | 'MISSION' | 'AI_THREAT';
  severity: 'CRITICAL' | 'WARNING' | 'ADVISORY' | 'INFO';
  description: string;
  subsystem: string;
  acknowledged: boolean;
  acknowledgedBy?: string;
  actionRequired?: string;
}

export interface MissionExecutionProgress {
  currentWaypointIndex: number;
  totalWaypoints?: number;
  distanceCoveredM: number;
  distanceRemainingM?: number;
  remainingDistanceM?: number;
  estimatedTimeRemainingSec?: number;
  remainingTimeSec?: number;
  progressPercentage: number;
  percentComplete?: number;
  elapsedTimeSec?: number;
  missionId?: string;
  currentLegSpeedMps?: number;
  positionUncertaintyM?: number;
  phase?: string;
}
