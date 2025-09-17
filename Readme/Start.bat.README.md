# README — FLUXAI_V1/Start.bat

**المسار:** `FLUXAI_V1/Start.bat`  
**النوع:** `.bat`

## الهدف العام
ملف Batch لتشغيل أوامر بسرعة بالنقر المزدوج.

## محتوى السكربت
```bat
@echo off
setlocal
set "PROJECT_DIR=%~dp0"
REM ????? ????? PowerShell ?????
powershell -NoLogo -ExecutionPolicy Bypass -File "%PROJECT_DIR%scripts\start_core.ps1"
endlocal

```