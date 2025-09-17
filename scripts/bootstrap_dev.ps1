$ErrorActionPreference="Stop"
$Venv = if ($env:VENV_FLUX) { $env:VENV_FLUX } else { "C:\venvs\flux" }
$Py   = Join-Path $Venv "Scripts\python.exe"
if (-not (Test-Path $Py)) { throw "Python venv not found at $Py" }

# أدوات التطوير
& $Py -m pip install -U pip
& $Py -m pip install black isort ruff mypy pytest pytest-cov pre-commit

# تفعيل pre-commit (يحتاج git)
if (-not (Test-Path ".git")) { git init | Out-Null }
& $Py -m pre_commit install

Write-Host "✓ Dev tools installed and pre-commit enabled." -ForegroundColor Green
