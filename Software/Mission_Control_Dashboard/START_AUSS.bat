@echo off
REM ==============================================================================
REM AUSS — Autonomous Underwater Surveillance Submarine
REM Mission Control Center Launcher (Windows)
REM ==============================================================================

title AUSS Naval Mission Control Center
cd /d "%~dp0"

echo ==============================================================================
echo     AUSS -- NAVAL MISSION CONTROL CENTER
echo     Autonomous Underwater Surveillance Submarine Console
echo ==============================================================================
echo.

if not exist storage\documents mkdir storage\documents
if not exist storage\recordings mkdir storage\recordings
if not exist storage\backups mkdir storage\backups

if exist backend\venv\Scripts\python.exe (
    set PYTHON_EXEC=backend\venv\Scripts\python.exe
    set UVICORN_EXEC=backend\venv\Scripts\uvicorn.exe
) else (
    echo [*] Checking for system Python...
    python --version >nul 2>&1
    if %errorlevel% equ 0 (
        echo [*] Initializing virtual environment...
        python -m venv backend\venv
        backend\venv\Scripts\pip install --upgrade pip
        backend\venv\Scripts\pip install -r requirements.txt
        set PYTHON_EXEC=backend\venv\Scripts\python.exe
        set UVICORN_EXEC=backend\venv\Scripts\uvicorn.exe
    ) else (
        echo [!] Python not detected. Launching standalone HTML dashboard...
        start "" "%~dp0AUSS_Mission_Control_Center.html"
        exit /b 0
    )
)

echo [*] Starting FastAPI Telemetry Server on http://localhost:8000...
set PYTHONPATH=.
start "AUSS Backend Server" %UVICORN_EXEC% backend.app.main:app --host 0.0.0.0 --port 8000

timeout /t 3 >nul
start "" "http://localhost:8000"

echo.
echo ==============================================================================
echo     COMMAND CENTER ACTIVE AT: http://localhost:8000
echo ==============================================================================
echo Close this window or run STOP_AUSS.bat to terminate.
pause
