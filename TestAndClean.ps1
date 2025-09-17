<# 
  TestAndClean.ps1
  يشغّل (اختياريًا) التنسيقات، الفحوص الساكنة، ثم الاختبارات.
  المتطلبات: Python + أدوات ruff / black / mypy / pytest منصّبة في البيئة.
#>

[CmdletBinding()]
param(
  [switch]$NoFormat,   # تخطّي خطوة التنسيق (ruff --fix + black)
  [switch]$NoCheck,    # تخطّي الفحوص الساكنة (ruff + mypy)
  [switch]$NoTests,    # تخطّي الاختبارات (pytest)
  [switch]$Fix,        # شغّل isort (اختياري) إضافةً لـ ruff --fix
  [string]$PythonPath  # مسار python مخصّص (افتراضيًا من VENV_FLUX أو python بالنظام)
)

function Get-Python {
  param([string]$Override)
  if ($Override) { return $Override }

  if ($env:VENV_FLUX) {
    $p = Join-Path $env:VENV_FLUX "Scripts\python.exe"
    if (Test-Path $p) { return $p }
  }

  $cmd = Get-Command python -ErrorAction SilentlyContinue
  if ($cmd) { return $cmd.Path }

  throw "لم يتم العثور على Python. فعّل البيئة الافتراضية أو عيّن المتغير VENV_FLUX أو مرّر -PythonPath."
}

$py = Get-Python -Override:$PythonPath

# تحقّق من أننا في جذر المشروع
if (-not (Test-Path .\pyproject.toml) -or -not (Test-Path .\backend\app\main.py)) {
  Write-Warning "يبدو أنك لست في جذر المشروع. انتقل إلى مجلد FLUXAI_V1 قبل التشغيل."
}

function Invoke-Step {
  param(
    [Parameter(Mandatory)] [string]$Title,
    [Parameter(Mandatory)] [scriptblock]$Action
  )
  Write-Host "==> $Title" -ForegroundColor Cyan
  & $Action
  if ($LASTEXITCODE -ne 0) {
    throw "فشلت خطوة: $Title (exit $LASTEXITCODE)"
  }
  Write-Host "✓ $Title" -ForegroundColor Green
}

# 1) تنسيق الكود
if (-not $NoFormat) {
  Invoke-Step -Title "تنسيق - ruff --fix" -Action {
    & $py -m ruff check . --fix
  }
  if ($Fix) {
    Invoke-Step -Title "تنسيق الاستيرادات - isort" -Action {
      & $py -m isort .
    }
  }
  Invoke-Step -Title "تنسيق - black" -Action {
    & $py -m black .
  }
}

# 2) الفحوص الساكنة
if (-not $NoCheck) {
  Invoke-Step -Title "فحص Ruff" -Action {
    & $py -m ruff check .
  }
  Invoke-Step -Title "فحص Mypy" -Action {
    & $py -m mypy backend
  }
}

# 3) الاختبارات
if (-not $NoTests) {
  Invoke-Step -Title "تشغيل الاختبارات (pytest)" -Action {
    & $py -m pytest -q
  }
}

Write-Host ""
Write-Host "🎉 كل الخطوات اكتملت بنجاح" -ForegroundColor Green
