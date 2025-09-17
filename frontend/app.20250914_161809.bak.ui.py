import json
import os
import time

import requests
import streamlit as st

st.set_page_config(
    page_title="FLUXAI — Vertrags-Extraktion (v2.1.1 UI)",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ----- leichtes CSS -----
def inject_css():
    st.markdown(
        """
    <style>
    .metric-card {padding:1rem;border:1px solid rgba(0,0,0,0.08);border-radius:16px;box-shadow:0 2px 8px rgba(0,0,0,0.06);background:#fff;}
    .metric-title {font-size:0.85rem;opacity:0.8;margin-bottom:0.25rem;}
    .metric-value {font-size:1.2rem;font-weight:700;margin-bottom:0.25rem;}
    </style>
    """,
        unsafe_allow_html=True,
    )


inject_css()


# ----- API URL-Quelle -----
def get_default_api_url():
    api = st.secrets.get("API_URL", None) if hasattr(st, "secrets") else None
    if not api:
        api = os.environ.get("API_URL", None)
    if not api:
        api = "http://127.0.0.1:8020"
    return api


if "api_url" not in st.session_state:
    st.session_state.api_url = get_default_api_url()
if "history" not in st.session_state:
    st.session_state.history = []
if "client" not in st.session_state:
    st.session_state.client = requests.Session()


def health_check(url: str, timeout=5):
    try:
        r = st.session_state.client.get(url.rstrip("/") + "/healthz", timeout=timeout)
        ok = r.ok and "ok" in (r.text or "").lower()
        return ok, (r.text.strip() if r.text else "ok")
    except Exception as e:
        return False, f"{type(e).__name__}: {e}"


def post_extract(url: str, *, text: str = None, file=None, timeout=60):
    endpoint = url.rstrip("/") + "/v1/extract"
    if text is not None:
        return st.session_state.client.post(endpoint, data={"text": text}, timeout=timeout)
    elif file is not None:
        files = {
            "file": (
                file.name,
                file.getvalue(),
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            )
        }
        return st.session_state.client.post(endpoint, files=files, timeout=timeout)
    else:
        raise ValueError("Es muss entweder 'text' oder 'file' übergeben werden.")


# ----- Sidebar -----
with st.sidebar:
    st.subheader("Einstellungen")
    api_input = st.text_input(
        "API URL", value=st.session_state.api_url, placeholder="http://127.0.0.1:8020"
    )
    col_a, col_b = st.columns([1, 1])
    with col_a:
        if st.button("Speichern"):
            st.session_state.api_url = api_input.strip()
            st.toast("API-URL gespeichert.")
    with col_b:
        if st.button("Verbindung testen"):
            ok, msg = health_check(st.session_state.api_url)
            if ok:
                st.success(f"Dienst erreichbar ✅ — {msg}")
            else:
                st.error(f"Dienst nicht erreichbar ❌ — {msg}")
    st.caption(
        "Tipp: API_URL kann auch über secrets.toml oder eine Umgebungsvariable gesetzt werden."
    )

st.title("📄 FLUXAI — Vertrags-Extraktion (erneuert v2.1.1)")

# ----- Tabs -----
tab_upload, tab_text, tab_history = st.tabs(["DOCX hochladen", "Text einfügen", "Verlauf"])

# ===== DOCX hochladen =====
with tab_upload:
    st.write(
        "Bitte laden Sie einen Vertrag als **.docx** hoch; die Felder werden automatisch analysiert."
    )
    docx_file = st.file_uploader(
        "DOCX-Datei", type=["docx"], accept_multiple_files=False, key="docx_uploader"
    )
    max_mb = 10
    st.caption(f"Empfohlene Maximalgröße: {max_mb} MB")
    submit1 = st.button(
        "Datei zur Analyse senden",
        type="primary",
        use_container_width=True,
        disabled=(docx_file is None),
    )

    if submit1 and docx_file is not None:
        if docx_file.size > max_mb * 1024 * 1024:
            st.error("Datei ist zu groß. Bitte kleinere Datei wählen.")
        else:
            with st.spinner("Analysiere …"):
                try:
                    t0 = time.time()
                    resp = post_extract(st.session_state.api_url, file=docx_file)
                    dt = time.time() - t0
                    if resp.ok:
                        data = resp.json()
                        st.session_state.history.insert(
                            0,
                            {
                                "ts": time.time(),
                                "mode": "file",
                                "input": docx_file.name,
                                "response": data,
                            },
                        )
                        st.success(f"Extraktion in {dt:.2f} s abgeschlossen.")

                        def render_result(payload):
                            ok = payload.get("ok", False)
                            mode = payload.get("mode", "-")
                            domain = payload.get("domain", "-")
                            fields = payload.get("fields", {})
                            provenance = payload.get("provenance", {})
                            c1, c2, c3 = st.columns(3)
                            with c1:
                                st.markdown(
                                    f'<div class="metric-card"><div class="metric-title">Status</div><div class="metric-value">{"✅ Erfolgreich" if ok else "❌ Fehlgeschlagen"}</div></div>',
                                    unsafe_allow_html=True,
                                )
                            with c2:
                                st.markdown(
                                    f'<div class="metric-card"><div class="metric-title">Modus</div><div class="metric-value">{mode}</div></div>',
                                    unsafe_allow_html=True,
                                )
                            with c3:
                                st.markdown(
                                    f'<div class="metric-card"><div class="metric-title">Bereich</div><div class="metric-value">{domain}</div></div>',
                                    unsafe_allow_html=True,
                                )
                            st.markdown("### Extrahierte Felder")
                            if fields:
                                st.json(fields, expanded=False)
                            else:
                                st.info("Keine Felder.")
                            with st.expander("Provenienz (Quelle je Feld)"):
                                st.json(provenance, expanded=False)
                            with st.expander("Vollständige Antwort (JSON)"):
                                st.code(
                                    json.dumps(payload, ensure_ascii=False, indent=2),
                                    language="json",
                                )
                            st.download_button(
                                "JSON herunterladen",
                                data=json.dumps(payload, ensure_ascii=False, indent=2).encode(
                                    "utf-8"
                                ),
                                file_name="extract_result.json",
                                mime="application/json",
                                use_container_width=True,
                            )

                        render_result(data)
                    else:
                        st.error(f"Anfrage fehlgeschlagen — HTTP {resp.status_code}")
                        st.code(resp.text[:2000])
                except Exception as e:
                    st.error(f"Fehler: {type(e).__name__}: {e}")
                    st.exception(e)

# ===== Text einfügen =====
with tab_text:
    st.write("Fügen Sie unten den Vertragstext ein; die Felder werden extrahiert.")
    text_val = st.text_area("Vertragstext", height=220, placeholder="Hier einfügen …")
    submit2 = st.button(
        "Text analysieren",
        type="primary",
        use_container_width=True,
        disabled=(len(text_val.strip()) == 0 if text_val else True),
    )
    if submit2 and text_val and len(text_val.strip()) > 0:
        with st.spinner("Analysiere …"):
            try:
                t0 = time.time()
                resp = post_extract(st.session_state.api_url, text=text_val)
                dt = time.time() - t0
                if resp.ok:
                    data = resp.json()
                    st.session_state.history.insert(
                        0,
                        {
                            "ts": time.time(),
                            "mode": "text",
                            "input": text_val[:120],
                            "response": data,
                        },
                    )
                    st.success(f"Extraktion in {dt:.2f} s abgeschlossen.")
                    ok = data.get("ok", False)
                    fields = data.get("fields", {})
                    provenance = data.get("provenance", {})
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown(
                            f'<div class="metric-card"><div class="metric-title">Status</div><div class="metric-value">{"✅ Erfolgreich" if ok else "❌ Fehlgeschlagen"}</div></div>',
                            unsafe_allow_html=True,
                        )
                    with c2:
                        st.markdown(
                            f'<div class="metric-card"><div class="metric-title">Feldanzahl</div><div class="metric-value">{len(fields)}</div></div>',
                            unsafe_allow_html=True,
                        )
                    st.markdown("### Extrahierte Felder")
                    if fields:
                        st.json(fields, expanded=False)
                    else:
                        st.info("Keine Felder.")
                    with st.expander("Provenienz (Quelle je Feld)"):
                        st.json(provenance, expanded=False)
                    with st.expander("Vollständige Antwort (JSON)"):
                        st.code(json.dumps(data, ensure_ascii=False, indent=2), language="json")
                    st.download_button(
                        "JSON herunterladen",
                        data=json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"),
                        file_name="extract_result.json",
                        mime="application/json",
                        use_container_width=True,
                    )
                else:
                    st.error(f"Anfrage fehlgeschlagen — HTTP {resp.status_code}")
                    st.code(resp.text[:2000])
            except Exception as e:
                st.error(f"Fehler: {type(e).__name__}: {e}")
                st.exception(e)

# ===== Verlauf =====
with tab_history:
    st.write("Zuletzt gespeicherte Ergebnisse dieser Sitzung.")
    if not st.session_state.history:
        st.info("Noch keine Einträge.")
    else:
        for i, item in enumerate(st.session_state.history[:10]):
            with st.expander(f"[{i + 1}] {item['mode']} — {item['input']}"):
                st.code(json.dumps(item["response"], ensure_ascii=False, indent=2), language="json")
