import re
from datetime import datetime
from typing import Optional, Tuple

DATE_RX = re.compile(r"\b(\d{1,2})\.(\d{1,2})\.(\d{2,4})\b")


def normalize_date(value: str) -> Optional[str]:
    m = DATE_RX.search(value)
    if not m:
        return None
    d, mth, y = m.groups()
    y = int(y)
    if y < 100:
        y = 2000 + y if y < 50 else 1900 + y
    try:
        return datetime(int(y), int(mth), int(d)).strftime("%Y-%m-%d")
    except ValueError:
        return None


CUR_RX = re.compile(r"(?P<cur>€|EUR|EURO|USD|\$|GBP|£)\s*?")
NUM_RX = re.compile(r"(\d{1,3}(?:\.\d{3})*(?:,\d{2})|\d+(?:[.,]\d+)?)")


def normalize_money(text: str) -> Optional[Tuple[float, str]]:
    cur = None
    mcur = CUR_RX.search(text.upper())
    if mcur:
        c = (
            mcur.group(0)
            .strip()
            .upper()
            .replace("€", "EUR")
            .replace("$", "USD")
            .replace("EURO", "EUR")
        )
        cur = (
            "EUR"
            if "EUR" in c
            else ("USD" if "USD" in c else ("GBP" if "GBP" in c or "£" in text else None))
        )
    mnum = NUM_RX.search(text)
    if not mnum:
        return None
    raw = mnum.group(1)
    if "," in raw and "." in raw:
        raw = raw.replace(".", "").replace(",", ".")
    elif "," in raw and raw.count(",") == 1 and raw.split(",")[1].isdigit():
        raw = raw.replace(",", ".")
    try:
        val = float(raw)
    except:
        return None
    return val, (cur or "EUR")
