import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship
from ..database.database import Base

class Operator(Base):
    __tablename__ = "operators"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    display_name = Column(String(100), nullable=False)
    role = Column(String(50), default="SURVEILLANCE_ANALYST") # COMMAND_OFFICER, SYSTEMS_ENGINEER, SURVEILLANCE_ANALYST, OBSERVER
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(String(50), unique=True, index=True, nullable=False) # e.g. AUSS-01
    name = Column(String(100), nullable=False)
    hull_number = Column(String(50), default="1")
    model_profile = Column(String(200), default="Profile A — handbook Table 3.1 + BOM (2x T200, Teensy 4.1, Orin Nano, 4S10P)")
    status = Column(String(50), default="ONLINE")
    operational_mode = Column(String(50), default="AUTONOMOUS")

class Mission(Base):
    __tablename__ = "missions"

    id = Column(Integer, primary_key=True, index=True)
    mission_id = Column(String(50), unique=True, index=True, nullable=False) # e.g. AUSS-SIM-001
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="DRAFT") # DRAFT, APPROVED, TRANSMITTED, IN_PROGRESS, COMPLETED, ABORTED
    target_depth_m = Column(Float, default=14.0)
    total_duration_s = Column(Integer, default=6720) # 112 mins
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    waypoints = relationship("Waypoint", back_populates="mission", cascade="all, delete-orphan", order_by="Waypoint.order")

class Waypoint(Base):
    __tablename__ = "waypoints"

    id = Column(Integer, primary_key=True, index=True)
    mission_id = Column(Integer, ForeignKey("missions.id", ondelete="CASCADE"), nullable=False)
    order = Column(Integer, nullable=False)
    name = Column(String(100), nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    x_m = Column(Float, default=0.0)
    y_m = Column(Float, default=0.0)
    target_depth_m = Column(Float, default=14.0)
    target_speed_mps = Column(Float, default=1.5)
    loiter_s = Column(Integer, default=0)
    action = Column(String(50), default="SURVEY")
    status = Column(String(50), default="PENDING") # PENDING, ACTIVE, REACHED

    mission = relationship("Mission", back_populates="waypoints")

class TelemetryRecord(Base):
    __tablename__ = "telemetry_records"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow, index=True)
    mission_id = Column(String(50), index=True)
    depth_m = Column(Float, nullable=False)
    speed_mps = Column(Float, nullable=False)
    heading_deg = Column(Float, nullable=False)
    pitch_deg = Column(Float, nullable=False)
    roll_deg = Column(Float, nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    x_m = Column(Float, default=0.0)
    y_m = Column(Float, default=0.0)
    battery_soc_pct = Column(Float, nullable=False)
    battery_v = Column(Float, nullable=False)
    battery_a = Column(Float, nullable=False)
    power_w = Column(Float, nullable=False)
    est_endurance_h = Column(Float, nullable=False)
    failsafe_state = Column(String(50), default="NOMINAL")
    nav_uncertainty_m = Column(Float, default=1.0)
    source_label = Column(String(50), default="SIMULATED")

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow, index=True)
    severity = Column(String(50), nullable=False) # CRITICAL, WARNING, HIGH_PRIORITY, INFORMATION
    category = Column(String(50), nullable=False) # POWER, LEAK, COMMS, NAV, COMPUTE, MOTOR
    description = Column(String(500), nullable=False)
    source = Column(String(100), default="SYSTEM")
    acknowledged = Column(Boolean, default=False)
    acknowledged_by = Column(String(100), nullable=True)
    acknowledged_at = Column(DateTime, nullable=True)
    resolved = Column(Boolean, default=False)
    notes = Column(Text, nullable=True)

class ThreatEvent(Base):
    __tablename__ = "threat_events"

    id = Column(Integer, primary_key=True, index=True)
    contact_id = Column(String(50), unique=True, index=True, nullable=False) # DET-NO-005
    timestamp = Column(DateTime, default=datetime.datetime.utcnow, index=True)
    category = Column(String(100), nullable=False) # DIVER, SURFACE_VESSEL, NAVAL_MINE, SUBMARINE, UNKNOWN
    confidence_pct = Column(Float, nullable=False)
    range_m = Column(Float, nullable=True)
    bearing_deg = Column(Float, nullable=True)
    depth_m = Column(Float, nullable=True)
    sensor_source = Column(String(100), default="FLS_SONAR")
    model_details = Column(String(200), default="YOLOv8n-underwater · TensorRT FP16 (Jetson Orin Nano)")
    review_status = Column(String(50), default="UNVERIFIED") # UNVERIFIED, CONFIRMED_HOSTILE, CONFIRMED_NEUTRAL, FALSE_POSITIVE
    reviewed_by = Column(String(100), nullable=True)
    review_timestamp = Column(DateTime, nullable=True)
    priority = Column(String(50), default="HIGH")
    bounding_box = Column(JSON, nullable=True) # {x, y, width, height}
    snapshot_url = Column(String(255), nullable=True)

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    filename = Column(String(255), nullable=False) # stored filename in storage/documents/
    original_name = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    category = Column(String(100), nullable=False) # Master Engineering Handbook, System Architecture, Circuit Diagrams, etc.
    file_size_bytes = Column(Integer, default=0)
    mime_type = Column(String(100), default="application/octet-stream")
    upload_date = Column(DateTime, default=datetime.datetime.utcnow)
    version = Column(String(50), default="1.0")
    checksum_sha256 = Column(String(64), nullable=True)

class SystemConfig(Base):
    __tablename__ = "system_configs"

    id = Column(Integer, primary_key=True, index=True)
    config_key = Column(String(100), unique=True, index=True, nullable=False)
    config_value = Column(Text, nullable=False)
    description = Column(String(255), nullable=True)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow, index=True)
    operator_name = Column(String(100), nullable=False)
    action = Column(String(100), nullable=False)
    details = Column(Text, nullable=True)
