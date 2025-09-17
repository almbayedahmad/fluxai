# Ù…Ø¹Ù…Ø§Ø±ÙŠØ© â€” Ù…Ø³ØªØ®Ø±Ø¬ Ø§Ù„Ø¹Ù‚ÙˆØ¯ (Windowsâ€‘first)

> Ù‡Ø°Ù‡ Ø§Ù„Ù†Ø³Ø®Ø© Ø§Ù„Ø¹Ø±Ø¨ÙŠØ© Ù…Ù†Ø¸Ù…Ø© Ù…Ù† Ø§Ù„Ù…Ù„Ù Ø§Ù„Ù…Ø±ÙÙˆØ¹ØŒ Ù…Ø¹ Ø§Ù„Ø­ÙØ§Ø¸ Ø¹Ù„Ù‰ Ù†ÙØ³ Ø§Ù„Ù…Ø¶Ù…ÙˆÙ† Ø§Ù„ÙÙ†ÙŠ.

## 1) Ø§Ù„Ù‡Ø¯Ù
- ØªØ­ÙˆÙŠÙ„ Ù†ØµÙˆØµ Ø§Ù„Ø¹Ù‚ÙˆØ¯ Ø¥Ù„Ù‰ Ø¨ÙŠØ§Ù†Ø§Øª Ù…Ù†Ø¸Ù…Ø© (Parties/Amounts/Dates) Ø¹Ø¨Ø± FastAPI + Streamlit.
- Ø¨Ù†ÙŠØ© JSON Ù…ÙˆØ­Ù‘Ø¯Ø© ÙˆØ«Ø§Ø¨ØªØ© Ù„Ù„Ø±Ø¯ÙˆØ¯ØŒ Ø¨ØºØ¶ Ø§Ù„Ù†Ø¸Ø± Ø¹Ù† Ù…Ø­Ø±Ùƒ Ø§Ù„Ø§Ø³ØªØ®Ø±Ø§Ø¬.
- ØªØµØ¯ÙŠØ± Excel Ø«Ø§Ø¨Øª (Sheets Ù„Ù„Ø¬Ø¯Ø§ÙˆÙ„ + Raw + Summary).
- Windows-first Ù„Ù„ØªØ´ØºÙŠÙ„ ÙˆØ§Ù„Ø£ØªÙ…ØªØ©.

## 2) Ø§Ù„ÙˆØ­Ø¯Ø§Øª
- `backend/app/main.py` â€” ØªÙ‡ÙŠØ¦Ø©ØŒ CORSØŒ healthØŒ Ø±Ø¨Ø· Ø§Ù„Ø±Ø§ÙˆØªØ±Ø§Øª
- `backend/app/routers/*` â€” Endpoints Ø¹Ø§Ù…Ø© (extraction, ...)
- `backend/app/rule_extractor.py` â€” Ù…Ø­Ø±Ùƒ Ù‚ÙˆØ§Ø¹Ø¯ Ù‚Ø§Ø¨Ù„ Ù„Ù„Ø§Ø³ØªØ¨Ø¯Ø§Ù„
- `frontend/app.py` â€” ÙˆØ§Ø¬Ù‡Ø© Ù„Ø±ÙØ¹/Ø¹Ø±Ø¶/ØªÙ†Ø²ÙŠÙ„ Excel
- `tests/` â€” pytest (health, syntax, unit, api)
- `scripts/` â€” PowerShell (ØªØ´ØºÙŠÙ„ ÙˆØ¨Ù†Ø§Ø¡ Manifest Ùˆ Diff)
- `.project/` â€” Ù„Ù‚Ø·Ø§Øª Manifest ÙˆÙ†ØªØ§Ø¦Ø¬ diff
- `CHANGELOG.md` / `NEW_ADDITIONS.md` â€” Ø³Ø¬Ù„Ø§Øª Ø§Ù„ØªØºÙŠÙŠØ±Ø§Øª/Ø§Ù„Ø¥Ø¶Ø§ÙØ§Øª
- `CONVENTIONS.md` â€” Ù…Ø¹Ø§ÙŠÙŠØ± Ø§Ù„ØªØ³Ù…ÙŠØ© ÙˆØ§Ù„Ù…ÙˆØ§Ø¶Ø¹
- `ai_dev_contract/` â€” Ø¯Ù„ÙŠÙ„ Ø§Ù„ØªØ·ÙˆÙŠØ± Ù…Ø¹ ChatGPT + `apply_ai_changes.ps1`

