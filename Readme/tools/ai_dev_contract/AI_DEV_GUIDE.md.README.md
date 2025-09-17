# README — FLUXAI_V1/tools/ai_dev_contract/AI_DEV_GUIDE.md

**المسار:** `FLUXAI_V1/tools/ai_dev_contract/AI_DEV_GUIDE.md`  
**النوع:** `.md`

## الهدف العام
مستند Markdown.

## محتويات
```markdown
# AI_DEV_GUIDE.md

## الهدف
- جعل مخرجات ChatGPT **منضبطة**: نفس التنسيق دائمًا، واضحة، قابلة للتطبيق آليًا.
- بناءً على معمارية المشروع (ARCHITECTURE.md) وقواعد المواضع (PLACEMENT_RULES.yaml).

## ما الذي يجب أن يحتويه رد ChatGPT؟
**بالتسلسل التالي** (إلزامي):

1) **INTENT**: جملة مختصرة عن المطلوب.
2) **AFFECTED MODULES**: backend / frontend / tests / docs / scripts / .project
3) **FILE PLAN** (قائمة عمليات): CREATE / MODIFY / DELETE / RENAME
4) **CODE BLOCKS** (محتوى نهائي للملفات) بصيغة موحّدة:

   ```file path="<relative-path>" op="create|modify|delete|rename" lang="python|json|yaml|markdown" [from="<old-path>"]
   ... المحتوى الكامل للملف (النسخة الجديدة) ...
   ```

   - **ملاحظة:** نُفضّل دوماً **محتوى كامل** للملف عند التعديل (لا Patch جزئي) ليسهُل التطبيق.

5) **TESTS**: الملفات الاختبارية الجديدة/المعدّلة.

6) **REQUIREMENTS**: أي إضافات/حذف في `backend/requirements.txt` أو `frontend/requirements.txt`.

7) **CHANGELOG**: أسطر مقترحة لـ `[Unreleased]` ضمن Added/Changed.

8) **RUN CHECKS**: ما الذي يجب اختباره بعد التطبيق (أوامر سريعة).


## قيود وقواعد
- لا تستورد مكتبات جديدة دون إضافتها في القسم **REQUIREMENTS**.

- لا تُعدّل العقود العامة (Public API) إلا بإشارة واضحة لأنها قد تكون **MAJOR**.

- ضع الملفات في المواضع المحددة في `PLACEMENT_RULES.yaml`.

- التزم بصيغة كتل الملفات ```file ...``` حصراً.


```