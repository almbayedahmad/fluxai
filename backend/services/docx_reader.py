# backend/services/docx_reader.py  — uses python-docx
from __future__ import annotations

from io import BytesIO
from typing import Any, Union

from docx import Document


def _harvest_tables(tables, add):
    for table in tables:
        for row in table.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    add(p.text)
                # جداول متداخلة
                _harvest_tables(cell.tables, add)


def _gather_text(doc: Document) -> str:
    lines = []

    def add(s: str):
        s = (s or "").strip()
        if s:
            lines.append(s)

    # المتن
    for p in doc.paragraphs:
        add(p.text)

    # الجداول
    _harvest_tables(doc.tables, add)

    # الهيدر/الفوتر لكل سكشن
    for sec in doc.sections:
        hdr = getattr(sec, "header", None)
        if hdr:
            for p in hdr.paragraphs:
                add(p.text)
            _harvest_tables(hdr.tables, add)
        ftr = getattr(sec, "footer", None)
        if ftr:
            for p in ftr.paragraphs:
                add(p.text)
            _harvest_tables(ftr.tables, add)

    return "\n".join(lines)


def read_docx(obj: Any) -> str:
    try:
        if isinstance(obj, (bytes, bytearray)):
            doc = Document(BytesIO(obj))
        elif isinstance(obj, str):
            # مسار ملف
            doc = Document(obj)
        elif hasattr(obj, "read"):
            data = obj.read()
            if isinstance(data, (bytes, bytearray)):
                doc = Document(BytesIO(data))
            else:
                return str(data)
        else:
            return str(obj)
        return _gather_text(doc)
    except Exception:
        # fallback بسيط لو الإدخال مو DOCX فعلي
        try:
            if isinstance(obj, (bytes, bytearray)):
                return bytes(obj).decode("utf-8", errors="ignore")
        except Exception:
            pass
        return str(obj)


def read_docx_bytes(blob: Union[bytes, bytearray]) -> str:
    return read_docx(blob)
