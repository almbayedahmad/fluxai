# README — FLUXAI_V1/tests/conftest.py

**المسار:** `FLUXAI_V1/tests/conftest.py`  
**النوع:** `.py`

## الهدف العام
ملف بايثون يعرّف واجهة API باستخدام FastAPI.

## الدوال
- **event_loop()** — 

## مقتطف من الكود (أول 120 سطرًا)
```python
"""
Shared fixtures for tests.

- Provides a FastAPI app instance imported from backend.app.main
- Provides an async httpx client bound to the ASGI app (no external server needed)
"""
import os, sys, pathlib, asyncio
import pytest
from typing import AsyncIterator
from httpx import AsyncClient

# Make sure backend package is importable
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.extend([str(ROOT / "backend"), str(ROOT / "backend" / "app")])

from app.main import app  # FastAPI app

@pytest.fixture(scope="session")
def event_loop():
    # Dedicated event loop for pytest-asyncio (Windows-friendly)
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session")
async def async_client() -> AsyncIterator[AsyncClient]:
    async with AsyncClient(app=app, base_url="http://testserver") as client:
        yield client
```