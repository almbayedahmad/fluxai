import re
from typing import List

from backend.extraction.pipeline.pipeline_spans_types import ExtractItem

_PAT = re.compile(r'\bZwischen\b(.{0,120}?)\bund\b(.{0,120}?)\b', re.S | re.I)


def extract(text: str) -> List[ExtractItem]:
    out = []
    m = _PAT.search(text)
    if m:
        a = m.group(1).strip().splitlines()[0].strip()
        b = m.group(2).strip().splitlines()[0].strip()
        s = m.start(1)
        e = m.end(2)
        out.append(
            ExtractItem(
                label="PARTIES",
                span_start=s,
                span_end=e,
                text_raw=text[s:e],
                value_norm={"A": a, "B": b},
                extractor="parties",
                version="1.0",
            )
        )
    return out
