import hashlib
from typing import Any, Dict

from app.core.normalizers import normalize_date, normalize_money


def _hash_id(label: str, value: str) -> str:
    return hashlib.sha1(f"{label}::{value}".encode()).hexdigest()[:16]


def run(text: str, locale: str = "de-DE") -> Dict[str, Any]:
    out = {
        "fields": {},
        "tables": {"Parties": [], "Amounts": [], "Dates": []},
        "spans": [],
        "entities": [],
        "links": [],
        "provenance": {},
        "debug": {"provider": "rule_text"},
    }
    try:
        from backend.extraction.engine.rule_extractor import extract_rules

        rules = extract_rules(text)
        for k in ("fields", "tables", "spans", "entities", "links", "provenance"):
            if k in rules:
                out[k] = rules.get(k, {})
        out["debug"]["used"] = "engine.rule_extractor"
        return out
    except Exception as e:
        out["debug"]["fallback_error"] = str(e)
    if text:
        for tok in text.split():
            nd = normalize_date(tok)
            if nd:
                out["tables"]["Dates"].append(
                    {"date_text": tok, "date_iso": nd, "source": "rule_text"}
                )
        for line in text.splitlines():
            nm = normalize_money(line)
            if nm:
                val, cur = nm
                eid = _hash_id("MONEY", f"{val}{cur}")
                out["tables"]["Amounts"].append(
                    {"amount": val, "currency": cur, "source": "rule_text"}
                )
                out["entities"].append(
                    {
                        "id": eid,
                        "label": "MONEY",
                        "value": {"amount": val, "currency": cur},
                        "spans": [],
                    }
                )
    return out
