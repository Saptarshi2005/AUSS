import React, { createContext, useContext, useState, useEffect, ReactNode, useCallback } from 'react';
import {
  NavigationTelemetry,
  PowerTelemetry,
  SensorTelemetry,
  CommunicationTelemetry,
  SubsystemHealthGrid,
  SystemEvent,
  FailsafeState,
  VehicleOperatingMode,
  SystemConnectionState,
  SatcomMobileOriginatedAlert,
  SatcomMobileTerminatedAck,
} from '../types/telemetry';
import { MissionPlan, MissionExecutionProgress, Waypoint } from '../types/mission';
import { ThreatDetectionRecord, ThreatReviewStatus } from '../types/hardware';
import {
  INITIAL_NAVIGATION,
  INITIAL_POWER,
  INITIAL_SENSORS,
  INITIAL_COMMUNICATION,
  INITIAL_HEALTH_GRID,
  INITIAL_EVENTS,
  INITIAL_THREAT_DETECTIONS,
  INITIAL_MISSION_PLAN,
  INITIAL_MISSION_PROGRESS,
  generateHistoricalTelemetry,
} from '../data/mockTelemetry';

export interface TelemetryHistoryPoint {
  time: string;
  timestamp: string;
  depth: number;
  battery: number;
  soc: number;
  voltage: number;
  power: number;
  powerW: number;
  speed: number;
  heading: number;
  pitch: number;
  roll: number;
  temperature: number;
}

export interface ScenarioInfo {
  id: string;
  name: string;
  description: string;
  duration_s: number;
  target_depth_m: number;
  waypoints: number;
}

export const SCENARIOS: ScenarioInfo[] = [
  {
    id: 'AUSS-SIM-001',
    name: 'Harbour survey patrol — nominal',
    description: 'Lawnmower FLS survey of the simulated basin at 12–14 m, return to recovery point, surface GNSS fix and drift discharge (§5.3).',
    duration_s: 6720,
    target_depth_m: 14.0,
    waypoints: 16,
  },
  {
    id: 'AUSS-SIM-002',
    name: 'Deep Trench Bathymetry & DVL Bottom Lock',
    description: 'Cross-section seabed mapping down to 42m with active DVL-A50 acoustic lock and EKF dead-reckoning uncertainty modeling.',
    duration_s: 5400,
    target_depth_m: 42.0,
    waypoints: 12,
  },
  {
    id: 'AUSS-SIM-003',
    name: 'Low-Battery Ascent & Satellite Mast Alert',
    description: 'Failsafe state-machine verification (§4.7): NOMINAL -> LOW_BATT_ASCENT -> SATCOM_TX -> AWAIT_ACK -> DOCK_TRANSIT -> CHARGING.',
    duration_s: 3600,
    target_depth_m: 18.0,
    waypoints: 8,
  },
  {
    id: 'AUSS-SIM-004',
    name: 'Perimeter Threat & Diver Contact Detection',
    description: 'Forward-looking sonar surveillance with YOLOv8 TensorRT object classification (swimmer, naval mine, debris) and analyst review.',
    duration_s: 4800,
    target_depth_m: 12.0,
    waypoints: 10,
  },
  {
    id: 'AUSS-SIM-005',
    name: 'Acoustic Silence & Autonomous Recovery',
    description: 'Loss of acoustic telemetry uplink simulation triggering lost-comms timer and surface loiter transition.',
    duration_s: 3600,
    target_depth_m: 15.0,
    waypoints: 6,
  },
];

interface TelemetryContextType {
  // Operating Mode & Connectivity
  operatingMode: 'SIMULATION' | 'LIVE_HARDWARE';
  setOperatingMode: (mode: 'SIMULATION' | 'LIVE_HARDWARE') => void;
  connectionState: SystemConnectionState;
  vehicleOperatingMode: VehicleOperatingMode;
  setVehicleOperatingMode: (mode: VehicleOperatingMode) => void;
  failsafeState: FailsafeState;
  backendConnected: boolean;
  
  // Real-time Telemetry Data
  navigation: NavigationTelemetry;
  power: PowerTelemetry;
  sensors: SensorTelemetry;
  communication: CommunicationTelemetry;
  healthGrid: SubsystemHealthGrid;
  events: SystemEvent[];
  threats: ThreatDetectionRecord[];
  missionPlan: MissionPlan;
  missionProgress: MissionExecutionProgress;
  telemetryHistory: TelemetryHistoryPoint[];

