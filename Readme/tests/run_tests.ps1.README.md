# README — FLUXAI_V1/tests/run_tests.ps1

**المسار:** `FLUXAI_V1/tests/run_tests.ps1`  
**النوع:** `.ps1`

## الهدف العام
سكريبت PowerShell لإدارة/تشغيل المشروع.

## محتوى السكربت
```powershell
# run_tests.ps1 - Windows PowerShell: create venv, install test deps, run pytest
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

function Ensure-Venv {
    if (!(Test-Path ".venv")) { python -m venv .venv }
}
function Use-Venv {
    $act = ".\.venv\Scripts\Activate.ps1"
    if (Test-Path $act) { & $act } else { throw "Cannot activate venv: $act" }
}
function Install-Req {
    if (Test-Path "requirements-test.txt") {
        python -m pip install --upgrade pip
        pip install -r requirements-test.txt
    } else {
        Write-Warning "Missing requirements-test.txt"
    }
    if (Test-Path "backend\requirements.txt") {
        pip install -r backend\requirements.txt
    }
}

Ensure-Venv
Use-Venv
Install-Req

# Ensure backend is importable
$env:PYTHONPATH = "$root\backend;$root\backend\app"

# Run tests
pytest

```