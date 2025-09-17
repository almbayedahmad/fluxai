# README — FLUXAI_V1/backend/app/main.py

**المسار:** `FLUXAI_V1/backend/app/main.py`  
**النوع:** `.py`

## الهدف العام
ملف بايثون يعرّف واجهة API باستخدام FastAPI.

## مقتطف من الكود (أول 120 سطرًا)
```python
﻿# -*- coding: utf-8 -*-
from fastapi import FastAPI, Form, HTTPException, UploadFile, File
from .engine.rule_extractor import extract_rules
from docx import Document

app = FastAPI()

@app.get("/healthz")
async def healthz():
    return {"ok": True, "status": "ok"}

@app.post("/v1/extract")
async def extract_endpoint(text: str | None = Form(None)):
    if text is None or text.strip() == "":
        raise HTTPException(status_code=400, detail="`text` is required")
    return extract_rules(text)

@app.post("/v1/extract-file")
async def extract_file(file: UploadFile = File(...)):
    name = (file.filename or "").lower()
    if not (name.endswith(".txt") or name.endswith(".docx")):
        raise HTTPException(status_code=400, detail="Nur .txt oder .docx werden unterstützt.")
    content = await file.read()
    text = ""
    try:
        if name.endswith(".txt"):
            text = content.decode("utf-8", errors="ignore")
        else:
            import tempfile, os
            with tempfile.NamedTemporaryFile(suffix=".docx", delete=False) as tmp:
                tmp.write(content)
                tmp_path = tmp.name
            try:
                doc = Document(tmp_path)
                text = "\n".join(p.text for p in doc.paragraphs)
            finally:
                os.unlink(tmp_path)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Fehler beim Lesen der Datei: {e}")
    return extract_rules(text)
```