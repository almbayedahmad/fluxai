@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0cleaning\run_tests.ps1" %*
pause

