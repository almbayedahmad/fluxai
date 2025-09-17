# README — FLUXAI_V1/backend/app/engine/core/schemas.py

**المسار:** `FLUXAI_V1/backend/app/engine/core/schemas.py`  
**النوع:** `.py`

## الهدف العام
ملف بايثون ضمن المشروع.

## مقتطف من الكود (أول 120 سطرًا)
```python
﻿# -*- coding: utf-8 -*-
from __future__ import annotations
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class ExtractItem(BaseModel):
    item_type: str
    subtype: Optional[str] = None
    text_raw: str
    value_norm: Optional[str] = None
    start: int
    end: int
    extractor: str
    version: str
    meta: Dict[str, Any] = Field(default_factory=dict)

class ExtractBatch(BaseModel):
    doc_id: str
    items: List[ExtractItem] = Field(default_factory=list)
```