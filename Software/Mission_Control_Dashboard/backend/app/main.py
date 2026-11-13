import os
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .database.database import init_db, AsyncSessionLocal
from .api.endpoints import api_router
from .services.mission_service import MissionService
from .services.alert_service import AlertService
from .services.threat_service import ThreatService
from .services.document_service import DocumentService
from .services.telemetry_service import TelemetryService, ws_manager
from .simulation.simulation_engine import simulation_engine
from .adapters.hardware_adapter import adapter_manager

# Background task for physics simulation and telemetry logging
async def simulation_background_loop():
    tick_counter = 0
    while True:
        try:
            # Advance simulation step by 1 second of wall time
            simulation_engine.step(1.0)
            state = simulation_engine.get_current_state()

            # Broadcast over WebSocket
            await ws_manager.broadcast(state)

            # Log to DB every 5 ticks
            tick_counter += 1
            if tick_counter % 5 == 0:
                async with AsyncSessionLocal() as session:
                    await TelemetryService.log_telemetry(session, state)

        except Exception as e:
            # Keep loop resilient
            pass

        await asyncio.sleep(1.0)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize DB schemas
    await init_db()

    # Seed initial data
    async with AsyncSessionLocal() as session:
        await MissionService.seed_initial_missions(session)
        await AlertService.seed_initial_alerts(session)
        await ThreatService.seed_initial_threats(session)
        await DocumentService.seed_initial_documents(session)

    # Launch background simulation ticker
    sim_task = asyncio.create_task(simulation_background_loop())

    yield

    # Shutdown
    sim_task.cancel()

app = FastAPI(
    title="AUSS | Naval Mission Control Center Backend",
    description="Autonomous Underwater Surveillance Submarine — Shore-Station Operations API & Telemetry Engine",
    version="2.4.0",
    lifespan=lifespan
)

# CORS configuration for local and remote deployment
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount REST API
app.include_router(api_router)

# WebSocket Telemetry Endpoint
@app.websocket("/ws/telemetry")
async def websocket_telemetry(websocket: WebSocket):
    await ws_manager.connect(websocket)
    try:
        # Immediately send current state upon connection
        current_state = simulation_engine.get_current_state()
        await websocket.send_json(current_state)
        while True:
            # Keep receiving client messages (ping / commands)
            data = await websocket.receive_text()
    except WebSocketDisconnect:
        ws_manager.disconnect(websocket)
    except Exception:
        ws_manager.disconnect(websocket)

# Mount static frontend if dist exists
dist_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../dist"))
if os.path.exists(dist_dir):
    app.mount("/", StaticFiles(directory=dist_dir, html=True), name="static")