  // Simulation Timeline Scrubber & Scenarios (Matching Screenshot)
  activeScenarioId: string;
  setScenario: (scenarioId: string) => void;
  setActiveScenario: (scenarioId: string) => void;
  isPaused: boolean;
  setIsPaused: (paused: boolean) => void;
  pauseSimulation: () => void;
  resumeSimulation: () => void;
  restartSimulation: () => void;
  simulationSpeed: number;
  setSimulationSpeed: (speed: number) => void;
  currentTimeS: number;
  setSimulationTime: (timeS: number) => void;
  seekToTime: (timeS: number) => void;
  totalDurationS: number;
  timeline: {
    elapsedFormatted: string;
    totalFormatted: string;
    progressPct: number;
  };

  // Failsafe & Messaging
  satcomAlertPayload: SatcomMobileOriginatedAlert | null;
  satcomAckPayload: SatcomMobileTerminatedAck | null;
  triggerLowBatteryFailsafe: () => void;
  resetFailsafeToNominal: () => void;
  sendMockSatcomAck: (dispositionCode: 0x00 | 0x01 | 0x02) => void;
  
  // Mission Controls
  pauseMission: () => void;
  resumeMission: () => void;
  abortMission: () => void;
  updateWaypoints: (waypoints: Waypoint[]) => void;
  
  // Operator Actions
  acknowledgeEvent: (id: string, operatorName: string) => void;
  reviewThreat: (id: string, status: ThreatReviewStatus, operatorName: string) => void;
  
  // Audio
  audioMuted: boolean;
  isAudioMuted: boolean;
  setAudioMuted: (muted: boolean) => void;
  toggleAudioMute: () => void;
  playTacticalAlertSound: (severity: 'CRITICAL' | 'WARNING' | 'INFO') => void;
}

const TelemetryContext = createContext<TelemetryContextType | undefined>(undefined);

