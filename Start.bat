@echo off
setlocal
set "PROJECT_DIR=%~dp0"
REM ????? ????? PowerShell ?????
powershell -NoLogo -ExecutionPolicy Bypass -File "%PROJECT_DIR%scripts\start_core.ps1"
endlocal