## 3) Ø§Ù„Ø¹Ù‚ÙˆØ¯ Ø§Ù„Ø¹Ø§Ù…Ø©
### 3.1 Endpoints
- `GET /healthz` â†’ ÙŠØ¹ÙŠØ¯: `{ "ok": true }`
- `POST /v1/extract` (Ø§Ø³Ù… Ø¨Ø¯ÙŠÙ„: `/extraction/v1/extract`)
  - **Ø§Ù„Ø·Ù„Ø¨**: `file` Ø£Ùˆ `text`
  - **Ø§Ù„Ø§Ø³ØªØ¬Ø§Ø¨Ø©**: JSON Ù…ÙˆØ­Ù‘Ø¯ (Ø§Ù†Ø¸Ø± Ø£Ø¯Ù†Ø§Ù‡)

### 3.2 JSON Ø§Ù„Ù…ÙˆØ­Ø¯
```json
{
  "entities": [], "spans": [], "links": [], "keyfacts": {
  },
  "tables": {
    "Parties": [{"name":"string","role":"string"}],
    "Amounts": [{"text":"string","value":0.0,"currency":"EUR|USD|GBP|CHF|null"}],
    "Dates":   [{"text":"string","iso":"YYYY-MM-DD|null"}]
  }
}
```

### 3.3 Excel
- Sheets: Parties / Amounts / Dates (Ø¥Ù† ÙˆÙØ¬Ø¯Øª Ø¨ÙŠØ§Ù†Ø§Øª)
- **Raw**: JSON ÙƒØ§Ù…Ù„ ÙƒØ³Ù„Ø³Ù„Ø©
- **Summary**: ØªÙÙ†Ø´Ø£ Ø¥Ø°Ø§ Ù„Ù… ÙŠÙØ³ØªØ®Ø±Ø¬ Ø£ÙŠ Ø¬Ø¯ÙˆÙ„

## 4) Ø³ÙŠØ§Ø³Ø© Ø§Ù„Ø¥ØµØ¯Ø§Ø±Ø§Øª (SemVer)
- **MAJOR**: ÙƒØ³Ø± Ø¹Ù‚Ø¯ Ø¹Ø§Ù… (Endpoint/JSON)
- **MINOR**: Ø¥Ø¶Ø§ÙØ§Øª ØºÙŠØ± ÙƒØ§Ø³Ø±Ø©
- **PATCH**: Ø¥ØµÙ„Ø§Ø­Ø§Øª/ØªØ­Ø³ÙŠÙ†Ø§Øª Ø¯Ø§Ø®Ù„ÙŠØ©

## 5) Ø§Ù„Ø£ØªÙ…ØªØ©
- **post-commit** (PowerShell): ØªØ­Ø¯ÙŠØ« CHANGELOG/NEW_ADDITIONS + Ø¨Ù†Ø§Ø¡ Manifest & Diff.
- `build_manifest.ps1` â†’ ÙŠÙˆÙ„Ù‘Ø¯ `.project/PROJECT_MANIFEST.json` + `snapshots/unreleased.json`
- `diff_manifest.ps1` â†’ ÙŠÙ‚Ø§Ø±Ù† Ù…Ø¹ Ø¢Ø®Ø± snapshotØŒ ÙŠÙƒØªØ¨ `.project/diffs/<ts>.json`ØŒ ÙˆÙŠØ­Ø¯Ù‘Ø« Ø§Ù„Ø³Ø¬Ù„Ø§Øª.

## 6) Ø§Ù„Ø§Ø®ØªØ¨Ø§Ø±Ø§Øª
- `test_000_healthz.py` â€” ÙØ­Øµ Ø§Ù„ØµØ­Ø©
- `test_001_syntax.py` â€” ÙŠÙ„ØªÙ‚Ø· SyntaxError
- `test_010_extract_rules.py` â€” Unit
- `test_020_extract_endpoint.py` â€” API

