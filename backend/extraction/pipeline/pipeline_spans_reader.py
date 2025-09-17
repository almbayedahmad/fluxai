from typing import Any, Dict, List

from backend.extraction.extraction_readers import DocxContent


def linearize(content: DocxContent) -> Dict[str, Any]:
    # Ã™â€ Ã˜Â¨Ã™â€ Ã™Å  Ã™â€ Ã˜ÂµÃ˜Â§Ã™â€¹ Ã˜Â®Ã˜Â·Ã™Å Ã˜Â§Ã™â€¹ Ã™Ë†Ã˜Â§Ã˜Â­Ã˜Â¯Ã˜Â§Ã™â€¹ + Ã™ÂÃ™Ë†Ã˜Â§Ã˜ÂµÃ™â€ž Ã˜Â¨Ã™Å Ã™â€  Ã˜Â§Ã™â€žÃ™ÂÃ™â€šÃ˜Â±Ã˜Â§Ã˜Âª Ã™Ë†Ã˜Â§Ã™â€žÃ˜Â®Ã™â€žÃ˜Â§Ã™Å Ã˜Â§
    parts: List[str] = []
    blocks: List[Dict[str, Any]] = []
    cursor = 0

    # Ã™ÂÃ™â€šÃ˜Â±Ã˜Â§Ã˜Âª
    for i, p in enumerate(content.paragraphs):
        s = p.strip()
        if not s:
            continue
        parts.append(s)
        start = cursor
        cursor += len(s) + 1
        blocks.append({"type": "para", "idx": i, "start": start, "end": start + len(s)})

    # Ã˜Â¬Ã˜Â¯Ã˜Â§Ã™Ë†Ã™â€ž (Ã™Æ’Ã™â€ž Ã˜Â®Ã™â€žÃ™Å Ã˜Â© Ã™Æ’Ã˜Â³Ã˜Â·Ã˜Â±)
    for ti, table in enumerate(content.tables):
        for ri, row in enumerate(table):
            for ci, cell in enumerate(row):
                s = (cell or "").strip()
                if not s:
                    continue
                parts.append(s)
                start = cursor
                cursor += len(s) + 1
                blocks.append(
                    {
                        "type": "cell",
                        "t": ti,
                        "r": ri,
                        "c": ci,
                        "start": start,
                        "end": start + len(s),
                    }
                )

    text = ("\n".join(parts)) if parts else ""
    return {"text": text, "blocks": blocks}


def snippet(text: str, start: int, end: int, pad: int = 35) -> str:
    a = max(0, start - pad)
    b = min(len(text), end + pad)
    return text[a:b].replace("\n", " ")
