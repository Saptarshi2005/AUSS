@echo off
REM ==============================================================================
REM AUSS — Autonomous Underwater Surveillance Submarine
REM Mission Control Center Shutdown Script (Windows)
REM ==============================================================================

echo [*] Terminating AUSS Backend on port 8000...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000') do (
    taskkill /F /PID %%a 2>nul
)
del /f /q .auss_backend.pid 2>nul
echo [OK] AUSS Mission Control Center has stopped.
pause
