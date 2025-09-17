# Ù†Ø¸Ø±Ø© Ù‡ÙŠÙƒÙ„ÙŠØ©/Ù…Ø¹Ù…Ø§Ø±ÙŠØ©

## Ø§Ù„Ù‡Ø¯Ù Ø§Ù„Ø­Ø§Ù„ÙŠ
- Ù…ÙˆØ¯ÙŠÙ„ Ø¥Ø¯Ø§Ø±Ø© ÙˆÙ…Ø¹Ø§Ù„Ø¬Ø© Ø§Ù„Ø¹Ù‚ÙˆØ¯ (Contracts) â€” Ø§Ø³ØªØ®Ø±Ø§Ø¬ Parties / Amounts / DatesØŒ Ù…Ø¹ ØªØµØ¯ÙŠØ± ExcelØŒ ÙˆÙˆØ§Ø¬Ù‡Ø© Ø£Ù„Ù…Ø§Ù†ÙŠØ©.
- ØªØ´ØºÙŠÙ„ Windows-first Ø¨Ø§Ø³ØªØ®Ø¯Ø§Ù…: FastAPI (API)ØŒ Streamlit (UI)ØŒ PowerShell (ØªØ´ØºÙŠÙ„)ØŒ venv Ø®Ø§Ø±Ø¬ÙŠ (`C:\venvs\flux`).
- Ù…Ù†Ø§ÙØ° Ø«Ø§Ø¨ØªØ© Ù…Ù‚ØªØ±Ø­Ø©: API Ø¹Ù„Ù‰ **8020**ØŒ UI Ø¹Ù„Ù‰ **8502**.

