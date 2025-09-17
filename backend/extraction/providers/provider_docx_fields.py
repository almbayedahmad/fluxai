from __future__ import annotations

from typing import Any, Dict, Tuple


def _normalize(result: Any) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    if isinstance(result, tuple):
        tmp = list(result) + [{}, {}, {}]
        return tmp[0] or {}, tmp[1] or {}, tmp[2] or {}
    if isinstance(result, dict):
        return (
            result.get("fields") or {},
            result.get("provenance") or {},
            result.get("debug") or {},
        )
    return {}, {}, {}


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
        fields, prov, dbg = _normalize(aggregate(content))
        out["fields"] = fields
        out["provenance"] = prov
        if dbg:
            out["debug"].update(dbg)
        out["debug"]["used"] = "services.aggregator"
    except Exception as exc:
        out["debug"]["fallback_error"] = str(exc)
    return out
