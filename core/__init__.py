# core/__init__.py
from backend.extraction.extraction_readers import (
    DocxContent,
    parse_date,
    parse_eur,
    read_docx_bytes,
)

try:
    from backend.extraction.extraction_readers import _norm as norm
except Exception:

    def norm(s: str) -> str:
        import re

        s = (s or "").strip().lower()
        return re.sub(r"\s+", " ", s)


__all__ = ["norm", "parse_eur", "parse_date", "DocxContent", "read_docx_bytes"]
from . import dates, money, norms, types
