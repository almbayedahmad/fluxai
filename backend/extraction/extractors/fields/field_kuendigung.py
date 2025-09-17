import re

EXTRACTOR_NAME = "kuendigung_regex"


def extract(content):
    text = "\n".join(content.paragraphs)
    kv, prov = {}, {}
    m = re.search(
        r"(?:K[üu]ndigungsfrist|Frist)[^.\n]*?(?:von|:)?\s*([0-9]+(?:\s*(?:Wochen|Monate|Tage))[^.\n]*?(?:zum\s+(?:Monats|Quartals)ende)?)",
        text,
        flags=re.I,
    )
    if m:
        kv["Kündigungsfrist_raw"] = m.group(1).strip()
        prov["Kündigungsfrist_raw"] = EXTRACTOR_NAME
    return {"Kündigungsfrist_raw": kv.get("Kündigungsfrist_raw")}, {
        "Kündigungsfrist_raw": prov.get("Kündigungsfrist_raw")
    }
