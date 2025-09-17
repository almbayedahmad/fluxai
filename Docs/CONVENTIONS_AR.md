# Ù‚ÙˆØ§Ø¹Ø¯ Ø§Ù„ØªØ³Ù…ÙŠØ© ÙˆØªÙ…ÙˆØ¶Ø¹ Ø§Ù„Ù…Ù„ÙØ§Øª (Windows-first)

> Ù‡Ø°Ù‡ Ø§Ù„ÙˆØ«ÙŠÙ‚Ø© Ù…Ø¶Ù…Ù†Ø© Ù…Ù† Ù…Ù„Ù Ø®Ø§Ø±Ø¬ÙŠ ÙˆØªÙ… ØªÙ†Ø¸ÙŠÙÙ‡Ø§ Ù…Ù† Ø§Ù„Ø±Ù…ÙˆØ² Ø§Ù„ØªÙŠ Ù‚Ø¯ ØªØ¸Ù‡Ø± ÙƒÙ…Ø±Ø¨Ø¹Ø§Øª Ø¹Ù„Ù‰ Ø¨Ø¹Ø¶ Ø§Ù„Ù…Ø­Ø±Ø±Ø§Øª. ÙŠÙ…ÙƒÙ† ÙˆØ¶Ø¹Ù‡Ø§ ÙÙŠ: `docs/CONVENTIONS_AR.md` Ø¯Ø§Ø®Ù„ Ø§Ù„Ù…Ø´Ø±ÙˆØ¹.

#  Naming & Placement Conventions (Windowsâ€‘first)

> Ù…Ø¹ÙŠØ§Ø± Ø¹Ù…Ù„ÙŠ Ù…Ø®ØªØµØ± Ù„ØªØ³Ù…ÙŠØ© **Ø§Ù„Ù…Ù„ÙØ§Øª/Ø§Ù„Ø£ØµÙ†Ø§Ù/Ø§Ù„Ø¯ÙˆØ§Ù„** ÙˆØ£ÙŠÙ† Ù†Ø¶Ø¹ **Ø§Ù„Ù…Ù„ÙØ§Øª Ø§Ù„Ø¬Ø¯ÙŠØ¯Ø©** Ø¯Ø§Ø®Ù„ Ø§Ù„Ù…Ø´Ø±ÙˆØ¹.

## 0) Ù…Ø¨Ø§Ø¯Ø¦ Ø¹Ø§Ù…Ø©
- **Ø§Ù„Ù„ØºØ©:** Ø£Ø³Ù…Ø§Ø¡ Ø§Ù„Ù…Ù„ÙØ§Øª ÙˆØ§Ù„Ù…Ø¬Ù„Ø¯Ø§Øª Ø¨Ø§Ù„Ø¥Ù†Ø¬Ù„ÙŠØ²ÙŠØ©ØŒ **snake_case** Ù„Ù„Ù…Ù„ÙØ§Øª ÙˆØ§Ù„Ø¯ÙˆØ§Ù„ØŒ **PascalCase** Ù„Ù„Ø£ØµÙ†Ø§Ù.
- **ØµÙØº Ø§Ù„Ø£Ø³Ù…Ø§Ø¡ Ù…Ù† Ø§Ù„Ù…Ø¬Ø§Ù„** (domain) ÙˆØ¨ÙˆØ¶ÙˆØ­: `clauses`, `amount_normalizer`, `date_parser`.
- **Ù…Ù„Ù = Ù…Ù‡Ù…Ø© ÙˆØ§Ø­Ø¯Ø©**. Ø£ÙŠ Ù…Ù†Ø·Ù‚ ÙƒØ¨ÙŠØ± â†’ Ù…Ø¬Ù„Ø¯ ÙØ±Ø¹ÙŠ.

---

