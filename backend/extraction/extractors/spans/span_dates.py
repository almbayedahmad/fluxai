import re
from typing import List

from backend.extraction.pipeline.pipeline_spans_types import ExtractItem

_DDMMYYYY = re.compile(r'\b(\d{2})\.(\d{2})\.(\d{4})\b')


def _to_iso(d, m, y):
    try:
        d = int(d)
        m = int(m)
        y = int(y)
        import datetime as _dt

        return _dt.date(y, m, d).isoformat()
    except Exception:
        return None


def extract(text: str) -> List[ExtractItem]:
    out = []
    for m in _DDMMYYYY.finditer(text):
        iso = _to_iso(m.group(1), m.group(2), m.group(3))
        out.append(
            ExtractItem(
                label="DATE",
                span_start=m.start(),
                span_end=m.end(),
                text_raw=m.group(0),
                value_norm=iso,
                extractor="dates",
                version="1.0",
            )
        )
    return out
