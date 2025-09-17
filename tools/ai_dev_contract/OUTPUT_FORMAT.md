# OUTPUT_FORMAT.md

## كتلة ملف (موحّدة) لقراءة آلية
استخدم هذا الشكل حرفيًا لكل ملف جديد/معدّل/محذوف/منقول:

```file path="<relative-path>" op="create|modify|delete|rename" lang="<python|json|yaml|markdown|text>" [from="<old-path>"]
<full file content if op=create|modify|rename>
```

أمثلة:
```file path="backend/app/routers/clauses.py" op="create" lang="python"
# محتوى الملف كاملاً هنا
```

```file path="backend/app/routers/extraction.py" op="modify" lang="python"
# النسخة الجديدة كاملة للملف بعد التعديل
```

```file path="tests/test_030_clauses.py" op="create" lang="python"
# تيست جديد
```
