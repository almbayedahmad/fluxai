try:     ai.update(compute_ai_additions(fields, text)) except Exception:     pass try:     ai.update(compute_confidence(fields, text)) except Exception:     pass try:     _issues, _prov = check_consistency(fields, ai, text)     ai["issues"] = _issues     ai["provenance"] = _prov except Exception:     pass
# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
import tempfile
from datetime import datetime
from typing import Any, Dict, Optional

from fastapi import FastAPI, HTTPException, Request, UploadFile
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel

app = FastAPI()

class AnalysisOut(BaseModel):
    fields: Dict[str, Any]
    ai_analysis: Optional[Dict[str, Any]] = None

@app.get("/healthz", response_class=PlainTextResponse)
def healthz(): return "ok"

@app.get("/_whoami")
def whoami(): return {"app":"api_extract","version":"v1","port":8020}

# -------- helpers --------
def _have(cmd:str)->bool: return shutil.which(cmd) is not None

def parse_date(s: Optional[str]) -> Optional[str]:
    if not s: return None
    s = s.strip()
    for fmt in ("%d.%m.%Y","%d.%m.%y","%Y-%m-%d","%d/%m/%Y","%d/%m/%y"):
        try: return datetime.strptime(s, fmt).date().isoformat()
        except: pass
    return None

def months_between(a: Optional[str], b: Optional[str]) -> Optional[int]:
    if not a or not b: return None
    try:
        y1,m1,_=map(int,a.split("-")); y2,m2,_=map(int,b.split("-"))
        return (y2-y1)*12+(m2-m1)+1
    except: return None

def euro_to_float(raw: Optional[str]) -> Optional[float]:
    if not raw: return None
    x = raw.replace("\u00A0"," ").replace(" ","").replace(".","").replace(",",".")
    try: return float(x)
    except: return None

def clean_party(s: Optional[str]) -> Dict[str, Optional[str]]:
    if not s: return {"name":None,"address":None}
    t = re.sub(r'[\"“”\']',"",s)
    t = re.sub(r"\b(im\s+folgenden|im\s+weiteren|nachfolgend|im\s+folg\.)\b.*$", "", t, flags=re.I)
    lines = [ln.strip(" \t-•") for ln in t.splitlines() if ln.strip()]
    name = lines[0] if lines else None
    addr = "\n".join(lines[1:]) if len(lines)>1 else None
    return {"name":name,"address":addr}

# -------- extractors --------
def extract_text_pdf(path:str)->str:
    try: import fitz
    except Exception as e: raise HTTPException(500,f"PyMuPDF not available: {e}")
    out=[]
    with fitz.open(path) as doc:
        for p in doc:
            t = p.get_text("text")
            if t and t.strip(): out.append(t)
            else:
                if _have("tesseract"):
                    pm = p.get_pixmap(dpi=200)
                    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as imgf:
                        pm.save(imgf.name)
                        o = subprocess.run(["tesseract",imgf.name,"stdout","-l","deu+eng"],capture_output=True,text=True)
                    try: os.unlink(imgf.name)
                    except: pass
                    out.append(o.stdout)
    return "\n".join(out)

def extract_text_docx(path:str)->str:
    import docx
    d = docx.Document(path)
    return "\n".join(p.text for p in d.paragraphs)

def extract_text_doc(path:str)->str:
    soffice = shutil.which("soffice") or shutil.which("soffice.exe")
    if not soffice: raise HTTPException(415,"Old .doc requires LibreOffice (soffice).")
    out_dir = tempfile.mkdtemp()
    subprocess.run([soffice,"--headless","--convert-to","docx","--outdir",out_dir,path], check=True)
    newp = os.path.join(out_dir, os.path.splitext(os.path.basename(path))[0]+".docx")
    if not os.path.exists(newp):
        alt = os.path.splitext(path)[0]+".docx"
        if os.path.exists(alt): newp = alt
    if not os.path.exists(newp): raise HTTPException(500,"DOC to DOCX conversion failed.")
    return extract_text_docx(newp)

def extract_text_image(path:str)->str:
    if not _have("tesseract"): raise HTTPException(415,"OCR requires Tesseract.")
    o = subprocess.run(["tesseract",path,"stdout","-l","deu+eng"],capture_output=True,text=True)
    return o.stdout