export const TelemetryProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [operatingMode, setOperatingModeState] = useState<'SIMULATION' | 'LIVE_HARDWARE'>('SIMULATION');
  const [connectionState, setConnectionState] = useState<SystemConnectionState>('SIMULATED');
  const [vehicleOperatingMode, setVehicleOperatingMode] = useState<VehicleOperatingMode>('AUTONOMOUS');
  const [failsafeState, setFailsafeState] = useState<FailsafeState>('ST_NOMINAL');
  const [backendConnected, setBackendConnected] = useState<boolean>(false);

  // Active scenario and timeline state matching screenshot
  const [activeScenarioId, setActiveScenarioId] = useState<string>('AUSS-SIM-001');
  const [isPaused, setIsPaused] = useState<boolean>(false);
  const [simulationSpeed, setSimulationSpeed] = useState<number>(10); // 10x default
  const [currentTimeS, setCurrentTimeS] = useState<number>(4020); // T+01:07:00
  const [totalDurationS, setTotalDurationS] = useState<number>(6720); // 01:52:00

  const [navigation, setNavigation] = useState<NavigationTelemetry>({
    ...INITIAL_NAVIGATION,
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
    uncertainty1SigmaM: 9.4,
    uncertainty1Sigma: 9.4,
    positionUncertaintyRadiusM: 9.4,
    xM: 542.1,
    yM: 223.5,
  });

  const [power, setPower] = useState<PowerTelemetry>({
    ...INITIAL_POWER,
    socPct: 77.3,
    soc: 77.3,
    packVoltageV: 16.16,
    voltage: 16.16,
    packCurrentA: 3.92,
    current: 3.92,
    powerW: 63.8,
    estimatedEnduranceHours: 4.1,
    enduranceHours: 4.1,
  });

  const [sensors, setSensors] = useState<SensorTelemetry>(INITIAL_SENSORS);
  const [communication, setCommunication] = useState<CommunicationTelemetry>(INITIAL_COMMUNICATION);
  const [healthGrid, setHealthGrid] = useState<SubsystemHealthGrid>(INITIAL_HEALTH_GRID);
  const [events, setEvents] = useState<SystemEvent[]>(INITIAL_EVENTS);
  const [threats, setThreats] = useState<ThreatDetectionRecord[]>(INITIAL_THREAT_DETECTIONS);
  const [missionPlan, setMissionPlan] = useState<MissionPlan>(INITIAL_MISSION_PLAN);
  const [missionProgress, setMissionProgress] = useState<MissionExecutionProgress>({
    ...INITIAL_MISSION_PROGRESS,
    currentWaypointIndex: 11, // WP12
    progressPercentage: 58.0,
    phase: 'mission · WP11',
  });
  const [telemetryHistory, setTelemetryHistory] = useState<TelemetryHistoryPoint[]>(generateHistoricalTelemetry(90));

  const [satcomAlertPayload, setSatcomAlertPayload] = useState<SatcomMobileOriginatedAlert | null>(null);
  const [satcomAckPayload, setSatcomAckPayload] = useState<SatcomMobileTerminatedAck | null>(null);
  const [audioMuted, setAudioMuted] = useState<boolean>(false);

  // Web Audio Tactical Chime Synthesizer
  const playTacticalAlertSound = useCallback((severity: 'CRITICAL' | 'WARNING' | 'INFO') => {
    if (audioMuted) return;
    try {
      const AudioCtx = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
      if (!AudioCtx) return;
      const ctx = new AudioCtx();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.connect(gain);
      gain.connect(ctx.destination);

      if (severity === 'CRITICAL') {
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(880, ctx.currentTime);
        osc.frequency.setValueAtTime(660, ctx.currentTime + 0.15);
        osc.frequency.setValueAtTime(880, ctx.currentTime + 0.3);
        gain.gain.setValueAtTime(0.2, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.45);
        osc.start();
        osc.stop(ctx.currentTime + 0.45);
      } else if (severity === 'WARNING') {
        osc.type = 'sine';
        osc.frequency.setValueAtTime(587.33, ctx.currentTime);
        osc.frequency.setValueAtTime(739.99, ctx.currentTime + 0.15);
        gain.gain.setValueAtTime(0.15, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.3);
        osc.start();
        osc.stop(ctx.currentTime + 0.3);
      } else {
        osc.type = 'sine';
        osc.frequency.setValueAtTime(440, ctx.currentTime);
        gain.gain.setValueAtTime(0.08, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.005, ctx.currentTime + 0.15);
        osc.start();
        osc.stop(ctx.currentTime + 0.15);
      }
    } catch {
      // AudioContext unavailable or restricted
    }
  }, [audioMuted]);

  // Backend Health Polling & WebSocket connection
  useEffect(() => {
    let ws: WebSocket | null = null;
    let pollInterval: NodeJS.Timeout | null = null;

    const checkBackend = async () => {
      try {
        const resp = await fetch('http://localhost:8000/api/v1/health', { signal: AbortSignal.timeout(1200) });
        if (resp.ok) {
          setBackendConnected(true);
          if (!ws || ws.readyState === WebSocket.CLOSED) {
            connectWebSocket();
          }
        } else {
          setBackendConnected(false);
        }
      } catch {
        setBackendConnected(false);
      }
    };

    const connectWebSocket = () => {
      try {
        ws = new WebSocket('ws://localhost:8000/ws/telemetry');
        ws.onmessage = (event) => {
          try {
            const data = JSON.parse(event.data);
            if (data.navigation) {
              setNavigation((prev) => ({
                ...prev,
                depthM: data.navigation.depth_m ?? prev.depthM,
                speedMps: data.navigation.speed_mps ?? prev.speedMps,
                headingDeg: data.navigation.heading_deg ?? prev.headingDeg,
                pitchDeg: data.navigation.pitch_deg ?? prev.pitchDeg,
                rollDeg: data.navigation.roll_deg ?? prev.rollDeg,
                xM: data.navigation.x_m ?? prev.xM,
                yM: data.navigation.y_m ?? prev.yM,
                uncertainty1SigmaM: data.navigation.uncertainty_1sigma_m ?? prev.uncertainty1SigmaM,
              }));
            }
            if (data.power) {
              setPower((prev) => ({
                ...prev,
                socPct: data.power.battery_soc_pct ?? prev.socPct,
                packVoltageV: data.power.battery_v ?? prev.packVoltageV,
                packCurrentA: data.power.battery_a ?? prev.packCurrentA,
                powerW: data.power.power_w ?? prev.powerW,
                estimatedEnduranceHours: data.power.est_endurance_h ?? prev.estimatedEnduranceHours,
              }));
            }
            if (data.playback) {
              setCurrentTimeS(data.playback.elapsed_s);
              setIsPaused(!data.playback.is_running);
            }
            if (data.vehicle) {
              if (data.vehicle.failsafe_state) {
                setFailsafeState(data.vehicle.failsafe_state as FailsafeState);
              }
            }
          } catch {
            // Ignore malformed WS frames
          }
        };
        ws.onerror = () => {
          setBackendConnected(false);
        };
        ws.onclose = () => {
          setBackendConnected(false);
        };
      } catch {
        setBackendConnected(false);
      }
    };

    checkBackend();
    pollInterval = setInterval(checkBackend, 3000);

    return () => {
      if (pollInterval) clearInterval(pollInterval);
      if (ws) ws.close();
    };
  }, []);

  // Client-side physics simulation ticker (runs smoothly whether backend is alive or offline!)
  useEffect(() => {
    if (isPaused) return;

    const interval = setInterval(() => {
      setCurrentTimeS((prev) => {
        const nextTime = prev + simulationSpeed;
        if (nextTime >= totalDurationS) return totalDurationS;

        // Lawnmower path in local coordinates
        const progressPct = (nextTime / totalDurationS) * 100;
        const legPeriod = 380;
        const leg = Math.floor(nextTime / legPeriod);
        const legProgress = (nextTime % legPeriod) / legPeriod;
        const isEastbound = leg % 2 === 0;

        const xM = isEastbound ? 80.0 + legProgress * 500.0 : 580.0 - legProgress * 500.0;
        const yM = 60.0 + (leg * 45.0) + 10.0 * Math.sin(legProgress * Math.PI);
        const heading = isEastbound ? 88.0 + 3.0 * Math.sin(nextTime * 0.1) : 268.0 + 3.0 * Math.sin(nextTime * 0.1);

        const currentSoc = Math.max(15.0, 100.0 - (progressPct * 0.39));
        const currentV = 12.0 + (currentSoc / 100.0) * (16.8 - 12.0);
        const pwrW = 60.0 + 8.0 * Math.sin(nextTime * 0.05);
        const currentA = pwrW / currentV;

        const depth = 14.0 + 0.3 * Math.sin(nextTime * 0.08);
        const speed = 0.71 + 0.05 * Math.sin(nextTime * 0.04);
        const uncert = 2.0 + 0.0018 * nextTime;

        setNavigation((p) => ({
          ...p,
          depthM: depth,
          speedMps: speed,
          headingDeg: heading,
          pitchDeg: 0.3 * Math.sin(nextTime * 0.15),
          rollDeg: 0.4 * Math.cos(nextTime * 0.12),
          xM: xM,
          yM: yM,
          uncertainty1SigmaM: uncert,
        }));

        setPower((p) => ({
          ...p,
          socPct: currentSoc,
          packVoltageV: currentV,
          packCurrentA: currentA,
          powerW: pwrW,
          estimatedEnduranceHours: Math.max(0.5, ((currentSoc - 20.0) / 100.0 * 504.0) / pwrW),
        }));

        setMissionProgress((p: MissionExecutionProgress) => ({
          ...p,
          progressPercentage: progressPct,
          currentWaypointIndex: Math.min(15, Math.floor(progressPct / 6.25)),
          phase: `mission · WP${Math.min(16, Math.floor(progressPct / 6.25) + 1)}`,
        }));

        return nextTime;
      });
    }, 1000);

    return () => clearInterval(interval);
  }, [isPaused, simulationSpeed, totalDurationS]);

  // Simulation Controls
  const pauseSimulation = () => {
    setIsPaused(true);
    fetch('http://localhost:8000/api/v1/simulation/control', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action: 'pause' }),
    }).catch(() => {});
  };

  const resumeSimulation = () => {
    setIsPaused(false);
    fetch('http://localhost:8000/api/v1/simulation/control', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action: 'resume' }),
    }).catch(() => {});
  };

  const restartSimulation = () => {
    setCurrentTimeS(0);
    setIsPaused(false);
    fetch('http://localhost:8000/api/v1/simulation/control', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action: 'restart' }),
    }).catch(() => {});
  };

  const setSimulationTime = (timeS: number) => {
    setCurrentTimeS(timeS);
    fetch('http://localhost:8000/api/v1/simulation/control', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action: 'set_time', time_s: timeS }),
    }).catch(() => {});
  };

  const setScenario = (scenarioId: string) => {
    setActiveScenarioId(scenarioId);
    const scen = SCENARIOS.find((s) => s.id === scenarioId);
    if (scen) {
      setTotalDurationS(scen.duration_s);
      setCurrentTimeS(0);
      setNavigation((p) => ({ ...p, depthM: scen.target_depth_m }));
    }
    fetch('http://localhost:8000/api/v1/simulation/control', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action: 'set_scenario', scenario_id: scenarioId }),
    }).catch(() => {});
  };

  const setOperatingMode = (mode: 'SIMULATION' | 'LIVE_HARDWARE') => {
    setOperatingModeState(mode);
    setConnectionState(mode === 'SIMULATION' ? 'SIMULATED' : 'CONNECTED');
  };

  const triggerLowBatteryFailsafe = () => {
    setFailsafeState('ST_LOW_BATT_ASCENT');
    playTacticalAlertSound('CRITICAL');
  };

  const resetFailsafeToNominal = () => {
    setFailsafeState('ST_NOMINAL');
    playTacticalAlertSound('INFO');
  };

  const sendMockSatcomAck = (dispositionCode: 0x00 | 0x01 | 0x02) => {
    setSatcomAckPayload({
      msgType: 0x81,
      messageType: 0x81,
      echoVehicleId: 1,
      echoSeq: 104,
      dispositionCode: dispositionCode,
      crc16: '0x5A1F',
      hmacSignature: 'SHA256:4a8b...',
      dispositionDescription: 'ACK received from Naval Shore Gateway',
    });
    setFailsafeState('ST_DOCK_TRANSIT');
  };

  const pauseMission = () => setIsPaused(true);
  const resumeMission = () => setIsPaused(false);
  const abortMission = () => {
    triggerLowBatteryFailsafe();
  };

  const updateWaypoints = (wps: Waypoint[]) => {
    setMissionPlan((p) => ({ ...p, waypoints: wps }));
  };

  const acknowledgeEvent = (id: string, operatorName: string) => {
    setEvents((prev) =>
      prev.map((e) => (e.id === id ? { ...e, acknowledged: true, acknowledgedBy: operatorName } : e))
    );
    fetch(`http://localhost:8000/api/v1/alerts/${id}/acknowledge`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ operator_name: operatorName }),
    }).catch(() => {});
  };

  const reviewThreat = (id: string, status: ThreatReviewStatus, operatorName: string) => {
    setThreats((prev) =>
      prev.map((t) => (t.id === id ? { ...t, reviewStatus: status, reviewedBy: operatorName } : t))
    );
    fetch(`http://localhost:8000/api/v1/threats/${id}/review`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ review_status: status, operator_name: operatorName }),
    }).catch(() => {});
  };

  const formatTime = (secs: number) => {
    const h = Math.floor(secs / 3600).toString().padStart(2, '0');
    const m = Math.floor((secs % 3600) / 60).toString().padStart(2, '0');
    const s = Math.floor(secs % 60).toString().padStart(2, '0');
    return `T+${h}:${m}:${s}`;
  };

  const timeline = {
    elapsedFormatted: formatTime(currentTimeS),
    totalFormatted: formatTime(totalDurationS),
    progressPct: Math.min(100, (currentTimeS / totalDurationS) * 100),
  };

  return (
    <TelemetryContext.Provider
      value={{
        operatingMode,
        setOperatingMode,
        connectionState,
        vehicleOperatingMode,
        setVehicleOperatingMode,
        failsafeState,
        backendConnected,

        navigation,
        power,
        sensors,
        communication,
        healthGrid,
        events,
        threats,
        missionPlan,
        missionProgress,
        telemetryHistory,

        activeScenarioId,
        setScenario,
        setActiveScenario: setScenario,
        isPaused,
        setIsPaused,
        pauseSimulation,
        resumeSimulation,
        restartSimulation,
        simulationSpeed,
        setSimulationSpeed,
        currentTimeS,
        setSimulationTime,
        seekToTime: (t: number) => setCurrentTimeS(t),
        totalDurationS,
        timeline,

        satcomAlertPayload,
        satcomAckPayload,
        triggerLowBatteryFailsafe,
        resetFailsafeToNominal,
        sendMockSatcomAck,

        pauseMission,
        resumeMission,
        abortMission,
        updateWaypoints,

        acknowledgeEvent,
        reviewThreat,

        audioMuted,
        isAudioMuted: audioMuted,
        setAudioMuted,
        toggleAudioMute: () => setAudioMuted(!audioMuted),
        playTacticalAlertSound,
      }}
    >
      {children}
    </TelemetryContext.Provider>
  );
};

export const useTelemetry = () => {
  const context = useContext(TelemetryContext);
  if (!context) {
    throw new Error('useTelemetry must be used within a TelemetryProvider');
  }
  return context;
};
