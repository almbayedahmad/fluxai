# core/norms.py
try:
    from backend.extraction.extraction_readers import _norm as norm
except Exception:

    def norm(s: str) -> str:
        import re

        s = (s or "").strip().lower()
        return re.sub(r"\s+", " ", s)


__all__ = ["norm"]
