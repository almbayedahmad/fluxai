from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple, Union

# حاول استيراد المنفّذ الرسمي، وإن فشل رجّع فاضي
try:
    from backend.extraction.extraction_runner import aggregate as _aggregate
except Exception:
    try:
        from backend.services.aggregator import aggregate as _aggregate  # type: ignore
    except Exception:

        def _aggregate(text: str):
            return {}, {}


# قارئ DOCX (اختياري)
try:
    from backend.services.docx_reader import read_docx as _read_docx_impl  # type: ignore
except Exception:
    _read_docx_impl = None  # type: ignore

try:
    from backend.services.docx_reader import (
        read_docx_bytes as _read_docx_bytes_impl,  # type: ignore
    )
except Exception:
    _read_docx_bytes_impl = None  # type: ignore


@dataclass
class DocxContent:
    text: str


def read_docx(docx_obj: Any) -> str:
    if _read_docx_impl is not None:
        try:
            return _read_docx_impl(docx_obj)  # type: ignore[misc]
        except Exception:
            pass
    if hasattr(docx_obj, "read"):
        try:
            data = docx_obj.read()
            if isinstance(data, (bytes, bytearray)):
                try:
                    return data.decode("utf-8", errors="ignore")
                except Exception:
                    return ""
            return str(data)
        except Exception:
            return ""
    return str(docx_obj)


def read_docx_bytes(blob: Union[bytes, bytearray]) -> str:
    if _read_docx_bytes_impl is not None:
        try:
            return _read_docx_bytes_impl(blob)  # type: ignore[misc]
        except Exception:
            pass
    try:
        return bytes(blob).decode("utf-8", errors="ignore")
    except Exception:
        return ""


def read_text(x: Any) -> str:
    if isinstance(x, (bytes, bytearray)):
        try:
            return x.decode("utf-8", errors="ignore")
        except Exception:
            return ""
    return str(x)


def _to_text(content: Union[str, bytes, Any]) -> str:
    if isinstance(content, (bytes, bytearray)):
        if _read_docx_bytes_impl is not None:
            try:
                t = _read_docx_bytes_impl(content)  # type: ignore
                if t:
                    return t
            except Exception:
                pass
        try:
            return content.decode("utf-8", errors="ignore")
        except Exception:
            return ""
    if hasattr(content, "read"):
        return read_docx(content)
    if isinstance(content, str) and content.lower().endswith(".docx"):
        return read_docx(content)
    return read_text(content)


# ---------- فولباك بسيط (Regex) ----------
def _fallback_simple_rules(text: str) -> Dict[str, Any]:
    import re

    out: Dict[str, Any] = {}

    def grab(pattern, name):
        if out.get(name):
            return
        m = re.search(pattern, text, flags=re.IGNORECASE | re.MULTILINE)
        if m:
            out[name] = m.group(1).strip()

    # Start Date
    grab(
        r'(?:^|\b)Start\s*Date\s*[:：]\s*([0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,2}[./-][0-9]{1,2}[./-][0-9]{2,4})',
        'start_date',
    )
    grab(
        r'تاريخ\s*(?:البدء)?\s*[:：]\s*([0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,2}[./-][0-9]{1,2}[./-][0-9]{2,4})',
        'start_date',
    )

    # End Date
    grab(
        r'(?:^|\b)End\s*Date\s*[:：]\s*([0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,2}[./-][0-9]{1,2}[./-][0-9]{2,4})',
        'end_date',
    )
    grab(
        r'تاريخ\s*(?:الانتهاء|النهاية)\s*[:：]\s*([0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,2}[./-][0-9]{1,2}[./-][0-9]{2,4})',
        'end_date',
    )

    # Total Amount
    grab(
        r'(?:Total\s*(?:Amount)?|Amount\s*Total)\s*[:：]?\s*\$?\s*([0-9][0-9,.\s]*\s*(?:USD|EUR|SAR|AED|GBP|\$|€|£)?)',
        'total_amount',
    )
    grab(
        r'(?:المبلغ\s*الإجمالي|الإجمالي)\s*[:：]?\s*([0-9][0-9,.\s]*\s*(?:USD|EUR|SAR|AED|GBP|\$|€|£)?)',
        'total_amount',
    )

    # Payment Terms
    grab(r'(?:Payment\s*Terms?|Payment)\s*[:：]\s*([A-Za-z\u0600-\u06FF ]{3,40})', 'payment_terms')
    grab(r'(?:شروط\s*الدفع|الدفع)\s*[:：]\s*([A-Za-z\u0600-\u06FF ]{3,40})', 'payment_terms')

    # Parties
    grab(r'(?:^|\b)Parties\s*[:：]\s*(.+)', 'parties')
    grab(r'(?:الأطراف|الطرفان)\s*[:：]\s*(.+)', 'parties')

    # Subject
    grab(r'(?:^|\b)Subject\s*[:：]\s*(.+)', 'subject')
    grab(r'(?:الموضوع)\s*[:：]\s*(.+)', 'subject')

    for k, v in list(out.items()):
        if isinstance(v, str):
            out[k] = v.strip().strip(' .;،')
    return out


# ---------- نقطة الدخول ----------
def aggregate(content: Any) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    يحوّل الإدخال لنص، يشغّل المحرّك الرسمي، ويطبّع النتيجة إلى (fields, provenance)،
    وإذا كانت fields فاضية يفعّل فولباك regex بسيط.
    """
    text = _to_text(content)

    def _normalize_result(res) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        # (fields, provenance, ...) -> خُذ أول عنصرين
        if isinstance(res, tuple):
            tmp = list(res) + [{}, {}]
            return (tmp[0] or {}), (tmp[1] or {})
        # {"fields": {...}, "provenance": {...}, ...}
        if isinstance(res, dict):
            if ("fields" in res) or ("provenance" in res):
                return (res.get("fields") or {}), (res.get("provenance") or {})
            # أحيانًا ترجع المكتبة dict الحقول مباشرةً
            return res, {}
        # أي شكل آخر
        return {}, {}

    try:
        fields, provenance = _normalize_result(_aggregate(text))
    except Exception:
        fields, provenance = {}, {}

    # فعّل الفولباك فقط إذا الحقول فاضية فعلاً
    if not fields:
        fb = _fallback_simple_rules(text)
        if fb:
            return fb, {"source": "fallback_simple_rules"}
        return {}, {}

    return fields, provenance


__all__ = ["DocxContent", "read_docx", "read_docx_bytes", "read_text", "aggregate"]
