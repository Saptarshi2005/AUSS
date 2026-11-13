#!/bin/bash
# ==============================================================================
# AUSS — Autonomous Underwater Surveillance Submarine
# Mission Control Center Shutdown Script (macOS / Linux)
# ==============================================================================

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

echo "[*] Stopping AUSS Mission Control Center processes..."

if [ -f .auss_backend.pid ]; then
    PID=$(cat .auss_backend.pid)
    kill -9 $PID 2>/dev/null
    rm -f .auss_backend.pid
    echo "[✓] Stopped process PID $PID."
fi

# Stop any process holding port 8000
if command -v lsof &> /dev/null; then
    PIDS=$(lsof -Pi :8000 -sTCP:LISTEN -t)
    if [ ! -z "$PIDS" ]; then
        kill -9 $PIDS 2>/dev/null
        echo "[✓] Cleared port 8000 listener(s)."
    fi
fi

echo "[✓] AUSS Mission Control Center has been shut down cleanly."
