# README — FLUXAI_V1/Architecture/ARCHITECTURE.MD

**المسار:** `FLUXAI_V1/Architecture/ARCHITECTURE.MD`  
**النوع:** `.MD`

## الهدف العام
مستند Markdown.

## محتويات
```markdown
# ARCHITECTURE – Contracts Extractor (Windows‑first)

وثيقة مرجعية تصف: الوحدات، الحدود، العقود العامة، سياسة الإصدارات، والأتمتة.
هذه النسخة مدمجة مع أفكار المخطط السابق (Excel) والخطة المقترحة.

## 1) الهدف
- تحويل نصوص العقود إلى بيانات منظمة (Parties/Amounts/Dates) عبر FastAPI + Streamlit.
- بنية JSON موحّدة وثابتة للردود، بغض النظر عن محرك الاستخراج.
- تصدير Excel ثابت (Sheets للجداول + Raw + Summary).
- Windows-first للتشغيل والأتمتة.

## 2) الوحدات
- backend/app/main.py — تهيئة، CORS، health، ربط الراوترات
- backend/app/routers/* — Endpoints العامة (extraction, ...)
- backend/app/rule_extractor.py — محرك قواعد قابل للاستبدال
- frontend/app.py — UI لرفع/عرض/تنزيل Excel
- tests/ — pytest (health, syntax, unit, api)
- scripts/ — PowerShell (run_all/run_api/run_ui + manifest/diff/bump)
- .project/ — لقطات Manifest ونتائج diff
- CHANGELOG.md / NEW_ADDITIONS.md — سجلات التغييرات/الإضافات
- CONVENTIONS.md — معايير التسمية والمواضع
- ai_dev_contract/ — دليل تطوير مع ChatGPT + apply_ai_changes.ps1

## 3) العقود العامة
### 3.1 Endpoints
- GET /healthz → { "ok": true }
- POST /v1/extract (alias: /v1/extraction/extract)
  - Request: file أو text
  - Response: JSON موحّد (انظر أدناه)

### 3.2 JSON الموحد
{
  "entities": [], "spans": [], "links": [], "keyfacts": {},
  "tables": {
    "Parties": [{"name":"string","role":"string"}],
    "Amounts": [{"text":"string","value":0.0,"currency":"EUR|USD|GBP|CHF|null"}],
    "Dates":   [{"text":"string","iso":"YYYY-MM-DD|null"}]
  }
}

### 3.3 Excel
- Sheets: Parties/Amounts/Dates (إن وُجدت بيانات)
- Raw: JSON كامل كسلسلة
- Summary: تُنشأ إن لم يُستخرج أي جدول

## 4) سياسة الإصدارات (SemVer)
- MAJOR: كسر عقد عام (Endpoint/JSON)
- MINOR: إضافات غير كاسرة
- PATCH: إصلاحات/تحسينات داخلية

## 5) الأتمتة
- post-commit (Windows PowerShell): تحديث CHANGELOG/NEW_ADDITIONS + بناء Manifest & Diff.
- build_manifest.ps1 → يولّد .project/PROJECT_MANIFEST.json + snapshots/unreleased.json
- diff_manifest.ps1 → يقارن مع آخر snapshot، يكتب .project/
```