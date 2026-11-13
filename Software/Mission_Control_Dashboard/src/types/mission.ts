// Mission Planning & Execution Types for AUSS Naval Mission Control Center

export type MissionExecutionState = 
  | 'PLANNING' 
  | 'APPROVED' 
  | 'TRANSMITTED' 
  | 'ACKNOWLEDGED' 
  | 'EXECUTING' 
  | 'PAUSED' 
  | 'ABORTED' 
  | 'COMPLETED';

export type WaypointAction = 
  | 'SURVEILLANCE' 
  | 'HOVER_STATION' 
  | 'MINE_RECON' 
  | 'SONAR_BATHYMETRY' 
  | 'SURFACE_GNSS_FIX' 
  | 'DOCKING_APPROACH' 
  | 'RETURN_TO_BASE';

export interface Waypoint {
  id: string;
  order?: number;
  name: string;
  latitude: number;
  longitude: number;
  targetDepthM?: number;
  targetSpeedMps?: number;
  loiterTimeSec?: number;
  action?: WaypointAction;
  status?: 'PENDING' | 'ACTIVE' | 'REACHED' | 'BYPASSED' | 'COMPLETED';
  distanceFromPreviousM?: number;
  // Local grid navigation fields:
  x?: number;
  y?: number;
  depth?: number;
  speed?: number;
  acceptanceRadius?: number;
  toleranceRadiusM?: number;
  loiterTimeS?: number;
  actionCommand?: string;
  description?: string;
}

export interface GeofenceZone {
  id: string;
  name: string;
  type: 'OPERATIONAL_BOUNDARY' | 'EXCLUSION_SHALLOW' | 'HARBOR_CORRIDOR' | 'SUBSEA_HAZARD';
  coordinates: [number, number][]; // [Lat, Lon]
  minDepthM: number;
  maxDepthM: number;
}

export type { MissionExecutionProgress } from './telemetry';

export interface MissionPlan {
  id: string;
  name: string;
  code: string;
  objective: string;
  priority: 'ROUTINE' | 'TACTICAL' | 'CRITICAL_DEFENSE';
  state: MissionExecutionState;
  createdAt: string;
  plannedStartTime: string;
  estimatedDurationSec: number;
  totalDistanceM: number;
  estimatedEnergyWh: number;
  assignedVehicleId: string;
  waypoints: Waypoint[];
  geofence: GeofenceZone[];
  dockTargetId: number;
  notes?: string;
}
