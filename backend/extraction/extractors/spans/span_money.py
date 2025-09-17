import re
from typing import List

from backend.extraction.pipeline.pipeline_spans_types import ExtractItem

# Ã™â€žÃ˜Â§ Ã˜ÂªÃ˜Â³Ã˜ÂªÃ˜Â®Ã˜Â¯Ã™â€¦ \b Ã˜Â­Ã˜ÂªÃ™â€° Ã™â€¦Ã˜Â§ Ã˜ÂªÃ™ÂÃ™â€šÃ˜Â¯ Ã˜Â­Ã˜Â§Ã™â€žÃ˜Â§Ã˜Âª Ã™â€šÃ˜Â¨Ã™â€ž/Ã˜Â¨Ã˜Â¹Ã˜Â¯ Ã˜Â±Ã™â€¦Ã˜Â² Ã¢â€šÂ¬ Ã˜Â£Ã™Ë† Ã˜Â¹Ã™â€ Ã˜Â¯ Ã™Æ’Ã˜Â³Ã™Ë†Ã˜Â± Ã˜Â§Ã™â€žÃ˜Â£Ã˜Â³Ã˜Â·Ã˜Â±
_EUR = re.compile(r'(-?\d{1,3}(?:[.\s]\d{3})*(?:,\d{2})?)\s*(?:Ã¢â€šÂ¬|eur)', re.I)


def _parse_eur(s: str):
    s = s.replace(".", "").replace(" ", "").replace(",", ".")
    try:
        return float(s)
    except:
        return None


def extract(text: str) -> List[ExtractItem]:
    out = []
    if not text:
        return out
    for m in _EUR.finditer(text):
        val = _parse_eur(m.group(1))
        out.append(
            ExtractItem(
                label="MONEY",
                span_start=m.start(),
                span_end=m.end(),
                text_raw=m.group(0),
                value_norm=val,
                extractor="money",
                version="1.0",
            )
        )
    return out
