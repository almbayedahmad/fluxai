# التوثيق العربي الشامل لكل ملف (README_ALL_AR)

هذا المستند يشرح كل ملف في المشروع: نوعه، الغرض منه، ومقتطفات أو تفاصيل وظيفية مختصرة.

## فهرس
- [FLUXAI_V1/.project/perf/2025-09-11T22-51-18.json](#FLUXAI_V1-project-perf-2025-09-11T22-51-18json)
- [FLUXAI_V1/.project/perf/2025-09-11T22-53-24.json](#FLUXAI_V1-project-perf-2025-09-11T22-53-24json)
- [FLUXAI_V1/.project/perf/2025-09-11T22-54-46.json](#FLUXAI_V1-project-perf-2025-09-11T22-54-46json)
- [FLUXAI_V1/.project/perf/2025-09-11T22-55-35.json](#FLUXAI_V1-project-perf-2025-09-11T22-55-35json)
- [FLUXAI_V1/.project/perf/2025-09-11T23-54-05.json](#FLUXAI_V1-project-perf-2025-09-11T23-54-05json)
- [FLUXAI_V1/.pytest_cache/README.md](#FLUXAI_V1-pytest_cache-READMEmd)
- [FLUXAI_V1/.runtime_ports.json](#FLUXAI_V1-runtime_portsjson)
- [FLUXAI_V1/.vscode/settings.json](#FLUXAI_V1-vscode-settingsjson)
- [FLUXAI_V1/Architecture/ARCHITECTURE.MD](#FLUXAI_V1-Architecture-ARCHITECTUREMD)
- [FLUXAI_V1/Architecture/CONVENTIONS.MD](#FLUXAI_V1-Architecture-CONVENTIONSMD)
- [FLUXAI_V1/README.MD](#FLUXAI_V1-READMEMD)
- [FLUXAI_V1/Readme/README.md](#FLUXAI_V1-Readme-READMEmd)
- [FLUXAI_V1/Start.bat](#FLUXAI_V1-Startbat)
- [FLUXAI_V1/Stop.bat](#FLUXAI_V1-Stopbat)
- [FLUXAI_V1/Test.bat](#FLUXAI_V1-Testbat)
- [FLUXAI_V1/backend/__init__.py](#FLUXAI_V1-backend-__init__py)
- [FLUXAI_V1/backend/app/__init__.py](#FLUXAI_V1-backend-app-__init__py)
- [FLUXAI_V1/backend/app/engine/__init__.py](#FLUXAI_V1-backend-app-engine-__init__py)
- [FLUXAI_V1/backend/app/engine/core/__init__.py](#FLUXAI_V1-backend-app-engine-core-__init__py)
- [FLUXAI_V1/backend/app/engine/core/registry.py](#FLUXAI_V1-backend-app-engine-core-registrypy)
- [FLUXAI_V1/backend/app/engine/core/schemas.py](#FLUXAI_V1-backend-app-engine-core-schemaspy)
- [FLUXAI_V1/backend/app/engine/core/utils.py](#FLUXAI_V1-backend-app-engine-core-utilspy)
- [FLUXAI_V1/backend/app/engine/extractors/__init__.py](#FLUXAI_V1-backend-app-engine-extractors-__init__py)
- [FLUXAI_V1/backend/app/engine/extractors/base.py](#FLUXAI_V1-backend-app-engine-extractors-basepy)
- [FLUXAI_V1/backend/app/engine/extractors/dates.py](#FLUXAI_V1-backend-app-engine-extractors-datespy)
- [FLUXAI_V1/backend/app/engine/extractors/money.py](#FLUXAI_V1-backend-app-engine-extractors-moneypy)
- [FLUXAI_V1/backend/app/engine/extractors/parties.py](#FLUXAI_V1-backend-app-engine-extractors-partiespy)
- [FLUXAI_V1/backend/app/engine/extras.py](#FLUXAI_V1-backend-app-engine-extraspy)
- [FLUXAI_V1/backend/app/engine/pipeline/__init__.py](#FLUXAI_V1-backend-app-engine-pipeline-__init__py)
- [FLUXAI_V1/backend/app/engine/pipeline/run.py](#FLUXAI_V1-backend-app-engine-pipeline-runpy)
- [FLUXAI_V1/backend/app/engine/rule_extractor.py](#FLUXAI_V1-backend-app-engine-rule_extractorpy)
- [FLUXAI_V1/backend/app/main.py](#FLUXAI_V1-backend-app-mainpy)
- [FLUXAI_V1/backend/app/routers/__init__.py](#FLUXAI_V1-backend-app-routers-__init__py)
- [FLUXAI_V1/backend/app/routers/extraction.py](#FLUXAI_V1-backend-app-routers-extractionpy)
- [FLUXAI_V1/backend/app/schemas/__init__.py](#FLUXAI_V1-backend-app-schemas-__init__py)
- [FLUXAI_V1/backend/app/services/__init__.py](#FLUXAI_V1-backend-app-services-__init__py)
- [FLUXAI_V1/backend/app/utils/__init__.py](#FLUXAI_V1-backend-app-utils-__init__py)
- [FLUXAI_V1/backend/requirements.txt](#FLUXAI_V1-backend-requirementstxt)
- [FLUXAI_V1/frontend/app.py](#FLUXAI_V1-frontend-apppy)
- [FLUXAI_V1/frontend/requirements.txt](#FLUXAI_V1-frontend-requirementstxt)
- [FLUXAI_V1/pytest.ini](#FLUXAI_V1-pytestini)
- [FLUXAI_V1/requirements-test.txt](#FLUXAI_V1-requirements-testtxt)
- [FLUXAI_V1/run_all.ps1](#FLUXAI_V1-run_allps1)
- [FLUXAI_V1/run_api.ps1](#FLUXAI_V1-run_apips1)
- [FLUXAI_V1/run_tests.ps1](#FLUXAI_V1-run_testsps1)
- [FLUXAI_V1/run_ui.ps1](#FLUXAI_V1-run_uips1)
- [FLUXAI_V1/schemas/api_response.schema.json](#FLUXAI_V1-schemas-api_responseschemajson)
- [FLUXAI_V1/schemas/manifest.schema.json](#FLUXAI_V1-schemas-manifestschemajson)
- [FLUXAI_V1/scripts/apply_ai_changes.ps1](#FLUXAI_V1-scripts-apply_ai_changesps1)
- [FLUXAI_V1/scripts/build_manifest.ps1](#FLUXAI_V1-scripts-build_manifestps1)
- [FLUXAI_V1/scripts/diff_manifest.ps1](#FLUXAI_V1-scripts-diff_manifestps1)
- [FLUXAI_V1/scripts/flux.cmd](#FLUXAI_V1-scripts-fluxcmd)
- [FLUXAI_V1/scripts/flux.ps1](#FLUXAI_V1-scripts-fluxps1)
- [FLUXAI_V1/scripts/start_all.bat](#FLUXAI_V1-scripts-start_allbat)
- [FLUXAI_V1/scripts/start_core.ps1](#FLUXAI_V1-scripts-start_coreps1)
- [FLUXAI_V1/scripts/stop.ps1](#FLUXAI_V1-scripts-stopps1)
- [FLUXAI_V1/tests/README_TESTS.md](#FLUXAI_V1-tests-README_TESTSmd)
- [FLUXAI_V1/tests/conftest.py](#FLUXAI_V1-tests-conftestpy)
- [FLUXAI_V1/tests/pytest.ini](#FLUXAI_V1-tests-pytestini)
- [FLUXAI_V1/tests/requirements-test.txt](#FLUXAI_V1-tests-requirements-testtxt)
- [FLUXAI_V1/tests/run_tests.ps1](#FLUXAI_V1-tests-run_testsps1)
- [FLUXAI_V1/tests/template_test_example.py](#FLUXAI_V1-tests-template_test_examplepy)
- [FLUXAI_V1/tests/test_000_healthz.py](#FLUXAI_V1-tests-test_000_healthzpy)
- [FLUXAI_V1/tests/test_001_syntax.py](#FLUXAI_V1-tests-test_001_syntaxpy)
- [FLUXAI_V1/tests/test_010_extract_rules.py](#FLUXAI_V1-tests-test_010_extract_rulespy)
- [FLUXAI_V1/tests/test_020_extract_endpoint.py](#FLUXAI_V1-tests-test_020_extract_endpointpy)
- [FLUXAI_V1/tests/test_030_schema_contract.py](#FLUXAI_V1-tests-test_030_schema_contractpy)
- [FLUXAI_V1/tests/test_040_perf_basic.py](#FLUXAI_V1-tests-test_040_perf_basicpy)
- [FLUXAI_V1/tools/ai_dev_contract/AI_DEV_GUIDE.md](#FLUXAI_V1-tools-ai_dev_contract-AI_DEV_GUIDEmd)
- [FLUXAI_V1/tools/ai_dev_contract/OUTPUT_FORMAT.md](#FLUXAI_V1-tools-ai_dev_contract-OUTPUT_FORMATmd)
- [FLUXAI_V1/tools/ai_dev_contract/PLACEMENT_RULES.yaml](#FLUXAI_V1-tools-ai_dev_contract-PLACEMENT_RULESyaml)
- [FLUXAI_V1/tools/ai_dev_contract/TEMPLATES/FEATURE_PROMPT_TEMPLATE.md](#FLUXAI_V1-tools-ai_dev_contract-TEMPLATES-FEATURE_PROMPT_TEMPLATEmd)
- [FLUXAI_V1/tools/ai_dev_contract/TEMPLATES/PR_TEMPLATE.md](#FLUXAI_V1-tools-ai_dev_contract-TEMPLATES-PR_TEMPLATEmd)

---

### FLUXAI_V1/.project/perf/2025-09-11T22-51-18.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
{
  "name": "extract_perf",
  "elapsed_ms": 129,
  "threshold_ms": 2000,
  "ok": true
}
```

---

### FLUXAI_V1/.project/perf/2025-09-11T22-53-24.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
{
  "name": "extract_perf",
  "elapsed_ms": 155,
  "threshold_ms": 2000,
  "ok": true
}
```

---

### FLUXAI_V1/.project/perf/2025-09-11T22-54-46.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
{
  "name": "extract_perf",
  "elapsed_ms": 154,
  "threshold_ms": 2000,
  "ok": true
}
```

---

### FLUXAI_V1/.project/perf/2025-09-11T22-55-35.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
{
  "name": "extract_perf",
  "elapsed_ms": 157,
  "threshold_ms": 2000,
  "ok": true
}
```

---

### FLUXAI_V1/.project/perf/2025-09-11T23-54-05.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
{
  "name": "extract_perf",
  "elapsed_ms": 157,
  "threshold_ms": 2000,
  "ok": true
}
```

---

### FLUXAI_V1/.pytest_cache/README.md

- النوع: `.md`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# pytest cache directory #

This directory contains data from the pytest's cache plugin,
which provides the `--lf` and `--ff` options, as well as the `cache` fixture.

**Do not** commit this to version control.

See [the docs](https://docs.pytest.org/en/stable/how-to/cache.html) for more information.
```

---

### FLUXAI_V1/.runtime_ports.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
﻿{
    "ui":  8502,
    "api":  8020
}
```

---

### FLUXAI_V1/.vscode/settings.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
﻿{
  "editor.unicodeHighlight.allowedLocales": { "ar": true },
  "editor.unicodeHighlight.nonBasicASCII": false,
  "editor.unicodeHighlight.invisibleCharacters": false,
  "editor.unicodeHighlight.ambiguousCharacters": false,
  "editor.renderControlCharacters": false,
  "editor.renderWhitespace": "none",
  "editor.fontFamily": "Cascadia Code, Segoe UI, Consolas, 'Courier New', monospace",
  "markdown.preview.fontFamily": "Segoe UI",
  "files.encoding": "utf8",
```

---

### FLUXAI_V1/Architecture/ARCHITECTURE.MD

- النوع: `.MD`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# ARCHITECTURE – Contracts Extractor (Windows‑first)

وثيقة مرجعية تصف: الوحدات، الحدود، العقود العامة، سياسة الإصدارات، والأتمتة.
هذه النسخة مدمجة مع أفكار المخطط السابق (Excel) والخطة المقترحة.

## 1) الهدف
- تحويل نصوص العقود إلى بيانات منظمة (Parties/Amounts/Dates) عبر FastAPI + Streamlit.
- بنية JSON موحّدة وثابتة للردود، بغض النظر عن محرك الاستخراج.
- تصدير Excel ثابت (Sheets للجداول + Raw + Summary).
- Windows-first للتشغيل والأتمتة.
```

---

### FLUXAI_V1/Architecture/CONVENTIONS.MD

- النوع: `.MD`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# 📐 Naming & Placement Conventions (Windows‑first)

> معيار عملي مختصر لتسمية **الملفات/الأصناف/الدوال** وأين نضع **الملفات الجديدة** داخل المشروع.

## 0) مبادئ عامة
- **اللغة:** أسماء الملفات والمجلدات بالإنجليزية، **snake_case** للملفات والدوال، **PascalCase** للأصناف.
- **صِغ الأسماء من المجال** (domain) وبوضوح: `clauses`, `amount_normalizer`, `date_parser`.
- **ملف = مهمة واحدة**. أي منطق كبير → مجلد فرعي.

---
```

---

### FLUXAI_V1/README.MD

- النوع: `.MD`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# 🤖 AI Development Contract (Windows-first)

هدف هذه الحزمة: تمكين التطوير عبر ChatGPT **وفق معمارية ثابتة** وبـ **مخرجات قابلة للتطبيق تلقائيًا**.

## ما الفكرة؟
- تعليمات واضحة لِـ ChatGPT *كيف* يكتب الردّ (بهيكل معياري).
- قواعد **وضع الملفات** (Placement) داخل المشروع.
- سكربت PowerShell يقرأ مخرجات ChatGPT من ملف Markdown ويولّد/يعدّل الملفات في أماكنها الصحيحة.

## الاستعمال السريع
```

---

### FLUXAI_V1/Readme/README.md

- النوع: `.md`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# FLUXAI_V1 - دليل التشغيل السريع

> هذا المستند يختصر طريقة تشغيل المشروع على ويندوز باستخدام **بيئة خارجية** (C:\\venvs\\flux) وسكربتات جاهزة بالنقر المزدوج.

## ماذا سأستخدم؟
- **Start.bat** - يشغّل الـAPI والـUI تلقائيًا ويفتح المتصفح.
- **Stop.bat** - يوقّف الخدمات (API/UI).
- **Test.bat** - يشغّل كل الاختبارات.
- **scripts/flux.ps1** - المشغّل الرئيسي (للاستخدام المتقدم).
- **scripts/start_core.ps1** - منسّق الإقلاع (يستخدم منافذ ثابتة).
```

---

### FLUXAI_V1/Start.bat

- النوع: `.bat`
- الغرض: ملف Batch للتشغيل السريع بالنقر المزدوج.

#### مقتطف
```bat
@echo off
setlocal
set "PROJECT_DIR=%~dp0"
REM ????? ????? PowerShell ?????
powershell -NoLogo -ExecutionPolicy Bypass -File "%PROJECT_DIR%scripts\start_core.ps1"
endlocal
```

---

### FLUXAI_V1/Stop.bat

- النوع: `.bat`
- الغرض: ملف Batch للتشغيل السريع بالنقر المزدوج.

#### مقتطف
```bat
@echo off
setlocal
set "PROJECT_DIR=%~dp0"
powershell -NoLogo -ExecutionPolicy Bypass -File "%PROJECT_DIR%scripts\stop.ps1"
echo.
echo Done. Press any key to close...
pause >nul
endlocal
```

---

### FLUXAI_V1/Test.bat

- النوع: `.bat`
- الغرض: ملف Batch للتشغيل السريع بالنقر المزدوج.

#### مقتطف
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

---

### FLUXAI_V1/backend/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/core/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/core/registry.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/core/schemas.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/core/utils.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/extractors/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/extractors/base.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/extractors/dates.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/extractors/money.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/extractors/parties.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/extras.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/pipeline/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/pipeline/run.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/engine/rule_extractor.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/main.py

- النوع: `.py`
- الغرض: وحدة بايثون تُعرّف واجهة برمجة تطبيقات (FastAPI).

---

### FLUXAI_V1/backend/app/routers/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/routers/extraction.py

- النوع: `.py`
- الغرض: وحدة بايثون تُعرّف واجهة برمجة تطبيقات (FastAPI).

---

### FLUXAI_V1/backend/app/schemas/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/services/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/app/utils/__init__.py

- النوع: `.py`
- الغرض: وحدة بايثون ضمن منطق البرنامج.

---

### FLUXAI_V1/backend/requirements.txt

- النوع: `.txt`
- الغرض: مذكرة نصية.

#### مقتطف
```text
fastapi
uvicorn[standard]
python-multipart
python-docx
```

---

### FLUXAI_V1/frontend/app.py

- النوع: `.py`
- الغرض: وحدة واجهة مستخدم (Streamlit).

---

### FLUXAI_V1/frontend/requirements.txt

- النوع: `.txt`
- الغرض: مذكرة نصية.

#### مقتطف
```text
streamlit
requests
pandas
openpyxl
python-docx
```

---

### FLUXAI_V1/pytest.ini

- النوع: `.ini`
- الغرض: ملف إعدادات INI.

#### مقتطف
```ini
[pytest]
addopts = -q
asyncio_mode = auto
markers =
    asyncio: mark asyncio tests
    perf: performance tests
```

---

### FLUXAI_V1/requirements-test.txt

- النوع: `.txt`
- الغرض: مذكرة نصية.

#### مقتطف
```text
﻿pytest==8.3.3
pytest-asyncio==0.23.8
httpx==0.27.2
anyio==4.4.0
jsonschema==4.23.0
```

---

### FLUXAI_V1/run_all.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
@echo off
powershell -ExecutionPolicy Bypass -File "%~dp0scripts\flux.ps1" all

```

---

### FLUXAI_V1/run_api.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
@echo off
powershell -ExecutionPolicy Bypass -File "%~dp0scripts\flux.ps1" api

```

---

### FLUXAI_V1/run_tests.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
﻿powershell -ExecutionPolicy Bypass -File ".\scripts\flux.ps1" test
```

---

### FLUXAI_V1/run_ui.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
@echo off
powershell -ExecutionPolicy Bypass -File "%~dp0scripts\flux.ps1" ui

```

---

### FLUXAI_V1/schemas/api_response.schema.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.local/schemas/api_response.schema.json",
  "title": "Contracts Extractor API Response",
  "type": "object",
  "required": [
    "entities",
    "spans",
    "links",
    "keyfacts",
```

---

### FLUXAI_V1/schemas/manifest.schema.json

- النوع: `.json`
- الغرض: ملف إعدادات JSON.

#### مقتطف
```json
{
  "title": "Project Manifest Schema (placeholder)",
  "type": "object",
  "properties": {
    "manifest_schema": {
      "type": "string"
    },
    "project_version": {
      "type": "string"
    },
```

---

### FLUXAI_V1/scripts/apply_ai_changes.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
# scripts/apply_ai_changes.ps1
param(
  [Parameter(Mandatory=$true)][string]$Input
)
$ErrorActionPreference = "Stop"

if (!(Test-Path $Input)) { throw "Input file not found: $Input" }

# اقرأ الملف بالكامل
$content = Get-Content -Path $Input -Raw
```

---

### FLUXAI_V1/scripts/build_manifest.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
# scripts/build_manifest.ps1
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root\..

$OUT = ".project\PROJECT_MANIFEST.json"
$IGN = @(".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".git", ".idea", ".vscode", "node_modules", ".project\diffs")

function Get-Hash([string]$path) {
  $sha = [System.Security.Cryptography.SHA256]::Create()
```

---

### FLUXAI_V1/scripts/diff_manifest.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
# scripts/diff_manifest.ps1
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root\..

$CUR = ".project\PROJECT_MANIFEST.json"
$SNAP = ".project\snapshots\unreleased.json"
$DIFF_DIR = ".project\diffs"
$CHANGELOG = "CHANGELOG.md"
$NEWADD = "NEW_ADDITIONS.md"
```

---

### FLUXAI_V1/scripts/flux.cmd

- النوع: `.cmd`
- الغرض: ملف Batch للتشغيل السريع بالنقر المزدوج.

#### مقتطف
```bat
@echo off
powershell -ExecutionPolicy Bypass -File "%~dp0flux.ps1" %*
```

---

### FLUXAI_V1/scripts/flux.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
﻿param(
  [ValidateSet("all","api","ui","test","schema","perf","help")]$cmd="help",
  [int]$apiPort = 0,
  [int]$uiPort  = 0,
  [int]$perfMaxMs = 2000
)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path $MyInvocation.MyCommand.Path -Parent
```

---

### FLUXAI_V1/scripts/start_all.bat

- النوع: `.bat`
- الغرض: ملف Batch للتشغيل السريع بالنقر المزدوج.

#### مقتطف
```bat
@echo off
powershell -ExecutionPolicy Bypass -File "%~dp0run_all.ps1"
```

---

### FLUXAI_V1/scripts/start_core.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
﻿$ErrorActionPreference = "Stop"

# مسارات
$ScriptDir = Split-Path $MyInvocation.MyCommand.Path -Parent
$Root      = Split-Path $ScriptDir -Parent
$Flux      = Join-Path $Root "scripts\flux.ps1"

function Kill-OnPort([int]$port){
  $conn = Get-NetTCPConnection -State Listen -LocalAddress 127.0.0.1 -LocalPort $port -ErrorAction SilentlyContinue
  if ($conn){
```

---

### FLUXAI_V1/scripts/stop.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
```powershell
﻿$ErrorActionPreference = "SilentlyContinue"
$ScriptDir = Split-Path $MyInvocation.MyCommand.Path -Parent
$Root      = Split-Path $ScriptDir -Parent
$runtime   = Join-Path $Root ".runtime_ports.json"

function Kill-OnPort([int]$port){
  $conn = Get-NetTCPConnection -State Listen -LocalAddress 127.0.0.1 -LocalPort $port -ErrorAction SilentlyContinue
  if ($conn){
    $pid = $conn.OwningProcess
    try { Stop-Process -Id $pid -Force; "🔪 Killed PID $pid on port $port" } catch { "⚠️ Failed to kill PID $pid on port $port" }
```

---

### FLUXAI_V1/tests/README_TESTS.md

- النوع: `.md`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# 🧪 Test Suite (Windows-first)

This folder provides a clean pytest setup for your project.

## Goals
- Each test in its **own file** with a clear docstring at the top describing its purpose.
- Simple, readable structure you can extend easily.
- Run tests with a single command or via PowerShell script on Windows.

## Layout
```

---

### FLUXAI_V1/tests/conftest.py

- النوع: `.py`
- الغرض: وحدة بايثون تُعرّف واجهة برمجة تطبيقات (FastAPI).

#### الدوال
- event_loop() — 

---

### FLUXAI_V1/tests/pytest.ini

- النوع: `.ini`
- الغرض: ملف إعدادات INI.

#### مقتطف
```ini
[pytest]
addopts = -q
python_files = test_*.py
python_classes = Test*
python_functions = test_*
```

---

### FLUXAI_V1/tests/requirements-test.txt

- النوع: `.txt`
- الغرض: مذكرة نصية.

#### مقتطف
```text
pytest==8.3.3
pytest-asyncio==0.23.8
httpx==0.27.2
anyio==4.4.0
```

---

### FLUXAI_V1/tests/run_tests.ps1

- النوع: `.ps1`
- الغرض: سكريبت PowerShell لإدارة/تشغيل المشروع.

#### مقتطف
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
```

---

### FLUXAI_V1/tests/template_test_example.py

- النوع: `.py`
- الغرض: ملف اختبارات (Pytest).

#### الأصناف
- TestTemplate <: object> — 

#### الدوال
- test_example(self) — 

---

### FLUXAI_V1/tests/test_000_healthz.py

- النوع: `.py`
- الغرض: ملف اختبارات (Pytest).

---

### FLUXAI_V1/tests/test_001_syntax.py

- النوع: `.py`
- الغرض: ملف اختبارات (Pytest).

#### الدوال
- list_python_files() — 
- test_python_syntax(pyfile) — كل ملف بايثون يجب أن يُترجم بدون SyntaxError.

---

### FLUXAI_V1/tests/test_010_extract_rules.py

- النوع: `.py`
- الغرض: ملف اختبارات (Pytest).

#### الدوال
- test_extract_rules_parties() — 
- test_extract_rules_amounts_de_and_en() — 
- test_extract_rules_dates_to_iso() — 

---

### FLUXAI_V1/tests/test_020_extract_endpoint.py

- النوع: `.py`
- الغرض: ملف اختبارات (Pytest).

---

### FLUXAI_V1/tests/test_030_schema_contract.py

- النوع: `.py`
- الغرض: ملف اختبارات (Pytest).

---

### FLUXAI_V1/tests/test_040_perf_basic.py

- النوع: `.py`
- الغرض: ملف اختبارات (Pytest).

#### الدوال
- make_big_text() — 

---

### FLUXAI_V1/tools/ai_dev_contract/AI_DEV_GUIDE.md

- النوع: `.md`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# AI_DEV_GUIDE.md

## الهدف
- جعل مخرجات ChatGPT **منضبطة**: نفس التنسيق دائمًا، واضحة، قابلة للتطبيق آليًا.
- بناءً على معمارية المشروع (ARCHITECTURE.md) وقواعد المواضع (PLACEMENT_RULES.yaml).

## ما الذي يجب أن يحتويه رد ChatGPT؟
**بالتسلسل التالي** (إلزامي):

1) **INTENT**: جملة مختصرة عن المطلوب.
```

---

### FLUXAI_V1/tools/ai_dev_contract/OUTPUT_FORMAT.md

- النوع: `.md`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# OUTPUT_FORMAT.md

## كتلة ملف (موحّدة) لقراءة آلية
استخدم هذا الشكل حرفيًا لكل ملف جديد/معدّل/محذوف/منقول:

```file path="<relative-path>" op="create|modify|delete|rename" lang="<python|json|yaml|markdown|text>" [from="<old-path>"]
<full file content if op=create|modify|rename>
```

أمثلة:
```

---

### FLUXAI_V1/tools/ai_dev_contract/PLACEMENT_RULES.yaml

- النوع: `.yaml`
- الغرض: ملف إعدادات YAML.

#### مقتطف
```yaml
# PLACEMENT_RULES.yaml
# قواعد مواضع الملفات بحسب نوع المكوّن (يمكن تعديلها لاحقاً).

modules:
  backend:
    routers: "backend/app/routers/{name}.py"
    engine:  "backend/app/rule_extractor.py"
    schemas: "backend/app/schemas/{name}.py"
    main:    "backend/app/main.py"
    reqs:    "backend/requirements.txt"
```

---

### FLUXAI_V1/tools/ai_dev_contract/TEMPLATES/FEATURE_PROMPT_TEMPLATE.md

- النوع: `.md`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# FEATURE_PROMPT_TEMPLATE.md

> انسخ هذا القالب وأرسله إلى ChatGPT لطلب ميزة جديدة أو تعديل.

## المطلوب (WHAT)
- [وصف مختصر]

## لماذا (WHY)
- [الدافع/القيمة]

```

---

### FLUXAI_V1/tools/ai_dev_contract/TEMPLATES/PR_TEMPLATE.md

- النوع: `.md`
- الغرض: مستند Markdown.

#### مقتطف
```markdown
# PR_TEMPLATE.md

## Summary
[وصف مختصر]

## Changes
- [Added] ...
- [Changed] ...
- [Removed] ...
- [Moved] ...
```
