from __future__ import annotations

from dataclasses import asdict
from typing import Any, Dict, List

from backend.extraction.pipeline.pipeline_spans import run_span_pipeline
from backend.services.docx_reader import read_docx_bytes


class _LinearizePayload:
    __slots__ = ("paragraphs", "tables")

    def __init__(self, paragraphs: List[str], tables: List[List[List[str]]]):
        self.paragraphs = paragraphs
        self.tables = tables


def _build_payload(*, docx_bytes: bytes | None, text: str | None) -> _LinearizePayload:
    content = text or ""
    if docx_bytes:
        try:
            content = read_docx_bytes(docx_bytes) or content
        except Exception:
            pass
    paragraphs = [line.strip() for line in (content or "").splitlines() if line.strip()]
    return _LinearizePayload(paragraphs=paragraphs, tables=[])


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
        payload = _build_payload(docx_bytes=docx_bytes, text=text)
        result = run_span_pipeline(payload)
        out.update(
            {
                "spans": [asdict(item) for item in result.spans],
                "entities": [asdict(item) for item in result.entities],
                "links": [asdict(item) for item in result.links],
                "compliance": [asdict(item) for item in result.compliance],
            }
        )
        if docx_bytes and not text:
            out["debug"]["linearized"] = True
        out["debug"]["used"] = "pipeline_spans"
    except Exception as exc:
        out["debug"]["fallback_error"] = str(exc)
    return out
