from .common import key_from_label, parse_date, parse_eur

EXTRACTOR_NAME = "table_kv"


def extract(content):
    kv = {}
    prov = {}
    for tbl in content.tables:
        for row in tbl:
            if len(row) < 2:
                continue
            label = row[0]
            value = " | ".join(row[1:])
            canon = key_from_label(label)
            if canon and value and value.strip() and canon not in kv:
                kv[canon] = value.strip()
                prov[canon] = EXTRACTOR_NAME
    out = {
        "Vertragsnummer": kv.get("Vertragsnummer"),
        "Vertragspartner": kv.get("Vertragspartner"),
        "Vertragsgegenstand": kv.get("Vertragsgegenstand"),
        "Vertragsbeginn": (
            parse_date(kv.get("Vertragsbeginn", "")) if kv.get("Vertragsbeginn") else None
        ),
        "Vertragsende": parse_date(kv.get("Vertragsende", "")) if kv.get("Vertragsende") else None,
        "Kündigungsfrist_raw": kv.get("Kündigungsfrist"),
        "Verlängerung_raw": kv.get("Verlängerung"),
        "Vertragslaufzeit": kv.get("Vertragslaufzeit"),
        "Kosten": {
            "pa_eur": parse_eur(kv.get("Kosten_pa", "")) if kv.get("Kosten_pa") else None,
            "pm_eur": parse_eur(kv.get("Kosten_pm", "")) if kv.get("Kosten_pm") else None,
            "zusatz_eur": parse_eur(kv.get("Zusatzkosten", "")) if kv.get("Zusatzkosten") else None,
            "zahlungsweise": kv.get("Zahlungsweise"),
        },
        "Leistungsumfang (jährlich)": kv.get("Leistungsumfang"),
        "Pflichten des Kunden": kv.get("Pflichten_des_Kunden"),
        "Haftung": kv.get("Haftung"),
        "Kontakt": kv.get("Kontakt"),
        "Status": kv.get("Status"),
    }
    return out, prov
