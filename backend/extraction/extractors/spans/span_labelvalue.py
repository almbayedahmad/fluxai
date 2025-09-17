import re
from typing import List

from backend.extraction.pipeline.pipeline_spans_types import ExtractItem

LABELS = {
    r"Vertragsbeginn": "DATE",
    r"Vertragsende": "DATE",
    r"Kosten\s*\(p\.?A\.?\)": "MONEY",
    r"Kosten\s*\(p\.?M\.?\)": "MONEY",
    r"Zusatzkosten": "MONEY",
    r"Zahlungsweise": "ZAHLUNG",
    r"K[ÃƒÂ¼u]ndigungsfrist": "KUENDIGUNG",
    r"Vertragslaufzeit": "DURATION",
    r"Status": "STATUS",
    r"Vertragsnummer": "NUMBER",
    r"Leistungsumfang\s*\((jÃƒÂ¤hrlich|jaehrlich)\)": "SUBJECT",
    r"Pflichten des Kunden": "OBLIGATION",
    r"Haftung": "LIABILITY",
    r"Kontakt": "CONTACT",
    r"Vertragsgegenstand": "SUBJECT",
}


def _parse_eur(s: str):
    s = s.replace(".", "").replace(" ", "").replace(",", ".")
    try:
        return float(s)
    except:
        return None


_ddmmyyyy = re.compile(r"\b(\d{2})\.(\d{2})\.(\d{4})\b")


def _date_iso(s: str):
    m = _ddmmyyyy.search(s or "")
    if not m:
        return None
    import datetime as _dt

    try:
        return _dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()
    except:
        return None


def extract(text: str) -> List[ExtractItem]:
    out: List[ExtractItem] = []
    if not text:
        return out
    for lab_pat, kind in LABELS.items():
        rx = re.compile(rf"(?m)^(?:{lab_pat})\s*$\n^(.+?)\s*$", re.MULTILINE)
        for m in rx.finditer(text):
            val = m.group(1).strip()
            s, e = m.start(1), m.end(1)
            norm = val
            if kind == "MONEY":
                num = _parse_eur(val)
                if num is not None:
                    norm = num
            elif kind == "DATE":
                d = _date_iso(val)
                if d:
                    norm = d
            out.append(
                ExtractItem(
                    label=kind,
                    span_start=s,
                    span_end=e,
                    text_raw=val,
                    value_norm=norm,
                    extractor="labelvalue",
                    version="1.0",
                    confidence=0.95,
                )
            )
    return out
