import os
import json
import shutil
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from ..database.database import get_db, DEFAULT_SQLITE_PATH
from ..schemas.schemas import (
    MissionCreate, MissionResponse, AlertSchema, AlertAckRequest,
    ThreatEventSchema, ThreatReviewRequest, DocumentSchema,
    SimulationControlRequest, SystemConfigSchema, OperatorSchema
)
from ..services.mission_service import MissionService
from ..services.alert_service import AlertService
from ..services.threat_service import ThreatService
from ..services.document_service import DocumentService
from ..services.telemetry_service import TelemetryService, ws_manager
from ..simulation.simulation_engine import simulation_engine
from ..adapters.hardware_adapter import adapter_manager

api_router = APIRouter(prefix="/api/v1")

@api_router.get("/health")
async def health_check():
    return {
        "status": "HEALTHY",
        "service": "AUSS Mission Control Backend",
        "version": "2.4-DEFENSE",
        "database": "SQLite (Persistent)",
        "active_adapter": adapter_manager.get_active().get_adapter_type(),
        "simulation_running": simulation_engine.is_running,
        "active_scenario": simulation_engine.active_scenario_id,
    }

# --- Telemetry Endpoints ---
@api_router.get("/telemetry/live")
async def get_live_telemetry():
    adapter = adapter_manager.get_active()
    return await adapter.read_telemetry()

@api_router.get("/telemetry/history")
async def get_telemetry_history(limit: int = 100, window_minutes: Optional[int] = None, db: AsyncSession = Depends(get_db)):
    records = await TelemetryService.get_history(db, limit, window_minutes)
    return records

# --- Simulation Controls ---
@api_router.post("/simulation/control")
async def control_simulation(req: SimulationControlRequest):
    if req.action == "pause":
        simulation_engine.pause()
    elif req.action == "resume":
        simulation_engine.resume()
    elif req.action == "restart":
        simulation_engine.restart()
    elif req.action == "set_speed" and req.speed is not None:
        simulation_engine.set_speed(req.speed)
    elif req.action == "set_time" and req.time_s is not None:
        simulation_engine.set_time(req.time_s)
    elif req.action == "set_scenario" and req.scenario_id is not None:
        simulation_engine.set_scenario(req.scenario_id)
    else:
        raise HTTPException(status_code=400, detail="Invalid simulation action")

    return {
        "success": True,
        "action": req.action,
        "state": simulation_engine.get_current_state()
    }

# --- Missions Endpoints ---
@api_router.get("/missions", response_model=List[MissionResponse])
async def list_missions(db: AsyncSession = Depends(get_db)):
    return await MissionService.get_all_missions(db)

@api_router.get("/missions/{mission_id_str}", response_model=MissionResponse)
async def get_mission(mission_id_str: str, db: AsyncSession = Depends(get_db)):
    mission = await MissionService.get_mission_by_id(db, mission_id_str)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    return mission

@api_router.post("/missions", response_model=MissionResponse)
async def create_mission(mission_data: MissionCreate, db: AsyncSession = Depends(get_db)):
    return await MissionService.create_mission(db, mission_data)

@api_router.delete("/missions/{mission_id_str}")
async def delete_mission(mission_id_str: str, db: AsyncSession = Depends(get_db)):
    deleted = await MissionService.delete_mission(db, mission_id_str)
    if not deleted:
        raise HTTPException(status_code=404, detail="Mission not found")
    return {"success": True, "message": f"Mission {mission_id_str} deleted"}

# --- Alerts Endpoints ---
@api_router.get("/alerts", response_model=List[AlertSchema])
async def list_alerts(severity: Optional[str] = None, unack_only: bool = False, db: AsyncSession = Depends(get_db)):
    return await AlertService.get_alerts(db, severity, unack_only)

@api_router.post("/alerts/{alert_id}/acknowledge", response_model=AlertSchema)
async def acknowledge_alert(alert_id: int, req: AlertAckRequest, db: AsyncSession = Depends(get_db)):
    alert = await AlertService.acknowledge_alert(db, alert_id, req.operator_name, req.notes)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert

# --- Threat Events Endpoints ---
@api_router.get("/threats", response_model=List[ThreatEventSchema])
async def list_threats(status: Optional[str] = None, db: AsyncSession = Depends(get_db)):
    return await ThreatService.get_threats(db, status)

@api_router.post("/threats/{contact_id}/review", response_model=ThreatEventSchema)
async def review_threat(contact_id: str, req: ThreatReviewRequest, db: AsyncSession = Depends(get_db)):
    updated = await ThreatService.review_threat(db, contact_id, req.review_status, req.operator_name, req.notes)
    if not updated:
        raise HTTPException(status_code=404, detail="Threat contact not found")
    return updated

# --- Document Management Endpoints ---
@api_router.get("/documents", response_model=List[DocumentSchema])
async def list_documents(category: Optional[str] = None, search: Optional[str] = None, db: AsyncSession = Depends(get_db)):
    return await DocumentService.get_all_documents(db, category, search)

@api_router.post("/documents/upload", response_model=DocumentSchema)
async def upload_document(
    file: UploadFile = File(...),
    title: str = Form(...),
    category: str = Form(...),
    version: str = Form("1.0"),
    db: AsyncSession = Depends(get_db)
):
    content = await file.read()
    return await DocumentService.save_uploaded_file(db, content, file.filename, title, category, version)

@api_router.get("/documents/{doc_id}/download")
async def download_document(doc_id: int, db: AsyncSession = Depends(get_db)):
    doc = await DocumentService.get_document_by_id(db, doc_id)
    if not doc or not os.path.exists(doc.file_path):
        raise HTTPException(status_code=404, detail="Document file not found on disk")
    return FileResponse(doc.file_path, filename=doc.original_name, media_type=doc.mime_type)

@api_router.delete("/documents/{doc_id}")
async def delete_document(doc_id: int, db: AsyncSession = Depends(get_db)):
    deleted = await DocumentService.delete_document(db, doc_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"success": True, "message": "Document deleted"}

# --- Hardware & Safety Commands ---
@api_router.get("/hardware/status")
async def get_hardware_status():
    adapter = adapter_manager.get_active()
    return {
        "active_adapter": adapter.get_adapter_type(),
        "connected": adapter.is_connected(),
        "mode": "SIMULATION" if adapter.get_adapter_type() == "SIMULATION" else "LIVE_HARDWARE",
        "safety_interlock": "ARMED_AND_PROTECTED"
    }

@api_router.post("/hardware/command")
async def send_hardware_command(command: str = Form(...), role: str = Form("SURVEILLANCE_ANALYST")):
    adapter = adapter_manager.get_active()
    result = await adapter.send_command(command, {}, role)
    return result

# --- Database Backup & Restore ---
@api_router.get("/database/backup")
async def backup_database():
    if not os.path.exists(DEFAULT_SQLITE_PATH):
        raise HTTPException(status_code=404, detail="Database file not found")
    return FileResponse(DEFAULT_SQLITE_PATH, filename="auss_control_backup.db", media_type="application/x-sqlite3")

@api_router.post("/database/restore")
async def restore_database(file: UploadFile = File(...)):
    content = await file.read()
    temp_path = DEFAULT_SQLITE_PATH + ".restore_tmp"
    with open(temp_path, "wb") as f:
        f.write(content)
    shutil.move(temp_path, DEFAULT_SQLITE_PATH)
    return {"success": True, "message": "Database restored successfully. Changes are now active."}
