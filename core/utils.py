import datetime
import re
from typing import List, Optional


def collapse_whitespace(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def norm(s: str) -> str:
    if not s:
        return ""
    s = collapse_whitespace(s)
    table = str.maketrans(
        {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "ae", "Ö": "oe", "Ü": "ue", "ß": "ss"}
    )
    return s.translate(table).lower()


_MONEY = re.compile(r"(-?\d{1,3}(?:[.\s]\d{3})*(?:,\d{2})?)\s*(?:€|eur)", re.I)


def parse_eur(txt: str) -> Optional[float]:
    if not txt:
        return None
    m = _MONEY.search(txt)
    if not m:
        return None
    v = m.group(1).replace(".", "").replace(" ", "").replace(",", ".")
    try:
        return float(v)
    except:
        return None


_DATE_DMY = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})")
_DATE_ISO = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


def _to_iso(d: int, m: int, y: int) -> Optional[str]:
    try:
        return datetime.date(y, m, d).isoformat()
    except:
        return None


def parse_date(txt: str) -> Optional[str]:
    if not txt:
        return None
    s = txt.strip()
    m = _DATE_DMY.search(s)
    if m:
        return _to_iso(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = _DATE_ISO.search(s)
    if m:
        return _to_iso(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    return None


def parse_date_range(txt: str):
    # يرجّع (begin,end) لو أمكن
    if not txt:
        return (None, None)
    import re as _re

    s = collapse_whitespace(txt)
    m = _re.search(
        r"(?:(?:tritt|beginnt)\s+am|ab)\s+(\d{2}\.\d{2}\.\d{4}).*?endet\s+am\s+(\d{2}\.\d{2}\.\d{4})",
        s,
        flags=_re.I,
    )
    if m:
        from_date = parse_date(m.group(1))
        to_date = parse_date(m.group(2))
        return (from_date, to_date)
    return (None, None)


def parse_money_tokens(txt: str):
    # يرجّع أول قيمة فلوس مع العملة لو لقاها
    v = parse_eur(txt)
    return (v, "EUR") if v is not None else (None, None)


def find_parties(lines: List[str]):
    # يلقط أول اسمين بعد "Zwischen" و "und"
    try:
        idx_between = next(i for i, l in enumerate(lines) if norm(l).startswith("zwischen"))
        idx_und = next(
            i
            for i, l in enumerate(lines[idx_between + 1 :], start=idx_between + 1)
            if norm(l) == "und"
        )

        def _next_nonempty(from_i, to_i):
            for j in range(from_i, to_i):
                if lines[j].strip():
                    return lines[j].strip()
            return ""

        a = _next_nonempty(idx_between + 1, idx_und)
        b = _next_nonempty(idx_und + 1, min(idx_und + 7, len(lines)))
        return a, b
    except StopIteration:
        return ("", "")


def safe_get(d: dict, *keys, default=None):
    cur = d
    for k in keys:
        if not isinstance(cur, dict) or (k not in cur):
            return default
        cur = cur[k]
    return cur
