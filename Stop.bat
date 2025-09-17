@echo off
setlocal
set "PROJECT_DIR=%~dp0"
powershell -NoLogo -ExecutionPolicy Bypass -File "%PROJECT_DIR%scripts\stop.ps1"
echo.
echo Done. Press any key to close...
pause >nul
endlocal