## 1) Backend (FastAPI)
```
backend/app/
â”œâ”€ main.py                        # ØªÙ‡ÙŠØ¦Ø© Ø§Ù„ØªØ·Ø¨ÙŠÙ‚ + CORS + health + Ø±Ø¨Ø· Ø§Ù„Ø±Ø§ÙˆØªØ±Ø§Øª
â”œâ”€ routers/                       # Endpoints (ÙˆØ§Ø¬Ù‡Ø§Øª Ø¹Ø§Ù…Ø©)
â”‚  â”œâ”€ extraction.py               # POST /v1/v1/extract  (Ù‚Ø§Ø¦Ù…)
â”‚  â””â”€ <resource>.py               # Ù…Ø«Ø§Ù„: clauses.py â†’ /v1/clauses
â”œâ”€ services/                      # Ù…Ù†Ø·Ù‚ Ø§Ù„Ù…Ø¬Ø§Ù„ (Business)
â”‚  â””â”€ <area>_service.py           # Ù…Ø«Ø§Ù„: clauses_service.py
â”œâ”€ engine/                        # Ù…Ø­Ø±Ùƒ Ø§Ù„Ø§Ø³ØªØ®Ø±Ø§Ø¬ (Ù‚Ø§Ø¨Ù„ Ù„Ù„Ø§Ø³ØªØ¨Ø¯Ø§Ù„)
â”‚  â”œâ”€ rule_extractor.py           # Ø§Ù„Ù†Ù…ÙˆØ°Ø¬ Ø§Ù„Ø­Ø§Ù„ÙŠ (Ù‚Ø§Ø¦Ù…)
â”‚  â””â”€ <feature>_extractor.py      # Ù…Ø«Ø§Ù„: clauses_extractor.py
â”œâ”€ schemas/                       # Ù†Ù…Ø§Ø°Ø¬ Pydantic (Request/Response)
â”‚  â””â”€ <resource>.py               # Ù…Ø«Ø§Ù„: clauses.py (ClauseIn, ClauseOut)
â”œâ”€ utils/                         # Ø£Ø¯ÙˆØ§Øª Ù…Ø³Ø§Ø¹Ø¯Ø© Ø¹Ø§Ù…Ø©
â”‚  â””â”€ <topic>_utils.py            # Ù…Ø«Ø§Ù„: currency_utils.py
â””â”€ config.py                      # Ø¥Ø¹Ø¯Ø§Ø¯Ø§Øª (pydantic-settings)
```

### 1.1 ØªØ³Ù…ÙŠØ© Ø§Ù„Ù…Ù„ÙØ§Øª
- Ø±Ø§ÙˆØªØ±: `routers/<resource>.py` (Ø¬Ù…Ø¹ Ø¥Ù† ÙƒØ§Ù† ÙŠÙ…Ø«Ù„ Ù…Ø¬Ù…ÙˆØ¹Ø©) â†’ Ø£Ù…Ø«Ù„Ø©: `clauses.py`, `amounts.py`.
- Ø®Ø¯Ù…Ø©: `services/<area>_service.py` â†’ `extract_service.py`ØŒ `normalize_service.py`.
- Ù…Ø­Ø±Ùƒ: `engine/<feature>_extractor.py` â†’ `clauses_extractor.py`.
- Ù…Ø®Ø·Ø·Ø§Øª: `schemas/<resource>.py` â†’ Ø£ØµÙ†Ø§Ù Pydantic: `ClauseIn`, `ClauseOut`.
- Ø£Ø¯ÙˆØ§Øª: `utils/<topic>_utils.py`.

### 1.2 ØªØ³Ù…ÙŠØ© Ø§Ù„Ø¯ÙˆØ§Ù„/Ø§Ù„Ø£ØµÙ†Ø§Ù
- Ø¯ÙˆØ§Ù„ Ø§Ù„Ø±Ø§ÙˆØªØ±: `<verb>_<resource>` â†’ `post_extract`, `get_healthz`.
- Ø§Ù„Ø¯ÙˆØ§Ù„ Ø§Ù„Ø®Ø¯Ù…ÙŠØ©: Ø£ÙØ¹Ø§Ù„ ÙˆØ§Ø¶Ø­Ø© â†’ `extract_clauses(text)`, `normalize_amount(s)`.
- Ø§Ù„Ø£ØµÙ†Ø§Ù (Pydantic): **PascalCase** Ù…Ø¹ Ù„Ø§Ø­Ù‚Ø© `In`/`Out`/`Model` â†’ `PartyOut`, `AmountModel`.

