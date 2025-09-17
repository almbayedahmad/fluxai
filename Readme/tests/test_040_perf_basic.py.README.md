# README — FLUXAI_V1/tests/test_040_perf_basic.py

**المسار:** `FLUXAI_V1/tests/test_040_perf_basic.py`  
**النوع:** `.py`

## الهدف العام
ملف اختبارات Pytest.

## الدوال
- **make_big_text()** — 

## مقتطف من الكود (أول 120 سطرًا)
```python
"""
Basic performance test for /v1/extract.

الغرض:
- قياس زمن الاستجابة على نص متوسط/كبير.
- افتراضيًا يجب أن يكون أقل من PERF_MAX_MS (افتراضي 2000ms).

ينتج تقريرًا بسيطًا في .project/perf/<timestamp>.json
"""
import os, time, json, pathlib, pytest
from httpx import AsyncClient

PERF_MAX_MS = int(os.getenv("PERF_MAX_MS", "2000"))
REPORT_DIR = pathlib.Path(__file__).resolve().parents[1] / ".project" / "perf"

def make_big_text() -> str:
    base = "zwischen Ali (Käufer) und Sara (Verkäufer). Betrag: 12.500,00 € am 01.02.2024."
    return (" ".join([base]*8000))  # ~ lot of tokens but still manageable

@pytest.mark.perf
@pytest.mark.asyncio
async def test_extract_perf(async_client: AsyncClient):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    text = make_big_text()
    t0 = time.perf_counter()
    resp = await async_client.post("/v1/extract", data={"text": text})
    dt_ms = int((time.perf_counter() - t0) * 1000)
    assert resp.status_code == 200, f"Status {resp.status_code}"
    data = resp.json()
    # quick sanity
    assert "tables" in data

    # write report
    stamp = time.strftime("%Y-%m-%dT%H-%M-%S")
    out = {
        "name": "extract_perf",
        "elapsed_ms": dt_ms,
        "threshold_ms": PERF_MAX_MS,
        "ok": dt_ms <= PERF_MAX_MS
    }
    (REPORT_DIR / f"{stamp}.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    assert dt_ms <= PERF_MAX_MS, f"Perf regression: {dt_ms} ms > {PERF_MAX_MS} ms (adjust PERF_MAX_MS env if needed)"
```