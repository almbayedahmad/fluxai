import datetime
import os
import re
import time

import requests
import streamlit as st

st.set_page_config(
    page_title="Vertragsmanagementsystem — Wartungsvertrag anlegen",
    page_icon="📑",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ================= CSS =================
st.markdown(
    """
<style>
:root{
  --navy:#0B2545; --blue:#1C6DD0; --cyan:#2EC4FF;
  --bg:#F7FAFF; --bg2:#F3F9FF; --surface:#FFFFFF;
  --text:#0B2545; --muted:#6B7685; --border:#E6EEF9; --focus:#93C5FD;
}
#MainMenu{visibility:hidden;} header[data-testid="stHeader"]{display:none;} footer{visibility:hidden;}
[data-testid="stToolbar"]{display:none!important;}

html, body, [data-testid="stAppViewContainer"]{ background: var(--bg); }
section.main{ background: transparent; }
.block-container{ padding-top: 1.0rem; max-width: 1200px; margin: 0 auto; }

.topbar{
  background:#fff; border:1px solid var(--border); border-radius:12px;
  padding:10px 14px; display:flex; align-items:center; gap:10px;
  box-shadow:0 3px 10px rgba(12,74,110,.06);
}
.topbar .title{ font-weight:700; color:var(--text); }
.topbar .subtitle{ color:var(--muted); font-size:.9rem; margin-top:-2px; }

.hero{
  margin: .8rem 0 1.2rem 0;
  background: linear-gradient(135deg, var(--navy) 0%, var(--blue) 50%, var(--cyan) 100%);
  border-radius:18px; padding:28px; color:#fff;
  box-shadow:0 10px 30px rgba(28,109,208,.18);
}
.hero h2{ color:#fff; margin:0 0 .3rem 0; }
.hero p{ color:#fff; opacity:.95; margin:0; }

.card{
  background:var(--surface);
  border:1px solid var(--border);
  border-radius:16px; padding:18px;
  box-shadow:0 8px 24px rgba(12,74,110,.06);
}
.card h4, .card h3, .card h2, .card h1 { margin:0 0 10px 0; color:var(--text); }
.card .desc{ color:var(--muted); font-size:.9rem; }
.hr{ height:1px; background:var(--border); margin:14px 0; }

.stTextInput input, .stTextArea textarea, [data-baseweb="select"] > div{
  background:#fff!important; border:1px solid var(--border)!important; color:var(--text)!important;
  border-radius:10px!important; min-height:44px;
}
.stTextInput input:focus, .stTextArea textarea:focus, [data-baseweb="select"] > div:focus-within{
  border-color: var(--focus)!important; box-shadow:0 0 0 3px rgba(147,197,253,.35)!important; outline:none!important;
}

[data-testid="stFileUploader"] > section{
  background:#F1F7FF!important; border:1px dashed #C7E0FF!important; border-radius:12px!important; color:var(--text)!important;
}
[data-testid="stFileUploader"] button{
  background: linear-gradient(135deg, var(--blue), var(--cyan))!important; color:#fff!important;
  border:none!important; border-radius:10px!important; font-weight:700!important;
  box-shadow:0 6px 14px rgba(28,109,208,.25)!important;
}

.stButton>button{
  background: linear-gradient(135deg, var(--blue), var(--cyan));
  color:#fff; border:none; border-radius:10px; font-weight:700; min-height:44px;
  box-shadow:0 6px 14px rgba(28,109,208,.25);
}
.stButton>button:hover{ filter:brightness(.98); transform:translateY(-1px); transition:all .15s ease; }
.stButton>button:disabled{ background:#BFD9FF!important; color:#fff!important; opacity:.85!important; }

.kpi{ font-size:.9rem; color:var(--muted); }
.kpv{ font-size:1.1rem; font-weight:700; color:var(--text); }
.badge-ok{background:#E9FCEB;border:1px solid #B9F6C3;color:#166534;border-radius:8px;padding:4px 8px;display:inline-block;}
.badge-warn{background:#FFF7ED;border:1px solid #FBD38D;color:#7C2D12;border-radius:8px;padding:4px 8px;display:inline-block;}
.badge-bad{background:#FEE2E2;border:1px solid #FCA5A5;color:#7F1D1D;border-radius:8px;padding:4px 8px;display:inline-block;}
</style>
""",
    unsafe_allow_html=True,
)


# ================= Helpers =================
def get_default_api_url():
    api = st.secrets.get("API_URL") if hasattr(st, "secrets") else None
    return api or os.environ.get("API_URL") or "http://127.0.0.1:8020"


def health_check(url: str, timeout=5):
    try:
        r = requests.get(url.rstrip("/") + "/healthz", timeout=timeout)
        ok = r.ok and "ok" in (r.text or "").lower()
        return ok, (r.text.strip() if r.text else "ok")
    except Exception as e:
        return False, f"{type(e).__name__}: {e}"


def post_extract(url: str, *, text: str = None, file=None, timeout=60):
    ep = url.rstrip("/") + "/v1/extract"
    if text is not None:
        return requests.post(ep, data={"text": text}, timeout=timeout)
    if file is not None:
        mime = getattr(file, "type", None) or "application/octet-stream"
        files = {"file": (file.name, file.getvalue(), mime)}
        return requests.post(ep, files=files, timeout=timeout)
    raise ValueError("Es muss entweder 'text' oder 'file' übergeben werden.")


def parse_date(s):
    if not s:
        return None
    s = str(s).strip()
    for f in ("%Y-%m-%d", "%d.%m.%Y", "%Y/%m/%d", "%d/%m/%Y"):
        try:
            return datetime.datetime.strptime(s, f).date()
        except:
            pass
    m = re.search(r"\d{4}-\d{2}-\d{2}", s)
    if m:
        try:
            return datetime.date.fromisoformat(m.group(0))
        except:
            pass
    return None


def months_between(a, b):
    return ((b.year - a.year) * 12 + (b.month - a.month)) if (a and b) else None


def euro(x):
    try:
        v = float(x)
    except:
        return None
    return f"€{v:,.0f}"


def safe_get(d, *path, default=None):
    cur = d
    for k in path:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(k)
        if cur is None:
            return default
    return cur


def derive_summary(fields):
    start = parse_date(fields.get("Vertragsbeginn"))
    ende = parse_date(fields.get("Vertragsende"))
    lauf_mon = fields.get("Vertragslaufzeit")
    if isinstance(lauf_mon, str) and lauf_mon.isdigit():
        lauf_mon = int(lauf_mon)
    if not lauf_mon:
        lauf_mon = months_between(start, ende)
    pa = safe_get(fields, "Kosten", "pa_eur")
    pm = safe_get(fields, "Kosten", "pm_eur")
    mon = pm if pm else (float(pa) / 12.0 if pa else None)
    jah = pa if pa else (float(pm) * 12.0 if pm else None)
    ges = (
        (float(mon) * lauf_mon)
        if (mon and lauf_mon)
        else ((float(jah) * lauf_mon / 12.0) if (jah and lauf_mon) else None)
    )
    risiko = (
        fields.get("Risiko")
        or fields.get("Risk")
        or ("hoch" if (not start or not ende) else "niedrig")
    )
    return {
        "start": start,
        "ende": ende,
        "lauf_mon": lauf_mon,
        "monatskosten": mon,
        "jahreskosten": jah,
        "gesamtkosten": ges,
        "risiko": risiko,
    }


# ================= Sidebar =================
with st.sidebar:
    st.caption("ahmad.mbayed@gmail.com")
    st.write("—")
    st.markdown("**Startseite**")
    st.markdown("**Analysen**")
    st.markdown("**Organisationen**")
    st.markdown("**Verträge**")
    st.markdown("**Team einladen**")
    st.markdown("**Systemdiagnose**")
    st.write("—")
    api_url = st.text_input("API URL", value=get_default_api_url())
    colsb = st.columns([1, 1])
    with colsb[0]:
        if st.button("Verbindung testen"):
            ok, msg = health_check(api_url)
            st.success("Dienst erreichbar ✅") if ok else st.error(f"Nicht erreichbar ❌ — {msg}")
    with colsb[1]:
        st.button("Abmelden")

# ================= Topbar + Hero =================
st.markdown(
    '''
<div class="topbar">
  <div style="font-size:20px;">🧾</div>
  <div>
    <div class="title">Vertragsmanagementsystem</div>
    <div class="subtitle">Krankenhaus-Vertragsmanagementsystem</div>
  </div>
</div>
''',
    unsafe_allow_html=True,
)

st.markdown(
    '''
<div class="hero">
  <h2>Neuen Wartungsvertrag hinzufügen</h2>
  <p>Laden Sie einen Vertrag hoch أو geben Sie die Informationen manuell ein</p>
</div>
''',
    unsafe_allow_html=True,
)

# ================= Layout: عمودان فعليان =================
left_col, right_col = st.columns([7, 5], gap="large")

# ---------- يسار: Vertragsanalyse ----------
with left_col:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### Vertragsanalyse")
    docx_file = st.file_uploader(
        "Datei", type=["pdf", "docx", "doc", "png", "jpg", "jpeg"], label_visibility="collapsed"
    )
    st.caption("Unterstützte Formate: PDF, Word (.doc, .docx), Bilder (PNG, JPG)")
    MAX = 20 * 1024 * 1024
    _size = (
        (
            docx_file.size
            if hasattr(docx_file, "size")
            else (len(docx_file.getvalue()) if docx_file else 0)
        )
        if docx_file
        else 0
    )
    if docx_file and _size > MAX:
        st.error("Datei ist größer als 20 MB.")
        docx_file = None

    analyze = st.button("Vertrag analysieren", type="primary", use_container_width=True)

    if "analysis" not in st.session_state:
        st.session_state.analysis = None

    if analyze:
        if not docx_file:
            st.error("Bitte eine Datei auswählen.")
        else:
            with st.spinner("Analysiere…"):
                try:
                    t0 = time.time()
                    r = post_extract(api_url, file=docx_file)
                    dt = time.time() - t0
                    if r.ok:
                        data = r.json()
                        fields = data.get("fields", {}) or {}
                        summ = derive_summary(fields)
                        st.session_state.analysis = {
                            "raw": data,
                            "fields": fields,
                            "summary": summ,
                            "dt": dt,
                        }
                        st.success("Analyse abgeschlossen")
                    else:
                        st.error(f"Fehler: HTTP {r.status_code}")
                        st.code(r.text[:2000])
                except Exception as e:
                    st.error(f"Fehler: {type(e).__name__}: {e}")

    # KPIs أسفل الزر
    if st.session_state.analysis:
        st.markdown('<div class="hr"></div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        summ = st.session_state.analysis["summary"]
        with c1:
            st.markdown('<div class="kpi">Gesamtwert</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="kpv">{euro(summ.get("gesamtkosten")) or "–"}</div>',
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown('<div class="kpi">Laufzeit</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="kpv">{(summ.get("lauf_mon") or "–")} Monate</div>',
                unsafe_allow_html=True,
            )
        with c3:
            riz = (summ.get("risiko") or "-").lower()
            cls = (
                "badge-bad" if "hoch" in riz else ("badge-warn" if "mittel" in riz else "badge-ok")
            )
            st.markdown('<div class="kpi">Risiko</div>', unsafe_allow_html=True)
            st.markdown(
                f'<span class="{cls}">{summ.get("risiko") or "-"}</span>', unsafe_allow_html=True
            )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- يمين: Vertragsinformationen ----------
with right_col:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### Vertragsinformationen")

    fld = (st.session_state.analysis or {}).get("fields", {}) if st.session_state.analysis else {}
    bezeichnung = st.text_input(
        "Vertragsbezeichnung",
        value=fld.get("Vertragsbezeichnung") or "",
        placeholder="z.B. Wartungsvertrag MRT-Gerät",
    )
    auftragnehmer = st.text_input(
        "Auftragnehmer/Firma",
        value=fld.get("Auftragnehmer") or fld.get("Vertragspartner") or "",
        placeholder="z.B. Siemens Healthineers",
    )
    vertragsart = st.selectbox(
        "Vertragsart",
        ["Vertragsart wählen", "Medizingeräte-Wartung", "Software-Wartung", "Dienstleistung"],
        index=0,
    )
    organisation = st.selectbox(
        "Organisation *", ["Organisation wählen", "Klinik A", "Klinik B", "MVZ C"], index=0
    )
    status = st.selectbox("Status", ["In Bearbeitung", "Entwurf", "Aktiv", "Archiviert"], index=0)
    st.button("Vertrag speichern", type="primary", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ================= تفاصيل التحليل =================
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("#### Detaillierte Analyseergebnisse")


def kv(label, value):
    st.markdown(f"**{label}**")
    st.write(value if (value not in [None, '']) else "–")


fld = (st.session_state.analysis or {}).get("fields", {}) if st.session_state.analysis else {}
summ = (st.session_state.analysis or {}).get("summary", {}) if st.session_state.analysis else {}
cA, cB, cC = st.columns(3)
with cA:
    kv(
        "Vertragsbezeichnung",
        bezeichnung if "bezeichnung" in locals() else (fld.get("Vertragsbezeichnung") or "–"),
    )
    kv(
        "Auftragnehmer",
        (
            auftragnehmer
            if "auftragnehmer" in locals()
            else (fld.get("Auftragnehmer") or fld.get("Vertragspartner") or "–")
        ),
    )
    kv("Vertragsart", vertragsart if "vertragsart" in locals() else "–")
with cB:
    kv("Startdatum", str(summ.get("start") or fld.get("Vertragsbeginn") or "–"))
    kv("Enddatum", str(summ.get("ende") or fld.get("Vertragsende") or "–"))
    kv("Laufzeit (Monate)", summ.get("lauf_mon") or fld.get("Vertragslaufzeit") or "–")
with cC:
    kv(
        "Monatskosten (€)",
        euro(summ.get("monatskosten")) or euro(safe_get(fld, "Kosten", "pm_eur")) or "–",
    )
    kv(
        "Jahreskosten (€)",
        euro(summ.get("jahreskosten")) or euro(safe_get(fld, "Kosten", "pa_eur")) or "–",
    )
    kv("Risiko", summ.get("risiko") or "–")
st.markdown("</div>", unsafe_allow_html=True)

# ---------------- DEBUG BLOCK (zeigt Rohdaten aus dem Backend) ----------------
if "analysis" in st.session_state:
    with st.expander("🔧 Debug – API-Rohdaten", expanded=False):
        st.write("API URL:", api_url)
        try:
            st.write(
                "Antwortzeit (Sek.) :",
                round(st.session_state.get("analysis", {}).get("dt", 0.0), 3),
            )
        except Exception:
            pass
        raw = (st.session_state.get("analysis") or {}).get("raw")
        st.json(raw or {"note": "keine Rohdaten"})
        try:
            sample = ((raw or {}).get("ai_analysis") or {}).get("rawTextSample")
            if sample:
                st.markdown("**Textprobe (aus Backend, gekürzt):**")
                st.code(sample)
        except Exception as _e:
            st.write("Debug-Fehler:", type(_e).__name__, _e)
# ---------------- END DEBUG BLOCK ----------------

# ================= DEBUG CALLERS =================


def _call_extract(api_url: str, file=None, text: str | None = None):
    url = api_url.rstrip("/") + "/v1/extract"
    try:
        if file is not None:
            fn = getattr(file, "name", "upload.bin") or "upload.bin"
            buf = file.getvalue() if hasattr(file, "getvalue") else file.read()
            files = {"file": (fn, buf, "application/octet-stream")}
            return requests.post(url, files=files, timeout=60)
        else:
            return requests.post(url, data={"text": text or ""}, timeout=60)
    except Exception as e:
        return e


# --- امتداد صندوق الـDebug الحالي بمفاتيح فحص إضافية ---
if "analysis" in st.session_state:
    with st.expander("🧪 Debug – direkte Backend-Tests", expanded=False):
        st.caption("إرسال طلبات مباشرة للـBackend وعرض النتيجة كما هي (Status/JSON).")

        # زر 1: اختبار بنص تجريبي
        if st.button("🔎 Test-API mit Beispieldaten", use_container_width=True):
            sample = """
Dienstleistungsvertrag
Zwischen Universitätsklinikum Beispiel und Siemens Healthineers AG.
Der Vertrag tritt am 01.01.2024 in Kraft und endet am 31.12.2026.
Die Vergütung beträgt 150.000 EUR.
"""
            r = _call_extract(api_url, text=sample)
            if isinstance(r, Exception):
                st.error(f"HTTP Fehler: {type(r).__name__}: {r}")
            else:
                st.write("HTTP Status:", r.status_code)
                try:
                    st.json(r.json())
                except Exception:
                    st.code(r.text[:2000])

        # زر 2: إرسال نفس الملف المحمّل حالياً (إن وجد)
        try:
            has_file = docx_file is not None
        except NameError:
            has_file = False

        if has_file:
            if st.button(
                "📤 Debug-Upload: aktuelle Datei an Backend schicken", use_container_width=True
            ):
                r = _call_extract(api_url, file=docx_file)
                if isinstance(r, Exception):
                    st.error(f"HTTP Fehler: {type(r).__name__}: {r}")
                else:
                    st.write("HTTP Status:", r.status_code)
                    try:
                        st.json(r.json())
                    except Exception:
                        st.code(r.text[:2000])
        else:
            st.caption("لا يوجد ملف حالياً في الـUploader.")
# ================= END DEBUG CALLERS =================
# === injected: extracted summary panel ===
try:
    import streamlit as st  # للتأكد

    st.divider()
    with st.expander("🧾 Zusammenfassung (extrahiert)", expanded=True):
        # حاول التقاط آخر استجابة من حالات شائعة
        data = None
        for key in ("api_last", "api_raw", "analysis", "result", "response"):
            if key in st.session_state and isinstance(st.session_state[key], dict):
                data = st.session_state[key]
                break
        # أو من متغيّر محلي بقي في السكربت (لو موجود)
        if data is None:
            try:
                data = api_result  # noqa
            except:
                data = None

        if not data:
            st.caption("Keine Analysedaten gefunden.")
        else:
            f = data.get("fields", {}) if isinstance(data, dict) else {}
            k = f.get("Kosten", {}) if isinstance(f.get("Kosten", {}), dict) else {}

            def fmt_money(x):
                if not x and x != 0:
                    return "–"
                try:
                    return f"{float(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
                except:
                    return str(x)

            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("Gesamtwert (€)", fmt_money(k.get("gesamt_eur")))
            with c2:
                st.metric("Laufzeit (Monate)", f.get("Vertragslaufzeit_monate") or "–")
            with c3:
                st.metric("Risiko", f.get("Risiko") or "–")

            st.write(
                "**Zwischen**: ",
                f.get("Auftraggeber") or "–",
                " **und** ",
                f.get("Auftragnehmer") or "–",
            )
            if f.get("Auftraggeber_addr") or f.get("Auftragnehmer_addr"):
                st.caption(
                    (f.get("Auftraggeber_addr") or "")
                    + ("\n" if f.get("Auftraggeber_addr") and f.get("Auftragnehmer_addr") else "")
                    + (f.get("Auftragnehmer_addr") or "")
                )
            st.write(
                "**Startdatum**:",
                f.get("Vertragsbeginn") or "–",
                "  **Enddatum**:",
                f.get("Vertragsende") or "–",
            )
            st.write("**Titel**:", f.get("Vertragsbezeichnung") or "–")
            if k.get("pm_eur") or k.get("pa_eur"):
                st.caption(
                    f"Monatskosten: €{fmt_money(k.get('pm_eur'))} — Jahreskosten: €{fmt_money(k.get('pa_eur'))}"
                )
except Exception as _e:
    try:
        st.caption(f"Summary render error: {_e}")
    except:
        pass