### 1.3 Ø£Ø³Ù…Ø§Ø¡ Ø§Ù„Ù…Ø³Ø§Ø±Ø§Øª (Routes)
- Ø¨Ø§Ø¯Ø¦Ø© Ù†Ø³Ø®Ø©: **`/v1`** Ø¯Ø§Ø¦Ù…Ù‹Ø§.
- Ø¬Ù…Ø¹ Ù„Ù„Ù…Ø¬Ù…ÙˆØ¹Ø§Øª: `/v1/clauses`ØŒ `/v1/amounts`.
- Ø¹Ù…Ù„ÙŠØ§Øª Ù…Ø®ØµØµØ© ÙƒØ£ÙØ¹Ø§Ù„: `/v1/v1/extract`, `/v1/validate`.
- Ø£Ø®Ø·Ø§Ø¡ Ù…ØªØ³Ù‚Ø©: 400 (Ù…Ø¯Ø®Ù„Ø§Øª)ØŒ 422 (ØªØ­Ù‚Ù‚)ØŒ 500 (Ø¯Ø§Ø®Ù„ÙŠ).

---

## 2) Frontend (Streamlit)
```
frontend/
â”œâ”€ app.py                         # Ø§Ù„ØµÙØ­Ø© Ø§Ù„Ø±Ø¦ÙŠØ³ÙŠØ©
â”œâ”€ pages/                         # (Ø§Ø®ØªÙŠØ§Ø±ÙŠ) ØµÙØ­Ø§Øª Ø¥Ø¶Ø§ÙÙŠØ© Ù…ØªØ¹Ø¯Ø¯Ø©
â”‚  â””â”€ 01_clauses.py               # ØªØ±Ù‚ÙŠÙ… Ø«Ù… Ø§Ø³Ù… Ù…ÙÙ‡ÙˆÙ…
â”œâ”€ ui/                            # (Ø§Ø®ØªÙŠØ§Ø±ÙŠ) Ù…ÙƒÙˆÙ†Ø§Øª/ÙˆØ¸Ø§Ø¦Ù Ø§Ù„Ø¹Ø±Ø¶
â”‚  â””â”€ tables.py
â””â”€ utils/                         # (Ø§Ø®ØªÙŠØ§Ø±ÙŠ) Ø£Ø¯ÙˆØ§Øª Ø¹Ø§Ù…Ø© Ù„Ù„ÙˆØ§Ø¬Ù‡Ø©
   â””â”€ http_client.py
```

### 2.1 Ø§Ù„ØªØ³Ù…ÙŠØ©
- ØµÙØ­Ø§Øª: `pages/<order>_<name>.py` â†’ `01_extraction.py`, `02_analysis.py`.
- ØªÙˆØ§Ø¨Ø¹ Ø§Ù„Ø¹Ø±Ø¶: `ui/<component>.py` â†’ `tables.py`, `download.py`.
- Ø§Ù„Ø¯ÙˆØ§Ù„ snake_case: `render_parties_table(df)`.

---

## 3) Tests (pytest)
```
tests/
â”œâ”€ conftest.py
â”œâ”€ test_000_healthz.py
â”œâ”€ test_001_syntax.py
â”œâ”€ test_010_extract_rules.py
â”œâ”€ test_020_extract_endpoint.py
â””â”€ test_<NNN>_<topic>.py         # Ø£Ø¶Ù Tests Ø¬Ø¯ÙŠØ¯Ø© Ø¨Ù‡Ø°Ø§ Ø§Ù„Ù†Ù…Ø·
```
- **Ø§Ù„ØªØ³Ù…ÙŠØ©:** `test_<Ø±Ù‚Ù… ØªØ±ØªÙŠØ¨ÙŠ>_<Ù…ÙˆØ¶ÙˆØ¹>.py` â†’ ÙŠØ³Ù‡Ù„ Ø§Ù„ÙØ±Ø² ÙˆØ§Ù„Ù…Ø±Ø§Ø¬Ø¹Ø©.
- **ÙˆØµÙ Ø§Ù„Ù‡Ø¯Ù** Ø¯Ø§Ø®Ù„ Docstring Ø£Ø¹Ù„Ù‰ ÙƒÙ„ Ù…Ù„Ù.
- Ø£Ø³Ù…Ø§Ø¡ Ø§Ù„Ø§Ø®ØªØ¨Ø§Ø±Ø§Øª: `test_<behavior>_when_<condition>_then_<result>` Ø¹Ù†Ø¯ Ø§Ù„Ø­Ø§Ø¬Ø©.

---

