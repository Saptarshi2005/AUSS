import json
import asyncio
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from fastapi import WebSocket
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..models.models import TelemetryRecord
from ..simulation.simulation_engine import simulation_engine

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, data: Dict[str, Any]):
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_json(data)
            except Exception:
                disconnected.append(connection)
        for dead_conn in disconnected:
            self.disconnect(dead_conn)

ws_manager = ConnectionManager()

class TelemetryService:
    @staticmethod
    async def log_telemetry(db: AsyncSession, state: Dict[str, Any]):
        nav = state.get("navigation", {})
        pwr = state.get("power", {})
        veh = state.get("vehicle", {})

        record = TelemetryRecord(
            timestamp=datetime.utcnow(),
            mission_id=veh.get("mission_id", "AUSS-SIM-001"),
            depth_m=nav.get("depth_m", 14.0),
            speed_mps=nav.get("speed_mps", 0.71),
            heading_deg=nav.get("heading_deg", 3.0),
            pitch_deg=nav.get("pitch_deg", 0.0),
            roll_deg=nav.get("roll_deg", 0.0),
            latitude=nav.get("latitude"),
            longitude=nav.get("longitude"),
            x_m=nav.get("x_m", 542.1),
            y_m=nav.get("y_m", 223.5),
            battery_soc_pct=pwr.get("battery_soc_pct", 77.3),
            battery_v=pwr.get("battery_v", 16.16),
            battery_a=pwr.get("battery_a", 3.92),
            power_w=pwr.get("power_w", 63.8),
            est_endurance_h=pwr.get("est_endurance_h", 4.1),
            failsafe_state=veh.get("failsafe_state", "NOMINAL"),
            nav_uncertainty_m=nav.get("uncertainty_1sigma_m", 9.4),
            source_label=veh.get("data_source", "SIMULATED")
        )
        db.add(record)
        await db.commit()

    @staticmethod
    async def get_history(db: AsyncSession, limit: int = 100, window_minutes: Optional[int] = None) -> List[TelemetryRecord]:
        query = select(TelemetryRecord).order_by(TelemetryRecord.timestamp.desc())
        if window_minutes:
            cutoff = datetime.utcnow() - timedelta(minutes=window_minutes)
            query = query.where(TelemetryRecord.timestamp >= cutoff)
        query = query.limit(limit)
        result = await db.execute(query)
        records = list(result.scalars().all())
        records.reverse() # chronological order for plotting
        return records
