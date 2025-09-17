# README â€” FLUXAI_V1/frontend/app.py

**Ø§Ù„Ù…Ø³Ø§Ø±:** `FLUXAI_V1/frontend/app.py`  
**Ø§Ù„Ù†ÙˆØ¹:** `.py`

## Ø§Ù„Ù‡Ø¯Ù Ø§Ù„Ø¹Ø§Ù…
Ù…Ù„Ù ÙˆØ§Ø¬Ù‡Ø© Ù…Ø³ØªØ®Ø¯Ù… Ù…Ø¨Ù†ÙŠ Ø¹Ù„Ù‰ Streamlit.

## Ù…Ù‚ØªØ·Ù Ù…Ù† Ø§Ù„ÙƒÙˆØ¯ (Ø£ÙˆÙ„ 120 Ø³Ø·Ø±Ù‹Ø§)
```python
ï»¿# -*- coding: utf-8 -*-
import streamlit as st
import requests
import pandas as pd
import io

st.set_page_config(page_title="Vertrags-Extraktion (Demo)", layout="wide")
st.title("Vertrags-Extraktion â€“ Dateien (.docx / .txt)")
st.caption("Nur lokale Demo â€“ deutsche OberflÃ¤che.")

api_base = st.sidebar.text_input("API-Basis-URL", "http://127.0.0.1:8020")
uploaded = st.file_uploader("Datei hochladen (.docx oder .txt)", type=["docx","txt"])

def show_tables(tables: dict):
    for name, rows in tables.items():
        st.subheader(name)
        if isinstance(rows, list) and rows:
            df = pd.DataFrame(rows)
            st.dataframe(df, use_container_width=True, hide_index=True)
        elif isinstance(rows, dict):
            st.json(rows)
        else:
            st.write("â€”")

if uploaded is not None:
    with st.spinner("Extrahiere..."):
        files = {"file": (uploaded.name, uploaded.getvalue(), uploaded.type or "application/octet-stream")}
        try:
            resp = requests.post(f"{api_base}/v1/extract-file", files=files, timeout=60)
        except Exception as e:
            st.error(f"Fehler beim Aufruf der API: {e}")
        else:
            if resp.status_code != 200:
                st.error(f"Fehler {resp.status_code}: {resp.text}")
            else:
                data = resp.json()
                show_tables(data.get("tables", {}))
```
