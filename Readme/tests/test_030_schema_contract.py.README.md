# README — FLUXAI_V1/tests/test_030_schema_contract.py

**المسار:** `FLUXAI_V1/tests/test_030_schema_contract.py`  
**النوع:** `.py`

## الهدف العام
ملف اختبارات Pytest.

## مقتطف من الكود (أول 120 سطرًا)
```python
"""
Schema contract tests: validate API JSON matches the stable response schema.

الغرض:
- ضمان أن بنية الاستجابة ثابتة (entities/spans/links/keyfacts/tables موجودة دائمًا).
- التحقق من جداول Parties/Amounts/Dates إذا وُجدت.

يعتمد على ملف: schemas/api_response.schema.json
"""
import json, pathlib, pytest
from jsonschema import validate, Draft202012Validator
from httpx import AsyncClient

SCHEMA_PATH = pathlib.Path(__file__).resolve().parents[1] / "schemas" / "api_response.schema.json"

@pytest.mark.asyncio
async def test_schema_contract(async_client: AsyncClient):
    # عينة نص بسيطة
    payload = {"text": "Dieser Vertrag wird geschlossen zwischen Ali (Käufer) und Sara (Verkäufer). Betrag: 12.500,00 € am 01.02.2024."}
    resp = await async_client.post("/v1/extract", data=payload)
    assert resp.status_code == 200
    data = resp.json()

    # Validate against schema
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(data), key=lambda e: e.path)
    assert not errors, "Schema validation failed:\n" + "\n".join(f"- {'/'.join(map(str,e.path))}: {e.message}" for e in errors)
```