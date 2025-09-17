from typing import List

from backend.extraction.pipeline.pipeline_spans_post import (
    build_compliance,
    build_entities,
    build_links,
)
from backend.extraction.pipeline.pipeline_spans_reader import linearize
from backend.extraction.pipeline.pipeline_spans_types import ExtractItem, SpanResult


def run_span_pipeline(content) -> SpanResult:
    # IMPORTANT: import registry at call-time to avoid stale/empty capture
    from backend.extraction.extractors.spans import REGISTRY

    L = linearize(content)
    text = L["text"] or ""
    spans: List[ExtractItem] = []
    for mod in REGISTRY:
        try:
            spans.extend(mod.extract(text))
        except Exception:
            # Ã™â€žÃ˜Â§ Ã˜ÂªÃ™Æ’Ã˜Â³Ã˜Â± Ã˜Â§Ã™â€žÃ˜Â¨Ã˜Â§Ã™Å Ã˜Â¨Ã™â€žÃ˜Â§Ã™Å Ã™â€  Ã˜Â¨Ã˜Â³Ã˜Â¨Ã˜Â¨ Ã™Ë†Ã˜Â­Ã˜Â¯Ã˜Â© Ã™Ë†Ã˜Â§Ã˜Â­Ã˜Â¯Ã˜Â©
            pass
    ents = build_entities(spans)
    links = build_links(ents)
    comp = build_compliance(ents)
    return SpanResult(text=text, spans=spans, entities=ents, links=links, compliance=comp)
