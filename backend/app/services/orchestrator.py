from typing import Any, Dict, Optional

from app.core.models import ContractExtract

from backend.extraction.providers import docx_fields as provider_docx_fields
from backend.extraction.providers import rule_text as provider_rule_text
from backend.extraction.providers import spans as provider_spans


def merge_pref(a: Dict[str, Any], b: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(a)
    for k, v in (b or {}).items():
        if k not in out or out[k] in (None, "", [], {}):
            out[k] = v
    return out


def run_extract(
    *,
    input_text: Optional[str] = None,
    file_bytes: Optional[bytes] = None,
    filename: Optional[str] = None,
    flags: Optional[Dict[str, bool]] = None,
    locale: str = "de-DE",
) -> Dict[str, Any]:
    flags = flags or {"enable_spans": True, "enable_docx_fields": True, "enable_rule_text": True}
    result = ContractExtract(ok=True)
    result.meta.update({"version": "fluxai.v2.1", "locale": locale})
    if filename:
        result.doc.update(
            {"type": "docx" if filename.lower().endswith(".docx") else "txt", "filename": filename}
        )
    else:
        result.doc.update({"type": "text", "filename": None})

    providers_out = []
    if file_bytes and filename and filename.lower().endswith(".docx"):
        if flags.get("enable_docx_fields", True):
            providers_out.append(provider_docx_fields.run(file_bytes))
        if flags.get("enable_spans", True):
            providers_out.append(provider_spans.run(docx_bytes=file_bytes))
        if flags.get("enable_rule_text", True):
            providers_out.append(provider_rule_text.run(input_text or ""))
    else:
        if flags.get("enable_rule_text", True):
            providers_out.append(provider_rule_text.run(input_text or ""))
        if flags.get("enable_spans", True):
            providers_out.append(provider_spans.run(text=input_text or ""))

    precedence = {"docx_fields": 3, "spans": 2, "rule_text": 1}
    for key in ("fields", "tables", "provenance", "debug"):
        merged = {}
        for out in sorted(
            providers_out,
            key=lambda d: precedence.get(d.get("debug", {}).get("provider"), 0),
            reverse=True,
        ):
            if key == "debug":
                merged.setdefault("providers", []).append(out.get("debug", {}))
            else:
                merged = merge_pref(merged, out.get(key, {}))
        setattr(result, key, merged)
    for key in ("spans", "entities", "links", "compliance"):
        merged_list = []
        for out in sorted(
            providers_out,
            key=lambda d: precedence.get(d.get("debug", {}).get("provider"), 0),
            reverse=True,
        ):
            merged_list.extend(out.get(key, []) or [])
        setattr(result, key, merged_list)

    if result.tables.get("Amounts"):
        try:
            eur_values = [
                row.get("amount")
                for row in result.tables["Amounts"]
                if isinstance(row.get("amount"), (int, float))
            ]
            if eur_values:
                result.keyfacts["approx_total_eur"] = max(eur_values)
        except Exception:
            pass
    return result.model_dump()
