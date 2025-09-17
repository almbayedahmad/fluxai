import os

import requests
import streamlit as st

API_URL = os.environ.get("API_URL") or "http://127.0.0.1:8020"
EXTRACT_ADV = "/v1/extract-docx-advanced"

st.set_page_config(page_title="Vertragsanalyse", page_icon="📄", layout="wide")

st.title("📄 Vertragsanalyse (FLUX)")
st.write(
    "Laden Sie eine **.docx**-Datei hoch und wählen Sie zwischen **Basis** und **Erweiterte Analyse**."
)

tab1, tab2 = st.tabs(["🧭 Basis", "🧪 Erweiterte Analyse (Spans & Entitäten)"])

with tab1:
    up = st.file_uploader("Datei auswählen (.docx)", type=["docx"], key="basic_upl")
    if up and st.button("Basis-Analyse starten", use_container_width=True):
        files = {
            "file": (
                up.name,
                up.getvalue(),
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            )
        }
        r = requests.post(API_URL + "/v1/extract-docx", files=files, timeout=60)
        if r.ok:
            res = r.json()
            st.success("Fertig!")
            st.json(res.get("fields", {}))
        else:
            st.error(f"Fehler: {r.status_code} {r.text}")

with tab2:
    up2 = st.file_uploader("Datei auswählen (.docx)", type=["docx"], key="adv_upl")
    if up2 and st.button("Erweiterte Analyse starten", use_container_width=True):
        files = {
            "file": (
                up2.name,
                up2.getvalue(),
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            )
        }
        r = requests.post(API_URL + EXTRACT_ADV, files=files, timeout=90)
        if not r.ok:
            st.error(f"Fehler: {r.status_code} {r.text}")
        else:
            data = r.json()
            st.success("Analyse abgeschlossen.")

            c1, c2 = st.columns([1, 1])
            with c1:
                st.subheader("📌 Felder (Key Facts)")
                st.json(data.get("fields", {}))

                st.subheader("✅ Compliance")
                comp = data.get("compliance", [])
                st.table(
                    [
                        {"Regel": c["key"], "OK": c["ok"], "Details": c.get("details", "")}
                        for c in comp
                    ]
                )

            with c2:
                st.subheader("🔎 Entitäten")
                ents = data.get("entities", [])
                st.table(
                    [{"Label": e["label"], "Wert": e["value"], "Spans": e["spans"]} for e in ents]
                )

                st.subheader("🔗 Links")
                links = data.get("links", [])
                st.table(
                    [{"Relation": l["rel"], "Quelle": l["src"], "Ziel": l["dst"]} for l in links]
                )

            st.subheader("🖍️ Spans (Kontext)")
            spans = data.get("spans", [])
            textctx = data.get("spans_text") or None
            # Optional: backend könnte text im selben Objekt liefern; hier zeigen wir snippet, falls mitgeliefert
            st.write("Gesamtzahl Spans:", len(spans))
            st.json(spans[:30])