## 4) Scripts (Windows PowerShell)
```
scripts/
â”œâ”€ run_all.ps1
â”œâ”€ run_api.ps1
â”œâ”€ run_ui.ps1
â”œâ”€ build_manifest.ps1            # (Ù„Ù„Ø§ØªÙ…ØªØ© Ø§Ù„Ù…Ù‚ØªØ±Ø­Ø©)
â”œâ”€ diff_manifest.ps1             # "
â””â”€ bump_version.ps1              # "
```
- **Verb-Noun** Ø¯Ø§Ø¦Ù…Ù‹Ø§: `build_manifest`, `diff_manifest`, `bump_version`.

---

## 5) Docs
- Ø§Ù„Ø¬Ø°Ø±: `ARCHITECTURE.md` (Ù…Ø±Ø¬Ø¹ Ø£Ø³Ø§Ø³ÙŠ).
- Ù…Ø³ØªÙ†Ø¯Ø§Øª Ø¥Ø¶Ø§ÙÙŠØ©: `docs/<area>_<purpose>.md` â†’ `docs/extractor_design.md`.

---

## 6) Ù…ÙØ§ØªÙŠØ­ JSON ÙˆExcel
- **JSON:** Ø£Ø³Ù…Ø§Ø¡ Ø§Ù„Ø¬Ø¯Ø§ÙˆÙ„ **TitleCase** (`Parties`, `Amounts`, `Dates`)ØŒ Ù…ÙØ§ØªÙŠØ­ Ø§Ù„Ø­Ù‚ÙˆÙ„ **camel_case ØµØºÙŠØ±**: `name`, `role`, `value`, `currency`, `iso`.
- **Excel:** Ø£ÙˆØ±Ø§Ù‚ Ø¨Ù†ÙØ³ Ø£Ø³Ù…Ø§Ø¡ Ø§Ù„Ø¬Ø¯Ø§ÙˆÙ„Ø› ÙˆØ±Ù‚Ø© `Raw` Ùˆ `Summary` Ø«Ø§Ø¨ØªØªØ§Ù†.

---

## 7) Matrix: Ø£ÙŠÙ† Ø£Ø¶Ø¹ Ø§Ù„Ø´ÙŠØ¡ Ø§Ù„Ø¬Ø¯ÙŠØ¯ØŸ

| Ù…Ø§ Ø§Ù„Ø°ÙŠ Ø³ØªØ¶ÙŠÙÙ‡ØŸ | Ø§Ø³Ù… Ø§Ù„Ù…Ù„Ù | Ø£ÙŠÙ† ÙŠÙˆØ¶Ø¹ØŸ | Ù…Ù„Ø§Ø­Ø¸Ø§Øª Ø§Ù„ØªØ³Ù…ÙŠØ©/Ø§Ù„Ù…Ø³Ø§Ø± |
|---|---|---|---|
| Endpoint Ø¬Ø¯ÙŠØ¯ Ù„Ù…ÙˆØ±Ø¯ Clauses | `clauses.py` | `backend/app/routers/` | Ø§Ù„Ù…Ø³Ø§Ø±: `/v1/clauses` |
| Ù…Ù†Ø·Ù‚ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Clauses | `clauses_extractor.py` | `backend/app/engine/` | Ø¯Ø§Ù„Ø©: `extract_clauses(text)` |
| Ø®Ø¯Ù…Ø© ØªÙ†Ø³ÙŠÙ‚ Ù…Ø¨Ø§Ù„Øº | `amount_normalizer.py` | `backend/app/services/` | `normalize_amount(s)` |
| Ù…Ø®Ø·Ø·Ø§Øª Pydantic Ù„Ù„Ù€ Clauses | `clauses.py` | `backend/app/schemas/` | Ø£ØµÙ†Ø§Ù: `ClauseIn`, `ClauseOut` |
| Ø£Ø¯ÙˆØ§Øª Ø¹Ù…Ù„Ø© | `currency_utils.py` | `backend/app/utils/` | Ø¯ÙˆØ§Ù„ ØµØºÙŠØ±Ø© ÙˆÙ…ØªÙƒØ±Ø±Ø© |
| ØµÙØ­Ø© Ø¹Ø±Ø¶ Ø¬Ø¯ÙŠØ¯Ø© | `03_clauses.py` | `frontend/pages/` | Ø±Ù‚Ù… ØªØ±ØªÙŠØ¨ÙŠ + Ø§Ø³Ù… ÙˆØ§Ø¶Ø­ |
| Ù…ÙƒÙˆÙ‘Ù† UI | `tables.py` | `frontend/ui/` | ÙˆØ¸Ø§Ø¦Ù `render_*` ÙÙ‚Ø· |
| Ø§Ø®ØªØ¨Ø§Ø± Ù„Ù„ÙˆØ­Ø¯Ø© | `test_030_clauses.py` | `tests/` | Docstring ÙŠØ´Ø±Ø­ Ø§Ù„Ù‡Ø¯Ù |
| Ø³ÙƒØ±Ø¨Øª Ù…Ø³Ø§Ø¹Ø¯ | `build_manifest.ps1` | `scripts/` | Verb-Noun |

