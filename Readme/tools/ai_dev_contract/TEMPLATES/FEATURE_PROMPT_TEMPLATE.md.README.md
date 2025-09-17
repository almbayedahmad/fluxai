# README — FLUXAI_V1/tools/ai_dev_contract/TEMPLATES/FEATURE_PROMPT_TEMPLATE.md

**المسار:** `FLUXAI_V1/tools/ai_dev_contract/TEMPLATES/FEATURE_PROMPT_TEMPLATE.md`  
**النوع:** `.md`

## الهدف العام
مستند Markdown.

## محتويات
```markdown
# FEATURE_PROMPT_TEMPLATE.md

> انسخ هذا القالب وأرسله إلى ChatGPT لطلب ميزة جديدة أو تعديل.

## المطلوب (WHAT)
- [وصف مختصر]

## لماذا (WHY)
- [الدافع/القيمة]

## القيود (CONSTRAINTS)
- لا تغيّر العقود العامة إلا عند الحاجة.
- لا تضف حزماً جديدة إن أمكن؛ إن اضطررت فاذكرها في REQUIREMENTS.
- التزم بمواضع الملفات (PLACEMENT_RULES.yaml).

## المخرجات المتوقعة (EXPECTED OUTPUT)
- **استخدم تنسيق الكتل الموحّد** لكل ملف:
```
```file path="<path>" op="create|modify|delete|rename" lang="<lang>"
<full content>
```
```
- اذكر: INTENT, AFFECTED MODULES, FILE PLAN, CODE BLOCKS, TESTS, REQUIREMENTS, CHANGELOG, RUN CHECKS.

```