# core/dates.py (robust import)
try:
    from backend.extraction.extraction_readers import (  # Ã˜Â§Ã™â€žÃ™â€¦Ã˜Â³Ã˜Â§Ã˜Â± Ã˜Â§Ã™â€žÃ˜Â¬Ã˜Â¯Ã™Å Ã˜Â¯
        parse_date,
    )
except Exception:
    import datetime
    import re

    _DDMMYYYY = re.compile(r"(\\d{2})\\.(\\d{2})\\.(\\d{4})")
    _ISO = re.compile(r"(\\d{4})-(\\d{2})-(\\d{2})")

    def parse_date(txt: str):
        if not txt:
            return None
        s = str(txt).strip()
        m = _DDMMYYYY.search(s)
        if m:
            d, mth, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
            try:
                return datetime.date(y, mth, d).isoformat()
            except:
                return None
        m = _ISO.search(s)
        if m:
            y, mth, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
            try:
                return datetime.date(y, mth, d).isoformat()
            except:
                return None
        return None


__all__ = ["parse_date"]
