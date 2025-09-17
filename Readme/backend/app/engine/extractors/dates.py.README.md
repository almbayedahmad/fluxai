# README — FLUXAI_V1/backend/app/engine/extractors/dates.py

**المسار:** `FLUXAI_V1/backend/app/engine/extractors/dates.py`  
**النوع:** `.py`

## الهدف العام
ملف بايثون ضمن المشروع.

## مقتطف من الكود (أول 120 سطرًا)
```python
﻿# -*- coding: utf-8 -*-
from __future__ import annotations
import re
from datetime import date
from .base import BaseExtractor
from ..core.schemas import ExtractItem, ExtractBatch
from ..core.registry import register_extractor

def _to_iso(y: int, m: int, d: int) -> str:
    return date(y, m, d).isoformat()

@register_extractor(name="dates", version="0.3.0")
class DatesExtractor(BaseExtractor):
    # DE: dd.mm.yyyy | dd.mm.yy
    rx_de = re.compile(r'\b(?P<d>\d{1,2})\.(?P<m>\d{1,2})\.(?P<y>\d{2,4})\b')
    # EN/US: mm/dd/yy(yy)
    rx_us = re.compile(r'\b(?P<m>\d{1,2})/(?P<d>\d{1,2})/(?P<y>\d{2,4})\b')

    def _append(self, items, m, y, mo, d, full):
        s, e = m.span(0)
        items.append(ExtractItem(
            item_type="date",
            subtype="iso",
            text_raw=full,
            value_norm=_to_iso(y, mo, d),
            start=s, end=e,
            extractor=self.__class__.__name__,
            version=self.__version__,
            meta={"iso": _to_iso(y, mo, d)},
        ))

    def run(self, doc_id: str, text: str) -> ExtractBatch:
        items = []
        for m in self.rx_de.finditer(text):
            d = int(m.group("d")); mo = int(m.group("m")); y = int(m.group("y"))
            if y < 100:
                y += 2000 if y < 50 else 1900
            self._append(items, m, y, mo, d, m.group(0))

        for m in self.rx_us.finditer(text):
            d = int(m.group("d")); mo = int(m.group("m")); y = int(m.group("y"))
            if y < 100:
                y += 2000 if y < 50 else 1900
            self._append(items, m, y, mo, d, m.group(0))
        return ExtractBatch(doc_id=doc_id, items=items)
```