import datetime
import re


def norm(s: str) -> str:
    if not s:
        return ""
    s = s.strip()
    rep = str.maketrans(
        {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "ae", "Ö": "oe", "Ü": "ue", "ß": "ss"}
    )
    s = s.translate(rep).lower()
    s = re.sub(r"\s+", " ", s)
    return s


def unify_seps(s: str) -> str:
    return (
        s.replace("–", ":")
        .replace("—", ":")
        .replace(" − ", ": ")
        .replace(" - ", ": ")
        .replace("‐", ":")
    )


EUR_PAT = re.compile(r"(-?\d{1,3}(?:[.\s]\d{3})*(?:,\d{2})?)\s*(?:€|eur)", re.I)


def parse_eur(txt: str):
    if not txt:
        return None
    m = EUR_PAT.search(txt)
    if not m:
        return None
    v = m.group(1).replace(".", "").replace(" ", "").replace(",", ".")
    try:
        return float(v)
    except:
        return None


DATE_DDMMYYYY = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})")
DATE_ISO = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


def _to_iso(d: int, m: int, y: int):
    try:
        return datetime.date(y, m, d).isoformat()
    except:
        return None


def parse_date(txt: str):
    if not txt:
        return None
    s = txt.strip()
    m = DATE_DDMMYYYY.search(s)
    if m:
        return _to_iso(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = DATE_ISO.search(s)
    if m:
        return _to_iso(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    return None


KEYS = {
    "vertragsnummer": "Vertragsnummer",
    "vertragspartner": "Vertragspartner",
    "vertragsgegenstand": "Vertragsgegenstand",
    "vertragsbeginn": "Vertragsbeginn",
    "beginn": "Vertragsbeginn",
    "start": "Vertragsbeginn",
    "vertragsende": "Vertragsende",
    "ende": "Vertragsende",
    "kuendigungsfrist": "Kündigungsfrist",
    "kundigungsfrist": "Kündigungsfrist",
    "kündigungsfrist": "Kündigungsfrist",
    "verlaengerung": "Verlängerung",
    "verlangerung": "Verlängerung",
    "verlängerung": "Verlängerung",
    "vertragslaufzeit": "Vertragslaufzeit",
    "laufzeit": "Vertragslaufzeit",
    "kosten (p.a.)": "Kosten_pa",
    "kosten p.a.": "Kosten_pa",
    "pro jahr": "Kosten_pa",
    "jährlich": "Kosten_pa",
    "jaehrlich": "Kosten_pa",
    "kosten (p.m.)": "Kosten_pm",
    "kosten p.m.": "Kosten_pm",
    "pro monat": "Kosten_pm",
    "monatlich": "Kosten_pm",
    "zusatzkosten": "Zusatzkosten",
    "zahlungsweise": "Zahlungsweise",
    "leistungsumfang (jaehrlich)": "Leistungsumfang",
    "leistungsumfang (jährlich)": "Leistungsumfang",
    "pflichten des kunden": "Pflichten_des_Kunden",
    "haftung": "Haftung",
    "kontakt": "Kontakt",
    "status": "Status",
    "auftraggeber": "Vertragspartner",
    "auftragnehmer": "Vertragspartner",
    "kunde": "Vertragspartner",
    "dienstleister": "Vertragspartner",
}
COST_PAT = {
    re.compile(r"^kosten\s*\(p\.?a\.?\)$"): "Kosten_pa",
    re.compile(r"^kosten\s*\(p\.?m\.?\)$"): "Kosten_pm",
}


def key_from_label(raw: str):
    n = norm(raw)
    if not n:
        return None
    if n in KEYS:
        return KEYS[n]
    for pat, canon in COST_PAT.items():
        if pat.match(n):
            return canon
    return None
