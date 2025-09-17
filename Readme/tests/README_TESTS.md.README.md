# README — FLUXAI_V1/tests/README_TESTS.md

**المسار:** `FLUXAI_V1/tests/README_TESTS.md`  
**النوع:** `.md`

## الهدف العام
مستند Markdown.

## محتويات
```markdown
# 🧪 Test Suite (Windows-first)

This folder provides a clean pytest setup for your project.

## Goals
- Each test in its **own file** with a clear docstring at the top describing its purpose.
- Simple, readable structure you can extend easily.
- Run tests with a single command or via PowerShell script on Windows.

## Layout
```
tests/
  conftest.py                # Shared fixtures (loads FastAPI app, creates httpx client)
  test_000_healthz.py        # Smoke test for /healthz
  test_010_extract_rules.py  # Unit tests for rule_extractor
  test_020_extract_endpoint.py  # API-level tests for /v1/extract
  template_test_example.py   # Template for adding new tests (copy & edit)
run_tests.ps1                # PowerShell runner (venv + pytest)
pytest.ini                   # Pytest config
requirements-test.txt        # Test-only dependencies
```

## How to run (Windows PowerShell)
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.
un_tests.ps1
```
This will:
- Create/activate `.venv` (if needed)
- Install test dependencies from `requirements-test.txt`
- Run `pytest -q` with nice output

## Notes
- Tests import the app from `backend/app/main.py`. Make sure your project is in this structure or adjust `sys.path` in `conftest.py`.
- The API tests run **in-process** using httpx's `AsyncClient` with ASGI – no need to start the server.

```