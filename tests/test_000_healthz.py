"""
Smoke test: verify /healthz is alive and returns {"ok": true}.
Purpose: quick check to ensure the app is wired correctly.
"""

import pytest


@pytest.mark.asyncio
async def test_healthz(async_client):
    resp = await async_client.get("/healthz")
    assert resp.status_code == 200
    data = resp.json()
    assert data.get("ok") is True
