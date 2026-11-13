// Hardware Inventory, Engineering Conflicts & AI Detection Types
// Directly derived from UPDATED_MASTER_ENGINEERING_REFERENCE_HANDBOOK and AUSS_Hardware_BOM.xlsx

export interface HardwareComponentItem {
  id: string;
  subsystem: 'COMPUTING' | 'NAVIGATION' | 'DETECTION' | 'COMMUNICATION' | 'POWER' | 'PROPULSION' | 'MECHANICAL';
  componentName: string;
  manufacturerOrVendor: string;
  model: string;
  purpose: string;
  interfaceType: string;
  supplyVoltage: string;
  powerDrawWatts: string;
  depthRatingM: number;
  integrationStatus: 'VERIFIED_MVP' | 'RECOMMENDED_TIER' | 'ALTERNATIVE_STUB' | 'UNRESOLVED_CONFLICT';
  handbookReference: string;
  datasheetAvailable: boolean;
  notes: string;
}

export interface EngineeringConflictItem {
  id: string; // C1 to C15
  title: string;
  handbookSpecification: string;
  hardwareRealityOrAlternative: string;
  selectedResolution: string;
  status: 'RESOLVED_IN_DASHBOARD' | 'PENDING_PHYSICAL_BENCH_TEST' | 'REQUIRES_SPONSOR_APPROVAL';
  impactLevel: 'CRITICAL_SAFETY' | 'ELECTRICAL_RISK' | 'MECHANICAL_FIT' | 'SOFTWARE_TIMING';
  notes: string;
}

export interface OpenQuestionItem {
  id: number;
  question: string;
  currentDashboardAssumption: string;
  options: string[];
}

export type ThreatClassificationCategory = 
  | 'DIVER' 
  | 'NAVAL_MINE' 
  | 'SUBMARINE' 
  | 'UNIDENTIFIED_OBJECT' 
  | 'SONAR_ANOMALY' 
  | 'HARBOR_OBSTRUCTION';

export type ThreatReviewStatus = 
  | 'UNVERIFIED' 
  | 'CONFIRMED_HOSTILE' 
  | 'CONFIRMED_NEUTRAL' 
  | 'FALSE_POSITIVE' 
  | 'ESCALATED';

export interface ThreatDetectionRecord {
  id: string;
  timestamp: string;
  category: ThreatClassificationCategory;
  confidencePct: number;
  estimatedRangeM: number;
  bearingDeg: number;
  depthM: number;
  sensorSource: 'FORWARD_LOOKING_SONAR_TENSORRT' | 'OPTICAL_CAMERA_YOLOV8' | 'ACOUSTIC_ANOMALY';
  modelDetails: {
    architecture: 'YOLOv8n-underwater';
    runtime: 'NVIDIA TensorRT 8.6 (FP16)';
    platform: 'Jetson Orin Nano (Super Dev Kit)';
    inferenceTimeMs: number;
    fps: number;
  };
  reviewStatus: ThreatReviewStatus;
  reviewedBy?: string;
  reviewTimestamp?: string;
  boundingBox: {
    x: number; // percentage (0-100)
    y: number;
    width: number;
    height: number;
  };
  snapshotUrl?: string;
  acousticSignatureFrequencyHz?: number;
}