## Ø§Ù„Ù‡ÙŠÙƒÙ„ Ø§Ù„Ø¹Ø§Ù…
- **backend/app/**  
  - **routers/**: Ù†Ù‚Ø§Ø· Ø§Ù„Ù†Ù‡Ø§ÙŠØ© (Ù…Ø«Ù„ `/healthhz`, `/v1/extract`).  
  - **services/**: Ù…Ù†Ø·Ù‚ Ø§Ù„Ø£Ø¹Ù…Ø§Ù„ (Ø­Ø§Ù„ÙŠÙ‹Ø§ Ù…Ø­Ø±Ù‘Ùƒ Ù‚ÙˆØ§Ø¹Ø¯ØŒ Ù…Ø³ØªÙ‚Ø¨Ù„Ù‹Ø§ Ù…Ø­Ø±Ù‘ÙƒØ§Øª AI Ø¨Ù†ÙØ³ Ø§Ù„ÙˆØ§Ø¬Ù‡Ø©).  
  - **schemas/**: Ù†Ù…Ø§Ø°Ø¬ Pydantic (Ø«Ø¨Ø§Øª Ø§Ù„Ø¹Ù‚Ø¯).  
    - **main.py**: FastAPI + CORS + ØªØ¶Ù…ÙŠÙ† Ø§Ù„Ø±Ø§ÙˆØªØ±Ø§Øª.
- **frontend/**  
  - **app.py**: ØµÙØ­Ø© Streamlit Ø¨Ø§Ù„Ø£Ù„Ù…Ø§Ù†ÙŠØ© (Ø±ÙØ¹ Ù…Ù„Ù/Ù†Øµ â†’ Ø§Ø³ØªØ¯Ø¹Ø§Ø¡ API â†’ Ø¹Ø±Ø¶ JSON/Excel).
  - **ui/**: i18n (de.json) + Ø£Ø¯ÙˆØ§Øª Ø§Ù„ÙˆØ§Ø¬Ù‡Ø©.
- **scripts/**  
  - **flux.ps1**: ÙŠÙØ´ØºÙ‘Ù„ API + UI ÙˆÙŠÙ‚Ø±Ø£ Ø¥Ø¹Ø¯Ø§Ø¯Ø§Øª Chatgpt.orders/Ø§Ù„Ø§ÙØªØ±Ø§Ø¶ÙŠØ§Øª.  
  - **start_core.ps1**: ØªØ´ØºÙŠÙ„ Ø³Ø±ÙŠØ¹ + ÙØªØ­ Ø§Ù„Ù…ØªØµÙØ­.
- **tests/**  
  - **api/unit**: ØµØ­Ù‘Ø© `/healthhz` Ùˆ Happy-path Ù„Ù€ `/v1/extract`.

## Ø¹Ù‚ÙˆØ¯ Ø§Ù„Ù€API (v1)
- `GET /healthz` â†’ `{"ok":true,"status":"ok"}`  
- `POST /v1/v1/extract` (Ù†Øµ Ø£Ùˆ DOCX) â€” Ø§Ø³ØªØ¬Ø§Ø¨Ø© Ù…ÙˆØ­Ù‘Ø¯Ø©:
```json
{
  "entities": [], "spans": [], "links": [], "keyfacts": {},
  "tables": {
    "Parties":[{"name":"...", "role":"..."}],
    "Amounts":[{"text":"...", "value":0.0, "currency":"EUR|null"}],
    "Dates":[{"text":"...", "iso":"YYYY-MM-DD|null"}]
  }
}
```

## Ø³ÙŠØ§Ø³Ø§Øª Ø§Ù„Ø¬ÙˆØ¯Ø©
- **ØªÙˆØ§ÙÙ‚**: Ø¥Ø¶Ø§ÙØ§Øª Ø§Ù„Ø­Ù‚ÙˆÙ„ ØªÙƒÙˆÙ† Ø§Ø®ØªÙŠØ§Ø±ÙŠØ© (MINOR). ÙƒØ³Ø± Ø§Ù„Ø¹Ù‚Ø¯ ÙŠØ­ØªØ§Ø¬ `v2`.
- **Ø£Ø¯Ø§Ø¡**: p95 â‰¤ 2s Ù„Ù…Ø³Ø§Ø± Ø§Ù„Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ø¹Ù„Ù‰ Ø£Ø­Ø¬Ø§Ù… Ø¹ÙŠÙ‘Ù†ÙŠØ©.
- **ØªØ³Ø¬ÙŠÙ„**: Correlation-ID ÙÙŠ Ø§Ù„Ø§Ø³ØªØ¬Ø§Ø¨Ø§Øª ÙˆØªØ­Ø°ÙŠØ±Ø§Øª > 2s.

## Ù…Ø³Ø§Ø± Ø§Ù„ØªØ·ÙˆÙŠØ± Ø§Ù„Ù…Ù‚ØªØ±Ø­
1) ÙØµÙ„ Ø·Ø¨Ù‚Ø© **Service** Ø¨ÙˆØ§Ø¬Ù‡Ø© `ContractExtractor` (rules â†’ AI Ù„Ø§Ø­Ù‚Ù‹Ø§).  
2) Ù‚ÙˆØ§Ù„Ø¨ Schemas/Services/Routers Ù„ÙƒÙ„ Ù…ÙˆØ¯ÙŠÙ„ Ø¬Ø¯ÙŠØ¯ (devices/beds).  
3) JSON Schema Ù„Ù„ØªØ­Ù‚Ù‚ Ø§Ù„Ø¢Ù„ÙŠ Ù…Ù† Ø§Ù„ØªÙˆØ§ÙÙ‚.  
4) ØªÙˆØ³ÙŠØ¹ i18n ÙˆØ§Ù„ØªØµØ¯ÙŠØ± (Excel/CSV/JSONL).


## Ù†Ù‚Ø§Ø· Ø§Ù„Ù†Ù‡Ø§ÙŠØ© Ø§Ù„Ø­Ø§Ù„ÙŠØ© (Ù…ÙØ­Ø¯Ù‘Ø« 2025-09-13)
- `GET /healthz` â†’ ÙØ­Øµ Ø¬Ø§Ù‡Ø²ÙŠØ© Ø§Ù„Ø®Ø¯Ù…Ø©.
- `POST /v1/extract` â†’ Ø§Ø³ØªØ®Ø±Ø§Ø¬ (Ù†Øµ/Ù…Ù„Ù DOCX) ÙˆØ¥Ø±Ø¬Ø§Ø¹ JSON Ù…ÙˆØ­Ø¯.

**Ø§Ù„Ø±Ø§ÙˆØªØ±Ø§Øª:** `backend/app/routers/health.py`, `backend/app/routers/contracts_api.py`.

## Extractors Ø§Ù„Ù…ÙØ¹Ù„Ø© Ø§Ù„Ø¢Ù†
- `engine/extractors/dates.py`
- `engine/extractors/money.py`
- `engine/extractors/parties.py`

## Ø§Ù„Ù…Ù†Ø§ÙØ° ÙˆØ§Ù„Ø³ÙƒØ±Ø¨ØªØ§Øª
- API: **8020** â€” Uvicorn Ø¹Ø¨Ø± `scripts/start_core.ps1` Ø£Ùˆ `Start.bat`
- UI: **8502** â€” Streamlit Ø¹Ø¨Ø± `scripts/start_core.ps1` Ø£Ùˆ `Start.bat`
- Ù„Ù„Ø¥ÙŠÙ‚Ø§Ù: `Stop.bat`ØŒ Ù„Ù„Ø§Ø®ØªØ¨Ø§Ø±: `Test.bat`ØŒ ÙˆÙ„ØªÙˆÙ„ÙŠØ¯ Ø§Ù„Ø±Ø³ÙˆÙ…Ø§Øª: `Render-Diagrams.bat` / `scripts/render_diagrams.ps1`

## Ø§Ù„Ù€ Schemas
- ØªØ¹Ø±ÙŠÙØ§Øª JSON: `schemas/api_response.schema.json`, `schemas/manifest.schema.json`

