import importlib
import json
import os
import sys

sys.path.insert(0, r'C:\Users\almba\OneDrive\Desktop\FLUXAI_V2')

from backend.extraction.extraction_readers import DocxContent, read_docx_bytes
from backend.extraction.extraction_runner import _discover

doc_path = r'C:\Users\almba\OneDrive\Desktop\FLUXAI_V2\docx.docx'
if os.path.exists(doc_path):
    with open(doc_path, 'rb') as f:
        content = read_docx_bytes(f.read())
else:
    # Ã˜Â¹Ã™Å Ã™â€˜Ã™â€ Ã˜Â© Ã˜Â§Ã™ÂÃ˜ÂªÃ˜Â±Ã˜Â§Ã˜Â¶Ã™Å Ã˜Â© Ã™â€žÃ™Ë† Ã™â€¦Ã˜Â§ Ã™â€žÃ™â€šÃ™Å Ã™â€˜Ã™â€ Ã˜Â§ Ã˜Â§Ã™â€žÃ™â€¦Ã™â€žÃ™Â
    paras = [
        "Zwischen",
        "Krankenhaus Nordwest GmbH",
        "und",
        "Supplier GmbH",
        "Ã‚Â§ 1 Vertragsgegenstand",
        "Wartung von Defibrillatoren",
        "VergÃƒÂ¼tung betrÃƒÂ¤gt 12.000,00 Ã¢â€šÂ¬ pro Jahr",
        "Der Vertrag beginnt am 01.01.2024 und endet am 31.12.2024.",
        "KÃƒÂ¼ndigungsfrist: 3 Monate zum Monatsende",
        "Zahlungsweise: monatlich",
        "Status: aktiv",
        "Vertragsnummer: 123-ABC-2024",
    ]
    content = DocxContent(paragraphs=paras, tables=[[["Vertragsnummer", "123-ABC-2024"]]])

names = _discover()
rows = []


def flat_keys(d, prefix=""):
    ks = []
    if isinstance(d, dict):
        for k, v in d.items():
            fp = f"{prefix}{k}" if not prefix else f"{prefix}.{k}"
            ks.append(fp)
            ks += flat_keys(v, fp)
    return ks


for name in names:
    item = {"name": name, "imported": False, "ran": False, "error": "", "keys": []}
    try:
        mod = importlib.import_module(f"backend.extraction.extractors.fields.{name}")
        item["imported"] = True
        if hasattr(mod, "extract"):
            try:
                out = mod.extract(content)
                item["ran"] = True
                data = out[0] if (isinstance(out, tuple) and len(out) == 2) else out
                item["keys"] = sorted(set(flat_keys(data)))[:10]
            except Exception as e:
                item["error"] = f"extract() error: {e}"
        else:
            item["error"] = "missing extract()"
    except Exception as e:
        item["error"] = f"import error: {e}"
    rows.append(item)

report = {"discover_order": names, "rows": rows}
print(json.dumps(report, ensure_ascii=False))
open(
    r'C:\Users\almba\OneDrive\Desktop\FLUXAI_V2\\artifacts\\smoke\\extractors_report.json',
    'w',
    encoding='utf-8',
).write(json.dumps(report, ensure_ascii=False, indent=2))
