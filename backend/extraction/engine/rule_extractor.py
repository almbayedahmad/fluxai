from __future__ import annotations

import re
from datetime import date

from .extras import (
    GER_MONTHS,
    find_addresses,
    find_bic,
    find_emails,
    find_hrb,
    find_iban,
    find_phones,
    find_vat,
    normalize_digits,
)


def _parse_amounts(text: str) -> list[dict]:
    t = normalize_digits(text)
    out: list[dict] = []
    for m in re.finditer(
        r'(?P<full>(?P<num>\d{1,3}(?:[\. \s]\d{3})*(?:,\d{1,2})?|\d+,\d{1,2})\s*(?:€|EUR))',
        t,
        flags=re.I,
    ):
        raw = m.group("num").replace(" ", "").replace(".", "").replace(",", ".")
        try:
            val = float(raw)
        except ValueError:
            continue
        out.append({"value": round(val, 2), "currency": "EUR", "text": m.group("full")})
    for m in re.finditer(
        r'(?P<full>(?:USD|\$)\s*(?P<num>\d{1,3}(?:,\d{3})*(?:\.\d{1,2})?|\d+(?:\.\d{1,2})?))',
        t,
        flags=re.I,
    ):
        raw = m.group("num").replace(",", "")
        try:
            val = float(raw)
        except ValueError:
            continue
        out.append({"value": round(val, 2), "currency": "USD", "text": m.group("full")})
    for m in re.finditer(
        r'(?P<full>(?:CHF)\s*(?P<num>\d{1,3}(?:[\' \s]\d{3})*(?:\.\d{1,2})?|\d+(?:\.\d{1,2})?))',
        t,
        flags=re.I,
    ):
        raw = m.group("num").replace("'", "").replace(" ", "")
        try:
            val = float(raw)
        except ValueError:
            continue
        out.append({"value": round(val, 2), "currency": "CHF", "text": m.group("full")})
    for m in re.finditer(
        r'(?P<full>(?:GBP|£)\s*(?P<num>\d{1,3}(?:,\d{3})*(?:\.\d{1,2})?|\d+(?:\.\d{1,2})?))',
        t,
        flags=re.I,
    ):
        raw = m.group("num").replace(",", "")
        try:
            val = float(raw)
        except ValueError:
            continue
        out.append({"value": round(val, 2), "currency": "GBP", "text": m.group("full")})
    for m in re.finditer(r'(?P<full>\b\d{1,2}(?:[\.,]\d{1,2})?\s*%\b)', t):
        out.append({"value": None, "currency": "%", "text": m.group("full")})
    return out


def _to_iso(y: int, m: int, d: int) -> str:
    return date(y, m, d).isoformat()


def _parse_dates(text: str) -> list[dict]:
    t = normalize_digits(text)
    out: list[dict] = []
    for m in re.finditer(r'\b(?P<d>\d{1,2})\.(?P<m>\d{1,2})\.(?P<y>\d{2,4})\b', t):
        d = int(m.group("d"))
        mo = int(m.group("m"))
        y = int(m.group("y"))
        if y < 100:
            y += 2000 if y < 50 else 1900
        out.append({"iso": _to_iso(y, mo, d), "text": m.group(0)})
    for m in re.finditer(r'\b(?P<m>\d{1,2})/(?P<d>\d{1,2})/(?P<y>\d{2,4})\b', t):
        d = int(m.group("d"))
        mo = int(m.group("m"))
        y = int(m.group("y"))
        if y < 100:
            y += 2000 if y < 50 else 1900
        out.append({"iso": _to_iso(y, mo, d), "text": m.group(0)})
    month_words = "|".join(sorted(set(GER_MONTHS.keys()), key=len, reverse=True))
    rx = re.compile(
        rf'\b(?P<d>\d{{1,2}})[\.\s]*?(?P<m>{month_words})\.?\s*(?P<y>\d{{2,4}})\b', re.I | re.U
    )
    for m in rx.finditer(t):
        d = int(m.group("d"))
        key = m.group("m").lower().replace("ä", "a").replace("ö", "o").replace("ü", "u")
        mo = GER_MONTHS.get(key)
        y = int(m.group("y"))
        if y < 100:
            y += 2000 if y < 50 else 1900
        if mo:
            out.append({"iso": _to_iso(y, mo, d), "text": m.group(0)})
    return out


def _parse_parties(text: str) -> list[dict]:
    parties: list[dict] = []
    m = re.search(
        r'zwischen\s+([^\(\)\,]+?)\s*\(([^)]+)\)\s*und\s*([^\(\)\,]+?)\s*\(([^)]+)\)',
        text,
        flags=re.I,
    )
    if m:
        n1, r1, n2, r2 = (
            m.group(1).strip(),
            m.group(2).strip(),
            m.group(3).strip(),
            m.group(4).strip(),
        )
        parties.append({"name": n1, "role": r1, "text": m.group(0)})
        parties.append({"name": n2, "role": r2, "text": m.group(0)})
        return parties
    rx_roles = re.compile(
        r'\b(Käufer|Verkäufer|Mieter|Vermieter|Dienstleister|Auftraggeber|Auftragnehmer)\s*:\s*([A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-\. ]+)',
        re.U,
    )
    found = rx_roles.findall(text)
    if found:
        for role, name in found:
            parties.append({"name": name.strip(), "role": role, "text": f"{role}: {name}"})
        return parties
    for nm, rl in re.findall(r'([A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-\. ]+?)\s*\(([^)]+)\)', text):
        parties.append({"name": nm.strip(), "role": rl.strip(), "text": f"{nm} ({rl})"})
    return parties


def _parse_terms(text: str) -> list[dict]:
    t = normalize_digits(text.lower())
    out: list[dict] = []
    for m in re.finditer(r'(zahlungsziel|zahlbar\s+innerhalb\s+von)\s+(?P<n>\d{1,3})\s+tagen', t):
        out.append({"type": "payment_term_days", "value": int(m.group("n")), "text": m.group(0)})
    for m in re.finditer(r'fällig\s+am\s+(?P<d>\d{1,2}\.\d{1,2}\.\d{2,4})', t):
        out.append({"type": "due_date", "value": m.group("d"), "text": m.group(0)})
    for m in re.finditer(r'kündigungsfrist\s+(?P<n>\d{1,3})\s+(tage|monate|monat)', t):
        out.append(
            {"type": "notice_period", "value": m.group("n") + " " + m.group(2), "text": m.group(0)}
        )
    return out


def _parse_ids_contacts_addresses(text: str) -> dict[str, list[dict]]:
    t = normalize_digits(text)
    ids = find_iban(t) + find_bic(t) + find_vat(t) + find_hrb(t)
    emails = find_emails(t)
    phones = find_phones(t)
    addrs = find_addresses(t)
    return {"IDs": ids, "Emails": emails, "Phones": phones, "Addresses": addrs}


def extract_rules(text: str) -> dict:
    tables: dict[str, list[dict]] = {"Parties": [], "Amounts": [], "Dates": []}
    if text:
        tables["Parties"] = _parse_parties(text)
        tables["Amounts"] = _parse_amounts(text)
        tables["Dates"] = _parse_dates(text)
        extra = _parse_ids_contacts_addresses(text)
        tables.update(extra)
        terms = _parse_terms(text)
        if terms:
            tables["Terms"] = terms
    return {"tables": tables, "entities": [], "spans": [], "links": [], "keyfacts": {}}
