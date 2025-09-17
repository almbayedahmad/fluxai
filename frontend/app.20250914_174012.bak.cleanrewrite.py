# -*- coding: utf-8 -*-
# -*- coding: utf-8 -*-
    st.markdown("#### Vertragsanalyse")
    docx_file = st.file_uploader("Datei", type=["pdf","docx","doc","png","jpg","jpeg"], label_visibility="collapsed")
    st.caption("Unterstützte Formate: PDF, Word (.doc, .docx), Bilder (PNG, JPG)")
    MAX = 20 * 1024 * 1024
    _size = (docx_file.size if hasattr(docx_file, "size") else (len(docx_file.getvalue()) if docx_file else 0)) if docx_file else 0
    if docx_file and _size > MAX:
        st.error("Datei ist größer als 20 MB.")
        docx_file = None
    
    if "analysis" not in st.session_state: st.session_state.analysis=None

    if analyze:
        if not docx_file:
            st.error("Bitte eine Datei auswählen.")
        else:
            with st.spinner("Analysiere…"):
                try:
                    t0=time.time(); r=post_extract(api_url, file=docx_file); dt=time.time()-t0
                    if r.ok:
                        data = r.json()
                        fields = data.get("fields", {}) or {}
                        summ = derive_summary(fields)
                        st.session_state.analysis = {"raw":data, "fields":fields, "summary":summ, "dt":dt}
                        st.success("Analyse abgeschlossen")
                    else:
                        st.error(f"Fehler: HTTP {r.status_code}")
                        st.code(r.text[:2000])
                except Exception as e:
                    st.error(f"Fehler: {type(e).__name__}: {e}")

    if docx_file:
        cc = st.columns([0.75,0.25])
        with cc[1]:
            if st.button("✕ entfernen"):
                st.session_state.uploader_key += 1
                st.rerun()

    if st.session_state.analysis:
        st.markdown('<div class="hr"></div>', unsafe_allow_html=True)
        c1,c2,c3 = st.columns(3)
        summ = st.session_state.analysis["summary"]
        with c1:
            st.markdown('<div class="kpi">Gesamtwert</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="kpv">{euro(summ.get("gesamtkosten")) or "–"}</div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="kpi">Laufzeit</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="kpv">{(summ.get("lauf_mon") or "–")} Monate</div>', unsafe_allow_html=True)
        with c3:
            riz = (summ.get("risiko") or "-").lower()
            cls = "badge-bad" if "hoch" in riz else ("badge-warn" if "mittel" in riz else "badge-ok")
            st.markdown('<div class="kpi">Risiko</div>', unsafe_allow_html=True)
            st.markdown(f'<span class="{cls}">{summ.get("risiko") or "-"}</span>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- يمين: Vertragsinformationen ----------
with right_col:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('### <span>📝</span> Vertragsinformationen', unsafe_allow_html=True)
    st.markdown('<div class="hr"></div>', unsafe_allow_html=True)

    fld=(st.session_state.analysis or {}).get("fields",{}) if st.session_state.analysis else {}
    bezeichnung = st.text_input("Vertragsbezeichnung", value=fld.get("Vertragsbezeichnung") or "", placeholder="z.B. Wartungsvertrag MRT-Gerät")
    auftragnehmer = st.text_input("Auftragnehmer/Firma", value=fld.get("Auftragnehmer") or fld.get("Vertragspartner") or "", placeholder="z.B. Siemens Healthineers")
    vertragsart = st.selectbox("Vertragsart", ["Vertragsart wählen","Medizingeräte-Wartung","Software-Wartung","Dienstleistung"], index=0)
    organisation = st.selectbox("Organisation *", ["Organisation wählen","Klinik A","Klinik B","MVZ C"], index=0)
    status = st.selectbox("Status", ["In Bearbeitung","Entwurf","Aktiv","Archiviert"], index=0)

    st.button("Vertrag speichern", type="primary", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ================= تفاصيل التحليل =================
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("#### Detaillierte Analyseergebnisse")
def kv(label, value): st.markdown(f"**{label}**"); st.write(value if (value not in [None,'']) else "–")
fld=(st.session_state.analysis or {}).get("fields",{}) if st.session_state.analysis else {}
summ=(st.session_state.analysis or {}).get("summary",{}) if st.session_state.analysis else {}
cA,cB,cC = st.columns(3)
with cA:
    kv("Vertragsbezeichnung", bezeichnung if "bezeichnung" in locals() else (fld.get("Vertragsbezeichnung") or "–"))
    kv("Auftragnehmer", auftragnehmer if "auftragnehmer" in locals() else (fld.get("Auftragnehmer") or fld.get("Vertragspartner") or "–"))
    kv("Vertragsart", vertragsart if "vertragsart" in locals() else "–")
with cB:
    kv("Startdatum", str(summ.get("start") or fld.get("Vertragsbeginn") or "–"))
    kv("Enddatum", str(summ.get("ende") or fld.get("Vertragsende") or "–"))
    kv("Laufzeit (Monate)", summ.get("lauf_mon") or fld.get("Vertragslaufzeit") or "–")
with cC:
    kv("Monatskosten (€)", euro(summ.get("monatskosten")) or euro(safe_get(fld,"Kosten","pm_eur")) or "–")
    kv("Jahreskosten (€)", euro(summ.get("jahreskosten")) or euro(safe_get(fld,"Kosten","pa_eur")) or "–")
    kv("Risiko", summ.get("risiko") or "–")