# -------- regex rules --------
DATE = r"(\d{1,2}[./]\d{1,2}[./]\d{2,4}|\d{4}-\d{2}-\d{2})"

RE_TITLE   = re.compile(r"(?:^|[\s])([A-ZÄÖÜ][\w\s\-]{0,80}?(?:vertrag|agreement|contract)\b.*)$", re.I|re.M)
RE_ZWISCHEN= re.compile(r"\bzwischen\s+(?P<a>.+?)\s+und\s+(?P<b>.+?)(?:[\.\r\n]|$)", re.I|re.S)

# تواريخ مُسمّاة
RE_START_LBL = re.compile(r"(vertragsbeginn|start(?:datum)?)\s*[:\-]?\s*"+DATE, re.I)
RE_END_LBL   = re.compile(r"(vertragsende|end(?:datum)?)\s*[:\-]?\s*"+DATE, re.I)

# تواريخ ضمن جمل
RE_RANGE     = re.compile(rf"\b(?:von|ab)\s*{DATE}\s*(?:bis|–|-|—)\s*{DATE}\b", re.I)
RE_START_V   = re.compile(rf"\b(?:tritt|beginnt|startet)\s*(?:am|zum)?\s*{DATE}\s*(?:in\s+kraft)?", re.I)
RE_END_V     = re.compile(rf"\b(?:endet|läuft\s*aus|bis)\s*(?:am|zum)?\s*{DATE}", re.I)

# قيم مالية
RE_TOTAL_LBL = re.compile(r"(gesamtvertragswert|gesamt(?:kosten|preis)|total(?:\s*\w*)?value)\s*[:\-]?\s*(\d{1,3}(?:[.\s]\d{3})*(?:,\d+)?|\d+(?:\.\d+)?)[\s]*(?:eur|euro|€)?", re.I)
RE_VERG_BETR = re.compile(r"(?:vergütung|honorar|pauschale|vertragssumme|betrag|preis)\s*(?:beträgt|ist|:)?\s*(\d{1,3}(?:[.\s]\d{3})*(?:,\d+)?|\d+(?:\.\d+)?)[\s]*(?:eur|euro|€)?", re.I)
RE_ANY_EUR   = re.compile(r"(\d{1,3}(?:[.\s]\d{3})*(?:,\d+)?|\d+(?:\.\d+)?)[\s]*(?:eur|euro|€)", re.I)

def first_nonempty_line(t: str) -> Optional[str]:
    for ln in t.splitlines():
        if ln.strip(): return ln.strip()
    return None

def parse_fields(text: str) -> Dict[str, Any]:
    fields: Dict[str, Any] = {}

    # --- العنوان ---
    m = RE_TITLE.search(text)
    title = m.group(1).strip() if m else None
    if not title:
        for ln in text.splitlines()[:12]:
            if re.search(r"\b(vertrag\w*|agreement|contract)\b", ln, re.I):
                title = ln.strip(); break
    if not title: title = first_nonempty_line(text)
    fields["Vertragsbezeichnung"] = title

    # --- الأطراف ---
    a=b=None
    mz = RE_ZWISCHEN.search(text)
    if mz: a = mz.group("a").strip(); b = mz.group("b").strip()
    A = clean_party(a); B = clean_party(b)
    fields["Auftraggeber"]       = A["name"]
    fields["Auftraggeber_addr"]  = A["address"]
    fields["Auftragnehmer"]      = B["name"]
    fields["Auftragnehmer_addr"] = B["address"]

    # --- التواريخ ---
    start=end=None
    ms = RE_START_LBL.search(text); me = RE_END_LBL.search(text)
    if ms: start = parse_date(ms.group(2))
    if me: end   = parse_date(me.group(2))
    if not (start and end):
        mr = RE_RANGE.search(text)
        if mr:
            start = start or parse_date(mr.group(1))
            end   = end   or parse_date(mr.group(2))
    if not start:
        msv = RE_START_V.search(text)
        if msv: start = parse_date(msv.group(1))
    if not end:
        mev = RE_END_V.search(text)
        if mev: end = parse_date(mev.group(1))

    dur = months_between(start, end)
    fields["Vertragsbeginn"] = start
    fields["Vertragsende"]   = end
    fields["Vertragslaufzeit_monate"] = dur
    # مرادفات للواجهة:
    fields["Startdatum"] = start
    fields["Enddatum"]   = end

    # --- المال ---
    total_raw=None; total_val=None
    for pat in (RE_TOTAL_LBL, RE_VERG_BETR, RE_ANY_EUR):
        mm = pat.search(text)
        if mm:
            total_raw = mm.group(2) if pat is RE_TOTAL_LBL else mm.group(1)
            total_val = euro_to_float(total_raw)
            if total_val: break
    pm = round(total_val/dur, 2) if (total_val and dur and dur>0) else None
    pa = round(pm*12, 2) if pm else None
    fields["Kosten"] = {"gesamt_raw": total_raw, "gesamt_eur": total_val, "pm_eur": pm, "pa_eur": pa}
    # مرادفات مباشرة للواجهة:
    fields["Gesamtwert"]   = total_val
    fields["Monatskosten"] = pm
    fields["Jahreskosten"] = pa

    # --- المخاطر ---
    missing = sum(1 for k in ("Vertragsbezeichnung","Startdatum","Enddatum") if not fields.get(k))
    fields["Risiko"] = "hoch" if missing>=2 else ("mittel" if missing==1 else "niedrig")
    return fields

