from pydantic import BaseModel, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime

class WaypointSchema(BaseModel):
    id: Optional[int] = None
    order: int
    name: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    x_m: float = 0.0
    y_m: float = 0.0
    target_depth_m: float = 14.0
    target_speed_mps: float = 1.5
    loiter_s: int = 0
    action: str = "SURVEY"
    status: str = "PENDING"

    model_config = ConfigDict(from_attributes=True)

class MissionCreate(BaseModel):
    mission_id: str
    name: str
    description: Optional[str] = None
    target_depth_m: float = 14.0
    total_duration_s: int = 6720
    waypoints: List[WaypointSchema] = []

class MissionResponse(BaseModel):
    id: int
    mission_id: str
    name: str
    description: Optional[str] = None
    status: str
    target_depth_m: float
    total_duration_s: int
    created_at: datetime
    updated_at: datetime
    waypoints: List[WaypointSchema] = []

    model_config = ConfigDict(from_attributes=True)

class TelemetryRecordSchema(BaseModel):
    id: Optional[int] = None
    timestamp: datetime
    mission_id: str
    depth_m: float
    speed_mps: float
    heading_deg: float
    pitch_deg: float
    roll_deg: float
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    x_m: float = 0.0
    y_m: float = 0.0
    battery_soc_pct: float
    battery_v: float
    battery_a: float
    power_w: float
    est_endurance_h: float
    failsafe_state: str = "NOMINAL"
    nav_uncertainty_m: float = 1.0
    source_label: str = "SIMULATED"

    model_config = ConfigDict(from_attributes=True)

class AlertSchema(BaseModel):
    id: int
    timestamp: datetime
    severity: str
    category: str
    description: str
    source: str
    acknowledged: bool
    acknowledged_by: Optional[str] = None
    acknowledged_at: Optional[datetime] = None
    resolved: bool
    notes: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class AlertAckRequest(BaseModel):
    operator_name: str
    notes: Optional[str] = None

class ThreatEventSchema(BaseModel):
    id: int
    contact_id: str
    timestamp: datetime
    category: str
    confidence_pct: float
    range_m: Optional[float] = None
    bearing_deg: Optional[float] = None
    depth_m: Optional[float] = None
    sensor_source: str
    model_details: str
    review_status: str
    reviewed_by: Optional[str] = None
    review_timestamp: Optional[datetime] = None
    priority: str
    bounding_box: Optional[Dict[str, Any]] = None
    snapshot_url: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class ThreatReviewRequest(BaseModel):
    review_status: str # CONFIRMED_HOSTILE, CONFIRMED_NEUTRAL, FALSE_POSITIVE
    operator_name: str
    notes: Optional[str] = None

class DocumentSchema(BaseModel):
    id: int
    title: str
    filename: str
    original_name: str
    file_path: str
    category: str
    file_size_bytes: int
    mime_type: str
    upload_date: datetime
    version: str
    checksum_sha256: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class SimulationControlRequest(BaseModel):
    action: str # pause, resume, restart, set_speed, set_time, set_scenario
    speed: Optional[int] = None
    time_s: Optional[int] = None
    scenario_id: Optional[str] = None

class SystemConfigSchema(BaseModel):
    config_key: str
    config_value: str
    description: Optional[str] = None

class OperatorSchema(BaseModel):
    id: int
    username: str
    display_name: str
    role: str
    active: bool

    model_config = ConfigDict(from_attributes=True)