## 7) Ø®Ø§Ø±Ø·Ø© Ø§Ù„Ø·Ø±ÙŠÙ‚
- Ø¥Ø¶Ø§ÙØ© Ø¬Ø¯Ø§ÙˆÙ„ Ø¬Ø¯ÙŠØ¯Ø© (Clausesâ€¦) ÙƒÙ€ MINOR
- Ø§Ø¹ØªÙ…Ø§Ø¯ JSON Schema Ù„Ù„ØªØ­Ù‚Ù‚ Ø§Ù„Ø¢Ù„ÙŠ (ÙƒØ´Ù ÙƒØ³Ø± Ø§Ù„ØªÙˆØ§ÙÙ‚)
- Ø³Ù„Ù‘Ù… Ù‚ÙŠØ§Ø³Ø§Øª Ø£Ø¯Ø§Ø¡ Ø£Ø³Ø§Ø³ÙŠØ©


## Extractors Ø§Ù„Ø­Ø§Ù„ÙŠØ© (Ù…ÙØ­Ø¯Ù‘Ø« 2025-09-13)
- `backend/app/engine/extractors/dates.py` â€” ØªÙˆØ§Ø±ÙŠØ®
- `backend/app/engine/extractors/money.py` â€” Ù…Ø¨Ø§Ù„Øº
- `backend/app/engine/extractors/parties.py` â€” Ø£Ø·Ø±Ø§Ù



### 3.3 Ø£Ù…Ø«Ù„Ø© Ø·Ù„Ø¨/Ø§Ø³ØªØ¬Ø§Ø¨Ø©

**Ø·Ù„Ø¨ Ù†Øµ Ø¨Ø³ÙŠØ·**
```http
POST /v1/extract HTTP/1.1
Content-Type: application/json

{
  "text": "zwischen Ali (KÃ¤ufer) und Sara (VerkÃ¤ufer). Betrag: 12.500,00 â‚¬ am 01.02.2024."
}
```

**Ø§Ø³ØªØ¬Ø§Ø¨Ø© JSON (Ù…Ø«Ø§Ù„ ØªÙˆØ¶ÙŠØ­ÙŠ Ù…ØªÙˆØ§ÙÙ‚ Ù…Ø¹ Ø§Ù„Ù€ schema Ø§Ù„Ø­Ø§Ù„ÙŠ)**
```json
{
  "ok": true,
  "meta": {
    "correlation_id": "c2f2b7e2-1234-4f67-9a90-1b2c3d4e5f6a",
    "model": "rules",
    "generated_at": "2025-09-13T12:00:00Z"
  },
  "entities": {
    "parties": [
      {"role": "buyer", "text": "Ali"},
      {"role": "seller", "text": "Sara"}
    ],
    "amounts": [
      {"value": 12500.00, "currency": "EUR", "raw": "12.500,00 â‚¬"}
    ],
    "dates": [
      {"value": "2024-02-01", "raw": "01.02.2024"}
    ]
  },
  "tables": {
    "Parties": [
      {"Role": "KÃ¤ufer", "Name": "Ali"},
      {"Role": "VerkÃ¤ufer", "Name": "Sara"}
    ],
    "Amounts": [
      {"Amount": "12.500,00 â‚¬", "Currency": "EUR"}
    ],
    "Dates": [
      {"Date": "01.02.2024"}
    ]
  },
  "raw_text": "zwischen Ali (KÃ¤ufer) und Sara (VerkÃ¤ufer). Betrag: 12.500,00 â‚¬ am 01.02.2024."
}
```

> Ù…Ù„Ø§Ø­Ø¸Ø©: Ù‡Ø°Ø§ Ø§Ù„Ù…Ø«Ø§Ù„ ØªÙˆØ¶ÙŠØ­ÙŠØ› Ø£Ø¹Ù…Ø¯Ø© Ø§Ù„Ø¬Ø¯Ø§ÙˆÙ„ Ù‚Ø¯ ØªØ®ØªÙ„Ù Ù‚Ù„ÙŠÙ„Ù‹Ø§ Ø¨Ø­Ø³Ø¨ Ù‚ÙˆØ§Ø¹Ø¯ Ø§Ù„Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ø§Ù„Ù†Ø´Ø·Ø©.