# -------- endpoints --------
@app.post("/v1/extract", response_model=AnalysisOut)
async def extract(file: UploadFile):
    name = (file.filename or "").lower()
    suf  = os.path.splitext(name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suf) as tmp:
        tmp.write(await file.read()); path = tmp.name
    if   suf==".pdf":  text = extract_text_pdf(path)
    elif suf==".docx": text = extract_text_docx(path)
    elif suf==".doc":  text = extract_text_doc(path)
    elif suf in (".png",".jpg",".jpeg"): text = extract_text_image(path)
    else: raise HTTPException(415, f"Unsupported type: {suf}")
    fields = parse_fields(text)
    ai = {"riskLevel": fields.get("Risiko"), "rawTextSample": text[:2000]}
    try:
        try:
        ai.update(compute_ai_additions(fields, text))
    except Exception:
        pass
    try:
        ai.update(compute_confidence(fields, text))
    except Exception:
        pass
    try:
        _issues, _prov = check_consistency(fields, ai, text)
        ai["issues"] = _issues
        ai["provenance"] = _prov
    except Exception:
        passreturn AnalysisOut(fields=fields, ai_analysis=ai)

@app.post("/v1/extract_text", response_model=AnalysisOut)
async def extract_text(request: Request):
    raw = ""
    try:
        b = await request.json()
        if isinstance(b, dict): raw = (b.get("text") or "").strip()
    except: pass
    if not raw:
        try:
            form = await request.form()
            if form: raw = (form.get("text") or "").strip()
        except: pass
    if not raw:
        try: raw = (await request.body()).decode("utf-8","ignore").strip()
        except: raw=""
    if not raw: return AnalysisOut(fields={}, ai_analysis={"note":"empty text"})
    fields = parse_fields(raw)
    ai = {"riskLevel": fields.get("Risiko"), "rawTextSample": raw[:2000]}
    try:
        try:
        ai.update(compute_ai_additions(fields, text))
    except Exception:
        pass
    try:
        ai.update(compute_confidence(fields, text))
    except Exception:
        pass
    try:
        _issues, _prov = check_consistency(fields, ai, text)
        ai["issues"] = _issues
        ai["provenance"] = _prov
    except Exception:
        passreturn AnalysisOut(fields=fields, ai_analysis=ai)


# === enhancements: duration/monetary/provenance ===
# لا تغيّر شيء فوق — هذا البلوك يضيف تحسينات بدون لمس الدوال الأصلية.

# Regexes خفيفة (لو مش معرفة مسبقًا)
try:
    RE_DURATION
except NameError:
    RE_DURATION = re.compile(r"\blaufzeit\s*[:\-]?\s*(\d{1,3})\s*monate\b", re.I)

try:
    RE_MONAT
except NameError:
    RE_MONAT = re.compile(r"(?:monatlich|pro\s*monat)\s*[:\-]?\s*(\d{1,3}(?:[.\s]\d{3})*(?:,\d+)?|\d+(?:\.\d+)?)[\s]*(?:eur|euro|€)?", re.I)

try:
    RE_JAHR
