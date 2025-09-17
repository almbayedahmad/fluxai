@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0cleaning\clean.ps1" %*
pause

