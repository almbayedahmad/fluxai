from typing import Any, Dict


def run(docx_bytes: bytes) -> Dict[str, Any]:
    out = {
        "fields": {},
        "tables": {},
        "spans": [],
        "entities": [],
        "links": [],
        "provenance": {},
        "debug": {"provider": "docx_fields"},
    }
    try:
        from backend.services.aggregator import aggregate
        from backend.services.docx_reader import read_docx_bytes

        content = read_docx_bytes(docx_bytes)
        fields, prov, dbg = aggregate(content)
        out["fields"] = fields or {}
        out["provenance"] = prov or {}
        out["debug"].update({"used": "services.aggregator"})
    except Exception as e:
        out["debug"]["fallback_error"] = str(e)
    return out

