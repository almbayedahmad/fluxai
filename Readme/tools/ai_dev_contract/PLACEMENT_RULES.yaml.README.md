# README — FLUXAI_V1/tools/ai_dev_contract/PLACEMENT_RULES.yaml

**المسار:** `FLUXAI_V1/tools/ai_dev_contract/PLACEMENT_RULES.yaml`  
**النوع:** `.yaml`

## الهدف العام
ملف إعدادات YAML.

## محتويات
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
  frontend:
    ui_root: "frontend/app.py"
    pages:   "frontend/pages/{name}.py"
    reqs:    "frontend/requirements.txt"
  tests:
    unit:    "tests/test_{suffix}.py"
    api:     "tests/test_api_{suffix}.py"
    perf:    "tests/test_perf_{suffix}.py"
  docs:
    root:    "docs/{name}.md"
  scripts:
    ps:      "scripts/{name}.ps1"
  project:
    manifest: ".project/PROJECT_MANIFEST.json"
    snapshots: ".project/snapshots/{name}.json"

```