except NameError:
    RE_JAHR = re.compile(r"(?:jährlich|pro\s*jahr)\s*[:\-]?\s*(\d{1,3}(?:[.\s]\d{3})*(?:,\d+)?|\d+(?:\.\d+)?)[\s]*(?:eur|euro|€)?", re.I)

try:
    RE_ANY_CUR
except NameError:
    RE_ANY_CUR = re.compile(r"(\d{1,3}(?:[.\s]\d{3})*(?:,\d+)?|\d+(?:\.\d+)?)[\s]*(€|eur|euro|usd|\$|chf)", re.I)

def _euro_to_float(s: str):
    if s is None:
        return None
    s = s.strip().replace('\u00A0', ' ')
    s = s.replace('.', '').replace(' ', '')
    s = s.replace(',', '.')
    try:
        return float(s)
    except Exception:
        return None

def _enhance_fields(fields: dict, text: str) -> dict:
    # --- Currency ---
    cur = fields.get("Währung")
    mcur = RE_ANY_CUR.search(text)
    if not cur and mcur:
        cur = mcur.group(2).lower()
        cur = "EUR" if cur in ("€","eur","euro") else ("USD" if cur in ("usd","$") else ("CHF" if cur=="chf" else cur.upper()))
        fields["Währung"] = cur

    # --- Duration (Monate) ---
    dur = fields.get("Vertragslaufzeit_monate") or fields.get("Laufzeit (Monate)") or fields.get("duration")
    if dur in (None, "", "-"):
        md = RE_DURATION.search(text)
        if md:
            try:
                dur = int(md.group(1))
                fields["Vertragslaufzeit_monate"] = dur
                fields["Laufzeit (Monate)"] = dur
            except Exception:
                pass

    # --- Monetary (pm/pa/total) ---
    kosten = fields.get("Kosten") or {}
    total_val = kosten.get("gesamt_eur") or kosten.get("gesamt") or fields.get("Gesamtwert")
    pm = kosten.get("pm_eur") or fields.get("Monatskosten")
    pa = kosten.get("pa_eur") or fields.get("Jahreskosten")

    if pm is None:
        mm = RE_MONAT.search(text)
        if mm:
            pm = _euro_to_float(mm.group(1))
    if pa is None:
        mj = RE_JAHR.search(text)
        if mj:
            pa = _euro_to_float(mj.group(1))

    if pa and not pm:
        try: pm = round(pa/12.0, 2)
        except Exception: pass
    if pm and not pa:
        try: pa = round(pm*12.0, 2)
        except Exception: pass
    if (dur is not None) and pm and not total_val:
        try: total_val = round(pm*int(dur), 2)
        except Exception: pass

    # write back
    if "Kosten" not in fields:
        fields["Kosten"] = {}
    fields["Kosten"].update({"gesamt_eur": total_val, "pm_eur": pm, "pa_eur": pa})
    if total_val is not None: fields["Gesamtwert"] = total_val
    if pm is not None:        fields["Monatskosten"] = pm
    if pa is not None:        fields["Jahreskosten"] = pa

    # --- Simple provenance ---
    prov = list(fields.get("provenance") or [])
    def _push(m, kind):
        if m: prov.append({"kind": kind, "start": m.start(), "end": m.end()})
    _push(RE_MONAT.search(text), "Monatskosten")
    _push(RE_JAHR.search(text),  "Jahreskosten")
    _push(RE_DURATION.search(text),"Laufzeit")
    if prov: fields["provenance"] = prov

    return fields

# لفّة: نحافظ على parse_fields الأصلية ونضيف تحسينات عليها
try:
    _orig_parse_fields
except NameError:
    _orig_parse_fields = parse_fields

def parse_fields(text: str) -> Dict:
    fields = _orig_parse_fields(text)
    try:
        return _enhance_fields(fields, text)
    except Exception:
        # سلامة: لو صار أي خطأ نرجّع الأصل
        return fields

# === normalizers: dates & amounts (de/en) =====================================
import re as _re
from typing import Optional as _Optional

_SPACE_RE = _re.compile(r'[\u00A0\s]+')
def _clean_ws(s: str) -> str:
    return _SPACE_RE.sub(" ", s or "").strip()

