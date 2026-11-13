#!/bin/bash
# ==============================================================================
# AUSS — Autonomous Underwater Surveillance Submarine
# Mission Control Center Launcher (macOS)
# ==============================================================================

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

echo "=============================================================================="
echo "    ⚓ AUSS — NAVAL MISSION CONTROL CENTER"
echo "    Autonomous Underwater Surveillance Submarine Console"
echo "=============================================================================="
echo ""

# Ensure storage directories exist
mkdir -p storage/documents storage/recordings storage/backups

# Check Python environment
if [ -d "backend/venv" ]; then
    PYTHON_EXEC="backend/venv/bin/python3"
    UVICORN_EXEC="backend/venv/bin/uvicorn"
elif command -v python3 &> /dev/null; then
    echo "[*] Initializing local Python virtual environment..."
    python3 -m venv backend/venv
    backend/venv/bin/pip install --upgrade pip
    backend/venv/bin/pip install -r requirements.txt
    PYTHON_EXEC="backend/venv/bin/python3"
    UVICORN_EXEC="backend/venv/bin/uvicorn"
else
    echo "[!] Warning: Python 3 not detected. Opening portable single-file console in client-only simulation..."
    open "$DIR/AUSS_Mission_Control_Center.html"
    exit 0
fi

# Stop any previous instance running on port 8000
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null ; then
    echo "[*] Stopping existing process on port 8000..."
    kill -9 $(lsof -Pi :8000 -sTCP:LISTEN -t) 2>/dev/null
    sleep 1
fi

echo "[*] Starting AUSS FastAPI Telemetry Backend & WebSocket Gateway..."
PYTHONPATH=. "$UVICORN_EXEC" backend.app.main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
echo $BACKEND_PID > .auss_backend.pid

echo "[*] Backend started with PID $BACKEND_PID. Waiting for gateway to become ready..."
sleep 2

# Open Mission Control Console in default browser
echo "[*] Launching Naval Mission Control Center in web browser..."
if command -v open &> /dev/null; then
    open "http://localhost:8000"
fi

echo ""
echo "=============================================================================="
echo "    COMMAND CENTER RUNNING:"
echo "    - Web Dashboard:     http://localhost:8000"
echo "    - Interactive Docs:  http://localhost:8000/docs"
echo "    - WebSocket Stream:  ws://localhost:8000/ws/telemetry"
echo "    - Portable File:     $DIR/AUSS_Mission_Control_Center.html"
echo "=============================================================================="
echo "Press Ctrl+C to terminate AUSS Mission Control Center."
echo ""

# Handle clean shutdown on Ctrl+C
trap 'echo ""; echo "[*] Shutting down AUSS Mission Control Center..."; kill $BACKEND_PID 2>/dev/null; rm -f .auss_backend.pid; echo "[✓] Mission Control stopped."; exit 0' INT TERM

# Wait for backend process
wait $BACKEND_PID
