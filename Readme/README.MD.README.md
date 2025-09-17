# README — FLUXAI_V1/README.MD

**المسار:** `FLUXAI_V1/README.MD`  
**النوع:** `.MD`

## الهدف العام
مستند Markdown.

## محتويات
```markdown
# 🤖 AI Development Contract (Windows-first)

هدف هذه الحزمة: تمكين التطوير عبر ChatGPT **وفق معمارية ثابتة** وبـ **مخرجات قابلة للتطبيق تلقائيًا**.

## ما الفكرة؟
- تعليمات واضحة لِـ ChatGPT *كيف* يكتب الردّ (بهيكل معياري).
- قواعد **وضع الملفات** (Placement) داخل المشروع.
- سكربت PowerShell يقرأ مخرجات ChatGPT من ملف Markdown ويولّد/يعدّل الملفات في أماكنها الصحيحة.

## الاستعمال السريع
1) افتح **TEMPLATES/FEATURE_PROMPT_TEMPLATE.md** وعدّل الحقول ثم ارسلها إلى ChatGPT.
2) انسخ ردّ ChatGPT كما هو إلى ملف `AI_CHANGES.md` في جذر المشروع.
3) شغّل:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\scripts\apply_ai_changes.ps1 -Input "AI_CHANGES.md"
   ```
4) السكربت سيولّد الملفات/التعديلات، ويقترح تحديث CHANGELOG/NEW_ADDITIONS (اختياريًا).

> يعمل هذا مع المعمارية التي اتفقنا عليها (backend/frontend/tests/.project/...). ويمكن تعديل قواعد المواضع عبر `PLACEMENT_RULES.yaml`.

```