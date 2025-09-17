from docx import Document

doc = Document()
doc.add_heading('Wartungsvertrag', 0)
t = doc.add_table(rows=0, cols=2)
rows = [
    ("Vertragsnummer", "123-ABC-2024"),
    ("Vertragspartner", "Krankenhaus Nordwest GmbH"),
    ("Vertragsgegenstand", "Wartung von Defibrillatoren"),
    ("Vertragsbeginn", "01.01.2024"),
    ("Vertragsende", "31.12.2024"),
    ("Kündigungsfrist", "3 Monate zum Monatsende"),
    ("Verlängerung", "automatisch um 12 Monate"),
    ("Vertragslaufzeit", "12 Monate"),
    ("Kosten (p.A.)", "12.000,00 €"),
    ("Kosten (p.M.)", "1.000,00 €"),
    ("Zusatzkosten", "0,00 €"),
    ("Zahlungsweise", "monatlich"),
    ("Leistungsumfang (jährlich)", "Jährliche Wartung und Funktionsprüfung"),
    ("Pflichten des Kunden", "Zugang zu den Geräten sicherstellen"),
    ("Haftung", "Nach AGB des Dienstleisters"),
    ("Kontakt", "Max Mustermann, 069/123456"),
    ("Status", "aktiv"),
]
for k, v in rows:
    r = t.add_row().cells
    r[0].text = k
    r[1].text = v
doc.save(r'.\samples\demo_vertrag.docx')
print("created: samples\\demo_vertrag.docx")
