from typing import Any, Dict


def run(docx_bytes: bytes = None, text: str = None) -> Dict[str, Any]:
    out = {
        "fields": {},
        "tables": {},
        "spans": [],
        "entities": [],
        "links": [],
        "compliance": [],
        "provenance": {},
        "debug": {"provider": "spans"},
    }
    try:
        from app.services.span_pipeline import run_all_extractors
        from app.services.span_postprocess import build_entities, build_links, run_compliance
        from app.services.span_reader import linearize

        if docx_bytes and not text:
            lin = linearize(docx_bytes)
            text = lin.get("text", "")
            out["debug"]["linearized"] = True
        spans = run_all_extractors(text or "")
        entities = build_entities(spans)
        links = build_links(spans, entities)
        compliance = run_compliance(spans, entities)
        out.update({"spans": spans, "entities": entities, "links": links, "compliance": compliance})
        out["debug"]["used"] = "span_pipeline"
    except Exception as e:
        out["debug"]["fallback_error"] = str(e)
    return out
