# README — FLUXAI_V1/backend/app/engine/extractors/base.py

**المسار:** `FLUXAI_V1/backend/app/engine/extractors/base.py`  
**النوع:** `.py`

## الهدف العام
ملف بايثون ضمن المشروع.

## مقتطف من الكود (أول 120 سطرًا)
```python
﻿# -*- coding: utf-8 -*-
from __future__ import annotations
from typing import Any
from ..core.schemas import ExtractBatch

class BaseExtractor:
    __version__ = "0.0.0"

    def run(self, doc_id: str, text: str) -> ExtractBatch:
        raise NotImplementedError("Extractor must implement run()")
```