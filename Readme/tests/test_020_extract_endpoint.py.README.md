# README — FLUXAI_V1/tests/test_020_extract_endpoint.py

**المسار:** `FLUXAI_V1/tests/test_020_extract_endpoint.py`  
**النوع:** `.py`

## الهدف العام
ملف اختبارات Pytest.

## مقتطف من الكود (أول 120 سطرًا)
```python
"""
API-level tests for POST /v1/extract.
Purpose: assert that the endpoint accepts form text and returns unified JSON.
"""
import pytest

@pytest.mark.asyncio
async def test_post_extract_text(async_client):
    payload = {"text": "zwischen Ali (Käufer) und Sara (Verkäufer). Betrag: 12.500,00 € am 01.02.2024."}
    resp = await async_client.post("/v1/extract", data=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "tables" in data
    assert any(r.get("name") == "Ali" for r in data["tables"]["Parties"])
    assert any(r.get("currency") in ("EUR","USD","GBP","CHF") for r in data["tables"]["Amounts"])
    assert any(d.get("iso") for d in data["tables"]["Dates"])

@pytest.mark.asyncio
async def test_post_extract_requires_input(async_client):
    resp = await async_client.post("/v1/extract", data={})
    assert resp.status_code in (400, 422)
```