---

## 8) Ù‚ÙˆØ§Ø¹Ø¯ Ø§Ù„Ø£Ø³Ù…Ø§Ø¡ Ø§Ù„Ø³Ø±ÙŠØ¹Ø©
- Ù…Ù„ÙØ§Øª: **snake_case** Ù‚ØµÙŠØ±Ø© ÙˆÙ…Ø¹Ø¨Ø±Ø©: `date_parser.py`, `excel_exporter.py`.
- Ø£ØµÙ†Ø§Ù: **PascalCase**: `DateParser`, `ExcelExporter`.
- Ø¯ÙˆØ§Ù„/Ù…ØªØºÙŠØ±Ø§Øª: **snake_case**: `parse_date`, `to_excel_bytes`.
- Ø«ÙˆØ§Ø¨Øª: `UPPER_SNAKE`: `DEFAULT_PORT`.
- Ø¨ÙŠØ¦Ø©/ENV: `APP_*` Ø£Ùˆ `EXTRACT_*`: `EXTRACT_API_URL`.

---

## 9) Ø¥ØµØ¯Ø§Ø±/ØªØºÙŠÙŠØ±Ø§Øª (SemVer)
- **MAJOR**: ØªØºÙŠÙŠØ± Ø¹Ù‚Ø¯ Ø¹Ø§Ù… (Endpoint/JSON) Ø£Ùˆ Ø­Ø°Ù Ø­Ù‚Ù„ Ø«Ø§Ø¨Øª.
- **MINOR**: Ø¥Ø¶Ø§ÙØ© Ù…ÙŠØ²Ø§Øª Ø¨Ø¯ÙˆÙ† ÙƒØ³Ø± (Ø­Ù‚ÙˆÙ„ Ø§Ø®ØªÙŠØ§Ø±ÙŠØ©/Ø¬Ø¯Ø§ÙˆÙ„ Ø¬Ø¯ÙŠØ¯Ø©).
- **PATCH**: Ø¥ØµÙ„Ø§Ø­Ø§Øª Ø¯Ø§Ø®Ù„ÙŠØ©/Ø£Ø¯Ø§Ø¡/ØªÙ†Ø¸ÙŠÙ.

---

## 10) Ù…Ø«Ø§Ù„ Ø³Ø±ÙŠØ¹ - Ø¥Ø¶Ø§ÙØ© Clauses
1) Ø£Ù†Ø´Ø¦: `backend/app/engine/clauses_extractor.py` Ø¨Ø¯Ø§Ù„Ø© `extract_clauses(text)`.
2) Ø£Ù†Ø´Ø¦: `backend/app/routers/clauses.py` Ø¨Ù…Ø³Ø§Ø± `POST /v1/clauses` ÙŠØ³ØªØ¯Ø¹ÙŠ Ø§Ù„Ø¯Ø§Ù„Ø©.
3) (Ø§Ø®ØªÙŠØ§Ø±ÙŠ) `backend/app/schemas/clauses.py` Ù„ØªØ¹Ø±ÙŠÙ Ø·Ù„Ø¨/Ø§Ø³ØªØ¬Ø§Ø¨Ø©.
4) Ø£Ø¶Ù ØµÙØ­Ø©: `frontend/pages/03_clauses.py` Ù„Ø¹Ø±Ø¶ Ø§Ù„Ù†ØªØ§Ø¦Ø¬.
5) Ø£Ø¶Ù ØªÙŠØ³Øª: `tests/test_030_clauses.py` Ø¨ÙˆØµÙ ÙˆØ§Ø¶Ø­.
6) Ø­Ø¯Ø« `CHANGELOG.md` Ùˆ `NEW_ADDITIONS.md` (Ø£Ùˆ Ø§ØªØ±Ùƒ Ø§Ù„Ø£ØªÙ…ØªØ© ØªØ¹Ù…Ù„ Ø°Ù„Ùƒ).