def normalize_date(s: str) -> _Optional[str]:
    """يدعم: dd.mm.yyyy / dd.mm.yy / yyyy-mm-dd / dd-mm-yyyy / dd/mm/yyyy → ISO"""
    if not s: return None
    t = s.strip()
    m = _re.search(r'(\d{1,2})[.\-\/](\d{1,2})[.\-\/](\d{2,4})', t)  # dd.mm.yy/yy
    if m:
        d, mo, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if y < 100: y += 2000 if y < 50 else 1900
    else:
        m = _re.search(r'(\d{4})[.\-\/](\d{1,2})[.\-\/](\d{1,2})', t)  # yyyy-mm-dd
        if not m: return None
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    try:
        return datetime.date(y, mo, d).strftime("%Y-%m-%d")
    except Exception:
        return None

def _parse_decimal(s: str) -> _Optional[float]:
    """يفك ترقيم de/en: 1.234,56 / 1,234.56 / 15000,5 / 15000.5"""
    if s is None: return None
    raw = s.strip().replace("\u00A0", " ").replace(" ", "")
    de = _re.fullmatch(r'\d{1,3}(?:\.\d{3})+,\d+', raw) or ("," in raw and "." not in raw)
    en = _re.fullmatch(r'\d{1,3}(?:,\d{3})+\.\d+', raw) or ("." in raw and "," not in raw)
    if de:
        tmp = raw.replace(".", "").replace(",", ".")
    elif en:
        tmp = raw.replace(",", "")
    else:
        tmp = raw.replace(",", ".")
    try:
        return float(tmp)
    except Exception:
        return None

def detect_currency(text: str) -> str:
    t = (text or "").lower()
    if " chf" in t: return "CHF"
    if " gbp" in t or "£" in t: return "GBP"
    if "$" in t or " usd" in t: return "USD"
    if " eur" in t or " euro" in t or "€" in t: return "EUR"
    return "EUR"

_RE_MONAT = _re.compile(r'(?:monatlich|pro\s*monat)[^\d]*(\d[\d.\s]*(?:,\d+)?)', _re.I)
_RE_JAHR  = _re.compile(r'(?:jährlich|pro\s*jahr)[^\d]*(\d[\d.\s]*(?:,\d+)?)', _re.I)

def months_between(a: _Optional[str], b: _Optional[str]) -> _Optional[int]:
    if not a or not b: return None
    try:
        y1,m1,d1 = map(int, a.split("-"))
        y2,m2,d2 = map(int, b.split("-"))
        # تقريب بسيط: أضف شهرًا إذا يوم النهاية >= يوم البداية
        return max(0, (y2 - y1)*12 + (m2 - m1) + (1 if d2 >= d1 else 0))
    except Exception:
        return None

def compute_ai_additions(fields: dict, text: str) -> dict:
    """يرجع إضافات ai_analysis المطبَّعة (تواريخ/مدد/مبالغ/عملة)."""
    ai = {}
    cur = detect_currency(text)

    # تواريخ
    start_raw = (fields or {}).get("Vertragsbeginn")
    end_raw   = (fields or {}).get("Vertragsende")
    start = normalize_date(start_raw) if start_raw else None
    end   = normalize_date(end_raw)   if end_raw   else None
    if start: ai["startDateISO"] = start
    if end:   ai["endDateISO"] = end

    # مدة
    dur = None
    try:
        dur = int(_re.search(r'(\d{1,3})\s*monate', text, _re.I).group(1))
    except Exception:
        pass
    if not dur:
        dur = months_between(start, end)
    if dur: ai["durationMonths"] = dur

    # مبالغ
    total_raw = None
    try:
        total_raw = fields.get("Kosten", {}).get("gesamt_raw") or None
    except Exception:
        pass
    total = _parse_decimal(total_raw) if total_raw else None

    m = _RE_MONAT.search(text)
    monat = _parse_decimal(m.group(1)) if m else None
    j = _RE_JAHR.search(text)
    jahr = _parse_decimal(j.group(1)) if j else None

    # اشتقاق المفقود
    if monat is not None and jahr is None: jahr = monat * 12
    if jahr  is not None and monat is None: monat = jahr / 12.0
    if total is None and monat is not None and dur: total = monat * dur
    if total is None and jahr  is not None and dur: total = jahr * (dur/12.0)

    if monat is not None: ai["monthlyCost"] = round(monat, 2)
    if jahr  is not None: ai["annualCost"]  = round(jahr,  2)
    if total is not None: ai["totalValue"]  = round(total, 2)
    ai["currency"] = cur
    return ai
