# ruff: noqa: E501
"""
Schema contract tests: validate API JSON matches the stable response schema.

Ø§Ù„ØºØ±Ø¶:
- Ø¶Ù…Ø§Ù† Ø£Ù† Ø¨Ù†ÙŠØ© Ø§Ù„Ø§Ø³ØªØ¬Ø§Ø¨Ø© Ø«Ø§Ø¨ØªØ© (entities/spans/links/keyfacts/tables Ù…ÙˆØ¬ÙˆØ¯Ø© Ø¯Ø§Ø¦Ù…Ù‹Ø§).
- Ø§Ù„ØªØ­Ù‚Ù‚ Ù…Ù† Ø¬Ø¯Ø§ÙˆÙ„ Parties/Amounts/Dates Ø¥Ø°Ø§ ÙˆÙØ¬Ø¯Øª.

ÙŠØ¹ØªÙ…Ø¯ Ø¹Ù„Ù‰ Ù…Ù„Ù: schemas/api_response.schema.json
"""

import json
import pathlib

import pytest
from httpx import AsyncClient
from jsonschema import Draft202012Validator

SCHEMA_PATH = pathlib.Path(__file__).resolve().parents[1] / "schemas" / "api_response.schema.json"


@pytest.mark.asyncio
async def test_schema_contract(async_client: AsyncClient):
    # Ø¹ÙŠÙ†Ø© Ù†Øµ Ø¨Ø³ÙŠØ·Ø©
    payload = {
        "text": "Dieser Vertrag wird geschlossen zwischen Ali (KÃ¤ufer) und Sara (VerkÃ¤ufer). Betrag: 12.500,00 â‚¬ am 01.02.2024."
    }
    resp = await async_client.post("/v1/extract", data=payload)
    assert resp.status_code == 200
    data = resp.json()

    # Validate against schema
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(data), key=lambda e: e.path)
    assert not errors, "Schema validation failed:\n" + "\n".join(
        f"- {'/'.join(map(str, e.path))}: {e.message}" for e in errors
    )
