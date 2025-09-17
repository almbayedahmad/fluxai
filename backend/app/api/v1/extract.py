from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile

import backend.extraction.extraction_readers as dr  # فيه aggregate(), read_docx(_bytes)

router = APIRouter(prefix="/v1", tags=["extract"])


@router.post("/extract")
async def extract(
    request: Request,
    file: Optional[UploadFile] = File(None),
    text: Optional[str] = Form(None),
    domain: Optional[str] = Form(None),
):
    """
    واجهة موحّدة:
      - إذا وصل file (multipart): نقرأ DOCX ونستخرج.
      - إذا وصل text (form أو json): نستخرج كنص.
      - عكس هيك: 400.
    """
    # لو JSON: التقط text/domain من جسم الطلب
    if file is None and (text is None or not str(text).strip()):
        ctype = (request.headers.get("content-type") or "").split(";", 1)[0].strip().lower()
        if ctype == "application/json":
            try:
                payload = await request.json()
            except Exception:
                payload = {}
            text = payload.get("text") or text
            domain = payload.get("domain") or domain

    # ملف DOCX
    if file is not None:
        try:
            blob = await file.read()
        finally:
            try:
                await file.close()
            except Exception:
                pass
        if not blob:
            raise HTTPException(status_code=400, detail="Empty file.")
        fields, provenance = dr.aggregate(blob)  # aggregate يدعم bytes
        return {
            "ok": True,
            "mode": "file",
            "domain": domain,
            "fields": fields,
            "provenance": provenance,
        }

    # نص
    if text and str(text).strip():
        fields, provenance = dr.aggregate(text)
        return {
            "ok": True,
            "mode": "text",
            "domain": domain,
            "fields": fields,
            "provenance": provenance,
        }

    raise HTTPException(status_code=400, detail="Send either 'file' (DOCX) or 'text'.")
