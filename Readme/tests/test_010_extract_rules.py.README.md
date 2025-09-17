# README — FLUXAI_V1/tests/test_010_extract_rules.py

**المسار:** `FLUXAI_V1/tests/test_010_extract_rules.py`  
**النوع:** `.py`

## الهدف العام
ملف اختبارات Pytest.

## الدوال
- **test_extract_rules_parties()** — 
- **test_extract_rules_amounts_de_and_en()** — 
- **test_extract_rules_dates_to_iso()** — 

## مقتطف من الكود (أول 120 سطرًا)
```python
"""
Unit tests for rule_extractor.extract_rules.
Purpose: ensure the rule-based prototype parses Parties / Amounts / Dates correctly.
"""
import pytest
from app.engine.rule_extractor import extract_rules

def test_extract_rules_parties():
    text = "Dieser Vertrag wird geschlossen zwischen Ali (Käufer) und Sara (Verkäufer)."
    out = extract_rules(text)
    parties = out.get("tables", {}).get("Parties", [])
    names = [p.get("name") for p in parties]
    roles = [p.get("role") for p in parties]
    assert "Ali" in names and "Sara" in names
    assert any(r.lower().startswith("k") or r.lower()=="buyer" for r in roles)  # Käufer/Buyer
    assert any(r.lower().startswith("v") or r.lower()=="seller" for r in roles)  # Verkäufer/Seller

def test_extract_rules_amounts_de_and_en():
    txt_de = "Der Preis beträgt 12.500,00 €."
    txt_en = "Total amount is USD 1,234.56 due."
    out_de = extract_rules(txt_de)
    out_en = extract_rules(txt_en)
    amt_de = out_de["tables"]["Amounts"][0]
    amt_en = out_en["tables"]["Amounts"][0]
    assert amt_de["value"] == 12500.00 and amt_de["currency"] == "EUR"
    assert amt_en["value"] == 1234.56 and amt_en["currency"] == "USD"

def test_extract_rules_dates_to_iso():
    text = "Effective date: 01.02.2024. Delivery by 1/3/24."
    out = extract_rules(text)
    dates = out["tables"]["Dates"]
    isos = [d["iso"] for d in dates if d.get("iso")]
    assert "2024-02-01" in isos or "2024-03-01" in isos
```