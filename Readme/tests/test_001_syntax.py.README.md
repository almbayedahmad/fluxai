# README — FLUXAI_V1/tests/test_001_syntax.py

**المسار:** `FLUXAI_V1/tests/test_001_syntax.py`  
**النوع:** `.py`

## الهدف العام
ملف اختبارات Pytest.

## الدوال
- **list_python_files()** — 
- **test_python_syntax(pyfile)** — كل ملف بايثون يجب أن يُترجم بدون SyntaxError.

## مقتطف من الكود (أول 120 سطرًا)
```python
"""
Syntax sanity test.

الغرض:
- التأكد أنه **ما في SyntaxError** بأي ملف بايثون داخل المجلدات الأساسية للمشروع.
- هذا التيست يمرّ على كل ملفات `.py` ضمن `backend/` و `frontend/` (باستثناء `.venv`, `__pycache__`, إلخ)
- في حال وجود ملف فيه خطأ صياغي، سترى اسم الملف ورسالة الخطأ مباشرة في نتائج الاختبار.

طريقة العمل باختصار:
- نجمع قائمة الملفات المستهدفة.
- نستخدم `py_compile.compile(..., doraise=True)` لكل ملف.
- أي استثناء = فشل للتيست مع رسالة واضحة.
"""
import os
import sys
import pathlib
import py_compile
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]

# المجلدات التي نفحصها
TARGET_DIRS = [ROOT / "backend", ROOT / "frontend"]

# أنماط/مجلدات يجب تجاهلها
IGNORE_PARTS = {".venv", "__pycache__", ".mypy_cache", ".pytest_cache", ".git", ".idea", ".vscode"}

def list_python_files():
    files = []
    for base in TARGET_DIRS:
        if not base.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            # فلترة المجلدات غير المرغوبة
            parts = set(pathlib.Path(dirpath).parts)
            if parts & IGNORE_PARTS:
                continue
            for name in filenames:
                if name.endswith(".py"):
                    files.append(pathlib.Path(dirpath) / name)
    return sorted(files)

PY_FILES = list_python_files()

@pytest.mark.parametrize("pyfile", PY_FILES, ids=lambda p: str(p).replace(str(ROOT)+os.sep, ""))
def test_python_syntax(pyfile):
    """كل ملف بايثون يجب أن يُترجم بدون SyntaxError."""
    try:
        py_compile.compile(str(pyfile), doraise=True)
    except Exception as e:
        pytest.fail(f"SyntaxError in {pyfile}: {e}")
```