# === end normalizers ===========================================================

# === confidence + consistency ==================================================
def _snip(text: str, m) -> str | None:
    if not m: return None
    i = m.start()
    return text[max(0, i-25): min(len(text), i+25)]

def compute_confidence(fields: dict, text: str) -> dict:
    """يبني قاموس درجات ثقة لكل حقل رئيسي، حسب وجوده وطريقة استخراجه."""
    conf = {}
    title  = (fields or {}).get("Vertragsbezeichnung")
    start  = (fields or {}).get("Vertragsbeginn")
    end    = (fields or {}).get("Vertragsende")
    party  = (fields or {}).get("Vertragspartner")
    totalr = None
    try: totalr = (fields or {}).get("Kosten",{}).get("gesamt_raw")
    except Exception: pass

    # قواعد بسيطة: وجود + طول + توافق regex يعطي ثقة أعلى
    conf["title"]   = 0.95 if (title and RE_TITLE.search(text)) else (0.8 if title else 0.0)
    conf["client"]  = 0.9  if party else 0.0
    conf["start"]   = 0.95 if (start and RE_START.search(text)) else (0.0 if not start else 0.7)
    conf["end"]     = 0.95 if (end   and RE_END.search(text))   else (0.0 if not end   else 0.7)
    conf["total"]   = 0.9  if (totalr and RE_TOTAL.search(text)) else (0.0 if not totalr else 0.6)

    return {"confidence": conf}

def check_consistency(fields: dict, ai: dict, text: str):
    """يرجع (issues, provenance)."""
    issues = []
    prov = {}

    # لقطات التطابق
    m_total = RE_TOTAL.search(text)   if 'RE_TOTAL' in globals() else None
    m_monat = _RE_MONAT.search(text)  if '_RE_MONAT' in globals() else None
    m_jahr  = _RE_JAHR.search(text)   if '_RE_JAHR'  in globals() else None
    m_s     = RE_START.search(text)   if 'RE_START' in globals() else None
    m_e     = RE_END.search(text)     if 'RE_END'   in globals() else None
    m_z     = RE_ZWISCHEN.search(text) if 'RE_ZWISCHEN' in globals() else None

    prov["total_match"]  = _snip(text, m_total)
    prov["monthly_match"]= _snip(text, m_monat)
    prov["annual_match"] = _snip(text, m_jahr)
    prov["start_match"]  = _snip(text, m_s)
    prov["end_match"]    = _snip(text, m_e)
    prov["between_match"]= _snip(text, m_z)

    # اتّساق التواريخ/المدّة
    s = ai.get("startDateISO")
    e = ai.get("endDateISO")
    dur = ai.get("durationMonths")

    def _months_between(a,b):
        try:
            y1,m1,d1 = map(int, a.split("-"))
            y2,m2,d2 = map(int, b.split("-"))
            return max(0, (y2-y1)*12 + (m2-m1) + (1 if d2>=d1 else 0))
        except Exception:
            return None

    if s and e:
        if e < s:
            issues.append("Enddatum liegt vor Startdatum.")
        mb = _months_between(s,e)
        if dur and mb is not None and abs(mb - dur) > 1:
            issues.append(f"Laufzeit ({dur} Monate) weicht von Datumsspanne ({mb} Monate) ab.")

    # اتّساق المبالغ
    mon  = ai.get("monthlyCost")
    year = ai.get("annualCost")
    tot  = ai.get("totalValue")

    if mon and year and abs((mon*12) - year) > max(1.0, 0.05*year):
        issues.append("Monatskosten * 12 stimmen nicht mit Jahreskosten überein.")

    if mon and dur and tot and abs((mon*dur) - tot) > max(1.0, 0.05*tot):
        issues.append("Monatskosten × Laufzeit stimmen nicht mit Gesamtwert überein.")

    if year and dur and tot and abs((year*(dur/12.0)) - tot) > max(1.0, 0.05*tot):
        issues.append("Jahreskosten × (Laufzeit/12) stimmen nicht mit Gesamtwert überein.")

    return issues, prov
# === end confidence/consistency ===============================================

