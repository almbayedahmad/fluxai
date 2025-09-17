from __future__ import annotations

import re

# ----- Digit & whitespace normalization -----
_ARABIC_INDIC = str.maketrans(
    {
        "٠": "0",
        "١": "1",
        "٢": "2",
        "٣": "3",
        "٤": "4",
        "٥": "5",
        "٦": "6",
        "٧": "7",
        "٨": "8",
        "٩": "9",
        "۰": "0",
        "۱": "1",
        "۲": "2",
        "۳": "3",
        "۴": "4",
        "۵": "5",
        "۶": "6",
        "۷": "7",
        "۸": "8",
        "۹": "9",
    }
)


def normalize_digits(s: str) -> str:
    return s.translate(_ARABIC_INDIC)


# ----- German months -----
GER_MONTHS = {
    "januar": 1,
    "jan": 1,
    "februar": 2,
    "feb": 2,
    "märz": 3,
    "maerz": 3,
    "mrz": 3,
    "april": 4,
    "apr": 4,
    "mai": 5,
    "juni": 6,
    "jun": 6,
    "juli": 7,
    "jul": 7,
    "august": 8,
    "aug": 8,
    "september": 9,
    "sept": 9,
    "sep": 9,
    "oktober": 10,
    "okt": 10,
    "november": 11,
    "nov": 11,
    "dezember": 12,
    "dez": 12,
}

# ----- IBAN / BIC -----
_IBAN_RX = re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b", re.I)
_BIC_RX = re.compile(r"\b[A-Z]{4}[A-Z]{2}[A-Z0-9]{2}(?:[A-Z0-9]{3})?\b", re.I)


def iban_checksum_ok(iban: str) -> bool:
    s = re.sub(r"\s+", "", iban).upper()
    if not _IBAN_RX.fullmatch(s):
        return False
    s = s[4:] + s[:4]
    num = ""
    for ch in s:
        if ch.isdigit():
            num += ch
        else:
            num += str(ord(ch) - 55)
    rem = 0
    for i in range(0, len(num), 9):
        rem = int(str(rem) + num[i : i + 9]) % 97
    return rem == 1


def find_iban(text: str) -> list[dict]:
    out = []
    for m in _IBAN_RX.finditer(text):
        raw = m.group(0)
        if iban_checksum_ok(raw):
            out.append({"type": "IBAN", "value": raw, "text": raw})
    return out


def find_bic(text: str) -> list[dict]:
    return [
        {"type": "BIC", "value": m.group(0), "text": m.group(0)} for m in _BIC_RX.finditer(text)
    ]


# ----- VAT / Handelsregister -----
_VAT_RX = re.compile(r"\b(?:USt-?IdNr\.?|USt-?ID\.?|VAT)\s*[:#]??\s*(DE\s?\d{9})\b", re.I)
_HRB_RX = re.compile(r"\bHR[AB]\s?\d{1,6}\b", re.I)


def find_vat(text: str) -> list[dict]:
    out = []
    for m in _VAT_RX.finditer(text):
        raw = m.group(1).replace(" ", "")
        out.append({"type": "VAT", "value": raw, "text": m.group(0)})
    for m in re.finditer(r"\bDE\s?\d{9}\b", text):
        raw = m.group(0).replace(" ", "")
        out.append({"type": "VAT", "value": raw, "text": raw})
    return out


def find_hrb(text: str) -> list[dict]:
    return [
        {"type": "Handelsregister", "value": m.group(0).replace(" ", ""), "text": m.group(0)}
        for m in _HRB_RX.finditer(text)
    ]


# ----- Contacts -----
_EMAIL_RX = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PHONE_RX = re.compile(
    r"\b(?:\+?\d{1,3}[\s-]?)?(?:\(?0\)?[\s-]?)?\d{2,4}[\s-]?\d{3,4}[\s-]?\d{3,4}\b"
)


def find_emails(text: str) -> list[dict]:
    return [{"email": m.group(0)} for m in _EMAIL_RX.finditer(text)]


def find_phones(text: str) -> list[dict]:
    res = []
    for m in _PHONE_RX.finditer(text):
        s = m.group(0)
        digits = re.sub(r"\D", "", s)
        if len(digits) >= 7:
            res.append({"phone": s})
    return res


# ----- Addresses (heuristic) -----
_STREET_WORDS = r"(Straße|Str\.|Strasse|Weg|Platz|Allee|Ring|Gasse)"
_ADDR_RX = re.compile(
    rf"\b([A-ZÄÖÜ][\wÄÖÜäöüß\- ]+\s{_STREET_WORDS}\s?\d+[A-Za-z]?)\b[, \s]+(\d{{5}})\s+([A-ZÄÖÜ][\wÄÖÜäöüß\- ]+)",
    re.U,
)


def find_addresses(text: str) -> list[dict]:
    out = []
    for m in _ADDR_RX.finditer(text):
        out.append(
            {
                "street": m.group(1),
                "postal_code": m.group(2),
                "city": m.group(3),
                "text": m.group(0),
            }
        )
    return out
