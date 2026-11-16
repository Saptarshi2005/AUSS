@echo off
REM AUSS Mission Control Center - Deploy to XAMPP Script (Windows)

set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

echo ================================================================================
echo AUSS MISSION CONTROL CENTER — DEPLOYING TO XAMPP LOCALHOST
echo ================================================================================

set HTDOCS=C:\xampp\htdocs

if not exist "%HTDOCS%" (
    echo Warning: Default C:\xampp\htdocs not found. Please enter your XAMPP htdocs folder path:
    set /p HTDOCS=Path to htdocs: 
)

set DEST=%HTDOCS%\auss
if not exist "%DEST%" mkdir "%DEST%"

echo Deploying files to %DEST%...
copy /Y index.html "%DEST%\"
copy /Y AUSS_Mission_Control_Center.html "%DEST%\"
copy /Y .htaccess "%DEST%\"

xcopy /E /I /Y api "%DEST%\api"
xcopy /E /I /Y storage "%DEST%\storage"

echo.
echo ================================================================================
echo SUCCESS: AUSS Mission Control Center deployed to XAMPP!
echo ================================================================================
echo Open in your browser:
echo http://localhost/auss/
echo.
pause
