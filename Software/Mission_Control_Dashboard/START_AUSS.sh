#!/bin/bash
# ==============================================================================
# AUSS — Autonomous Underwater Surveillance Submarine
# Mission Control Center Launcher (Linux)
# ==============================================================================

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

echo "=============================================================================="
echo "    ⚓ AUSS — NAVAL MISSION CONTROL CENTER"
echo "    Autonomous Underwater Surveillance Submarine Console"
echo "=============================================================================="

mkdir -p storage/documents storage/recordings storage/backups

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
    echo "[!] Warning: Python 3 not detected. Opening portable single-file console..."
    xdg-open "$DIR/AUSS_Mission_Control_Center.html" 2>/dev/null || sensible-browser "$DIR/AUSS_Mission_Control_Center.html" 2>/dev/null
    exit 0
fi

# Stop any previous instance running on port 8000
if command -v fuser &> /dev/null; then
    fuser -k 8000/tcp 2>/dev/null
elif command -v lsof &> /dev/null; then
    kill -9 $(lsof -t -i:8000) 2>/dev/null
fi

echo "[*] Starting AUSS FastAPI Telemetry Backend..."
PYTHONPATH=. "$UVICORN_EXEC" backend.app.main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
echo $BACKEND_PID > .auss_backend.pid

sleep 2

if command -v xdg-open &> /dev/null; then
    xdg-open "http://localhost:8000" &
elif command -v sensible-browser &> /dev/null; then
    sensible-browser "http://localhost:8000" &
fi

echo ""
echo "=============================================================================="
echo "    COMMAND CENTER RUNNING AT: http://localhost:8000"
echo "=============================================================================="
echo "Press Ctrl+C to terminate."

trap 'kill $BACKEND_PID 2>/dev/null; rm -f .auss_backend.pid; exit 0' INT TERM
wait $BACKEND_PID
