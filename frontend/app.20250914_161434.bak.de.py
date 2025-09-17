import json
import os
import time

import requests
import streamlit as st

st.set_page_config(
    page_title="FLUXAI — Extractor (v2.1.1 UI)",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_css():
    css = """
    <style>
    .metric-card {
        padding: 1rem;
        border: 1px solid rgba(0,0,0,0.08);
        border-radius: 16px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        background: var(--background-color, #ffffff);
    }
    .metric-title {
        font-size: 0.85rem;
        opacity: 0.8;
        margin-bottom: 0.25rem;
    }
    .metric-value {
        font-size: 1.2rem;
        font-weight: 700;
        margin-bottom: 0.25rem;
    }
    .ok-badge {
        display:inline-block;
        padding: 0.15rem 0.5rem;
        border-radius: 999px;
        background: #e6ffed;
        color: #027a48;
        border: 1px solid #abefc6;
        font-size: 0.8rem;
    }
    .err-badge {
        display:inline-block;
        padding: 0.15rem 0.5rem;
        border-radius: 999px;
        background: #ffe5e5;
        color: #b42318;
        border: 1px solid #fca5a5;
        font-size: 0.8rem;
    }
    .section-title {
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
        font-size: 1.05rem;
        font-weight: 700;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


inject_css()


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
        ok = r.ok and "ok" in r.text.lower()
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
        raise ValueError("يجب تمرير 'text' أو 'file'.")


with st.sidebar:
    st.subheader("الإعدادات")
    api_input = st.text_input(
        "API URL", value=st.session_state.api_url, placeholder="http://127.0.0.1:8020"
    )
    col_a, col_b = st.columns([1, 1])
    with col_a:
        if st.button("حفظ"):
            st.session_state.api_url = api_input.strip()
            st.toast("تم حفظ عنوان الـ API")
    with col_b:
        if st.button("اختبار الاتصال"):
            ok, msg = health_check(st.session_state.api_url)
            if ok:
                st.success(f"الخدمة تعمل ✅ — {msg}")
            else:
                st.error(f"الخدمة لا تستجيب ❌ — {msg}")
    st.caption("تلميح: يمكنك أيضًا تحديد API_URL عبر secrets.toml أو متغير البيئة.")

st.title("📄 FLUXAI — واجهة استخراج العقود (تجديد v2.1.1)")

tab_upload, tab_text, tab_history = st.tabs(["رفع DOCX", "لصق نص", "السجل"])

with tab_upload:
    st.write("ارفع ملف عقد بصيغة **.docx** وسيتم تحليل الحقول تلقائيًا.")
    docx_file = st.file_uploader(
        "ملف DOCX", type=["docx"], accept_multiple_files=False, key="docx_uploader"
    )
    max_mb = 10
    st.caption(f"الحد الأقصى الموصى به: {max_mb}MB")
    submit1 = st.button(
        "إرسال الملف للتحليل",
        type="primary",
        use_container_width=True,
        disabled=(docx_file is None),
    )

    if submit1 and docx_file is not None:
        if docx_file.size > max_mb * 1024 * 1024:
            st.error("حجم الملف كبير. رجاءً اختر ملفًا أصغر.")
        else:
            with st.spinner("جاري التحليل..."):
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
                        st.success(f"تم الاستخراج خلال {dt:.2f} ثانية.")

                        def render_result(payload):
                            ok = payload.get("ok", False)
                            mode = payload.get("mode", "-")
                            domain = payload.get("domain", "-")
                            fields = payload.get("fields", {})
                            provenance = payload.get("provenance", {})
                            c1, c2, c3 = st.columns(3)
                            with c1:
                                st.markdown(
                                    '<div class="metric-card"><div class="metric-title">الحالة</div><div class="metric-value">'
                                    + ("✅ ناجح" if ok else "❌ فشل")
                                    + '</div></div>',
                                    unsafe_allow_html=True,
                                )
                            with c2:
                                st.markdown(
                                    f'<div class="metric-card"><div class="metric-title">الوضع</div><div class="metric-value">{mode}</div></div>',
                                    unsafe_allow_html=True,
                                )
                            with c3:
                                st.markdown(
                                    f'<div class="metric-card"><div class="metric-title">المجال</div><div class="metric-value">{domain}</div></div>',
                                    unsafe_allow_html=True,
                                )
                            st.markdown("### الحقول المستخرجة")
                            if fields:
                                st.json(fields, expanded=False)
                            else:
                                st.info("لا توجد حقول.")
                            with st.expander("Provenance (مصدر كل حقل)"):
                                st.json(provenance, expanded=False)
                            with st.expander("الاستجابة كاملة (JSON)"):
                                st.code(
                                    json.dumps(payload, ensure_ascii=False, indent=2),
                                    language="json",
                                )
                            st.download_button(
                                "تنزيل JSON",
                                data=json.dumps(payload, ensure_ascii=False, indent=2).encode(
                                    "utf-8"
                                ),
                                file_name="extract_result.json",
                                mime="application/json",
                                use_container_width=True,
                            )

                        render_result(data)
                    else:
                        st.error(f"فشل الطلب — HTTP {resp.status_code}")
                        st.code(resp.text[:2000])
                except Exception as e:
                    st.error(f"حدث خطأ: {type(e).__name__}: {e}")
                    st.exception(e)

with tab_text:
    st.write("ألصق نص العقد أدناه، وسيتم استخلاص الحقول.")
    text_val = st.text_area("نص العقد", height=220, placeholder="اكتب أو ألصق هنا...")
    submit2 = st.button(
        "تحليل النص",
        type="primary",
        use_container_width=True,
        disabled=(len(text_val.strip()) == 0 if text_val else True),
    )
    if submit2 and text_val and len(text_val.strip()) > 0:
        with st.spinner("جاري التحليل..."):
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
                    st.success(f"تم الاستخراج خلال {dt:.2f} ثانية.")
                    ok = data.get("ok", False)
                    fields = data.get("fields", {})
                    provenance = data.get("provenance", {})
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown(
                            '<div class="metric-card"><div class="metric-title">الحالة</div><div class="metric-value">'
                            + ("✅ ناجح" if ok else "❌ فشل")
                            + '</div></div>',
                            unsafe_allow_html=True,
                        )
                    with c2:
                        st.markdown(
                            f'<div class="metric-card"><div class="metric-title">عدد الحقول</div><div class="metric-value">{len(fields)}</div></div>',
                            unsafe_allow_html=True,
                        )
                    st.markdown("### الحقول المستخرجة")
                    if fields:
                        st.json(fields, expanded=False)
                    else:
                        st.info("لا توجد حقول.")
                    with st.expander("Provenance (مصدر كل حقل)"):
                        st.json(provenance, expanded=False)
                    with st.expander("الاستجابة كاملة (JSON)"):
                        st.code(json.dumps(data, ensure_ascii=False, indent=2), language="json")
                    st.download_button(
                        "تنزيل JSON",
                        data=json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"),
                        file_name="extract_result.json",
                        mime="application/json",
                        use_container_width=True,
                    )
                else:
                    st.error(f"فشل الطلب — HTTP {resp.status_code}")
                    st.code(resp.text[:2000])
            except Exception as e:
                st.error(f"حدث خطأ: {type(e).__name__}: {e}")
                st.exception(e)

with tab_history:
    st.write("آخر النتائج المحفوظة أثناء جلستك.")
    if not st.session_state.history:
        st.info("لا يوجد سجل بعد.")
    else:
        for i, item in enumerate(st.session_state.history[:10]):
            with st.expander(f"[{i + 1}] {item['mode']} — {item['input']}"):
                st.code(json.dumps(item["response"], ensure_ascii=False, indent=2), language="json")
