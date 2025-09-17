import re
from typing import List

from backend.extraction.pipeline.pipeline_spans_types import ExtractItem

_PAT = re.compile(r'(Vertragsnummer[^:\n]*[:]\s*)([\w\-\/\.]+)')


def extract(text: str) -> List[ExtractItem]:
    out = []
    for m in _PAT.finditer(text):
        s = m.start(2)
        e = m.end(2)
        out.append(
            ExtractItem(
                label="NUMBER",
                span_start=s,
                span_end=e,
                text_raw=m.group(2).strip(),
                value_norm=m.group(2).strip(),
                extractor="nummern",
                version="1.0",
            )
        )
    return out
