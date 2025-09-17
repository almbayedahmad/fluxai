import re
from typing import List

from backend.extraction.pipeline.pipeline_spans_types import ExtractItem

_PAT = re.compile(r'Ã‚Â§\s*1\s*Vertragsgegenstand(.*?)(?:\nÃ‚Â§|\Z)', re.S)


def extract(text: str) -> List[ExtractItem]:
    out = []
    m = _PAT.search(text)
    if m:
        body = m.group(1).strip()
        first_line = next((ln.strip() for ln in body.splitlines() if ln.strip()), "")
        s = m.start(1)
        e = m.end(1)
        out.append(
            ExtractItem(
                label="SUBJECT",
                span_start=s,
                span_end=e,
                text_raw=body,
                value_norm=first_line,
                extractor="subject",
                version="1.0",
            )
        )
    return out
