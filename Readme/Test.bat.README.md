# README — FLUXAI_V1/Test.bat

**المسار:** `FLUXAI_V1/Test.bat`  
**النوع:** `.bat`

## الهدف العام
ملف Batch لتشغيل أوامر بسرعة بالنقر المزدوج.

## محتوى السكربت
```bat
@echo off
setlocal
set "PROJECT_DIR=%~dp0"
powershell -NoLogo -ExecutionPolicy Bypass -File "%PROJECT_DIR%scripts\flux.ps1" test
if %ERRORLEVEL% NEQ 0 (
  echo.
  echo Tests finished with failures. Press any key to close...
  pause >nul
)
endlocal

```