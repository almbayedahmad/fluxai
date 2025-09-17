# README — FLUXAI_V1/backend/app/engine/extractors/parties.py

**المسار:** `FLUXAI_V1/backend/app/engine/extractors/parties.py`  
**النوع:** `.py`

## الهدف العام
ملف بايثون ضمن المشروع.

## مقتطف من الكود (أول 120 سطرًا)
```python
﻿# -*- coding: utf-8 -*-
from __future__ import annotations
import re
from .base import BaseExtractor
from ..core.schemas import ExtractItem, ExtractBatch
from ..core.registry import register_extractor

@register_extractor(name="parties", version="0.3.0")
class PartiesExtractor(BaseExtractor):
    rx_between = re.compile(
        r'zwischen\s+([^\(\)\,]+?)\s*\(([^)]+)\)\s*und\s*([^\(\)\,]+?)\s*\(([^)]+)\)',
        re.IGNORECASE
    )
    rx_name_role = re.compile(r'([A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-\.\s]{1,80}?)\s*\(([^)]+)\)')

    def run(self, doc_id: str, text: str) -> ExtractBatch:
        items = []

        m = self.rx_between.search(text)
        if m:
            n1, r1, n2, r2 = (m.group(1).strip(), m.group(2).strip(), m.group(3).strip(), m.group(4).strip())
            s, e = m.span(0)
            items.append(ExtractItem(
                item_type="party", subtype="role",
                text_raw=m.group(0), value_norm=n1, start=s, end=e,
                extractor=self.__class__.__name__, version=self.__version__,
                meta={"name": n1, "role": r1}
            ))
            items.append(ExtractItem(
                item_type="party", subtype="role",
                text_raw=m.group(0), value_norm=n2, start=s, end=e,
                extractor=self.__class__.__name__, version=self.__version__,
                meta={"name": n2, "role": r2}
            ))
            return ExtractBatch(doc_id=doc_id, items=items)

        for nm, rl in self.rx_name_role.findall(text):
            nm = nm.strip(); rl = rl.strip()
            # قد تتكرر، نضيف كما هي
            start = text.find(f"{nm} ({rl})")
            end = start + len(f"{nm} ({rl})") if start >= 0 else start
            items.append(ExtractItem(
                item_type="party", subtype="role",
                text_raw=f"{nm} ({rl})", value_norm=nm, start=max(start,0), end=max(end,0),
                extractor=self.__class__.__name__, version=self.__version__,
                meta={"name": nm, "role": rl}
            ))
        return ExtractBatch(doc_id=doc_id, items=items)
```