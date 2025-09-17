# README — FLUXAI_V1/Architecture/CONVENTIONS.MD

**المسار:** `FLUXAI_V1/Architecture/CONVENTIONS.MD`  
**النوع:** `.MD`

## الهدف العام
مستند Markdown.

## محتويات
```markdown
# 📐 Naming & Placement Conventions (Windows‑first)

> معيار عملي مختصر لتسمية **الملفات/الأصناف/الدوال** وأين نضع **الملفات الجديدة** داخل المشروع.

## 0) مبادئ عامة
- **اللغة:** أسماء الملفات والمجلدات بالإنجليزية، **snake_case** للملفات والدوال، **PascalCase** للأصناف.
- **صِغ الأسماء من المجال** (domain) وبوضوح: `clauses`, `amount_normalizer`, `date_parser`.
- **ملف = مهمة واحدة**. أي منطق كبير → مجلد فرعي.

---

## 1) Backend (FastAPI)
```
backend/app/
├─ main.py                        # تهيئة التطبيق + CORS + health + ربط الراوترات
├─ routers/                       # Endpoints (واجهات عامة)
│  ├─ extraction.py               # POST /v1/extract  (قائم)
│  └─ <resource>.py               # مثال: clauses.py → /v1/clauses
├─ services/                      # منطق المجال (Business)
│  └─ <area>_service.py           # مثال: clauses_service.py
├─ engine/                        # محرك الاستخراج (قابل للاستبدال)
│  ├─ rule_extractor.py           # النموذج الحالي (قائم)
│  └─ <feature>_extractor.py      # مثال: clauses_extractor.py
├─ schemas/                       # نماذج Pydantic (Request/Response)
│  └─ <resource>.py               # مثال: clauses.py (ClauseIn, ClauseOut)
├─ utils/                         # أدوات مساعدة عامة
│  └─ <topic>_utils.py            # مثال: currency_utils.py
└─ config.py                      # إعدادات (pydantic-settings)
```

### 1.1 تسمية الملفات
- راوتر: `routers/<resource>.py` (جمع إن كان يمثل مجموعة) → أمثلة: `clauses.py`, `amounts.py`.
- خدمة: `services/<area>_service.py` → `extract_service.py`، `normalize_service.py`.
- محرك: `engine/<feature>_extractor.py` → `clauses_extractor.py`.
- مخططات: `schemas/<resource>.py` → أصناف Pydantic: `ClauseIn`, `ClauseOut`.
- أدوات: `utils/<topic>_utils.py`.

### 1.2 تسمية الدوال/الأصناف
- دوال الراوتر: `<verb>_<resource>` → `post_extract`, `get_healthz`.
- الدوال الخدمية: أفعال واضحة → `extract_clauses(text)`, `normalize_amount(s)`.
- الأصناف (Pydantic): **PascalCase** مع لاحقة `In`/`Out`/`Model` → `Party
```