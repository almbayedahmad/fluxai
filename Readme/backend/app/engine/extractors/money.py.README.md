# README — FLUXAI_V1/backend/app/engine/extractors/money.py

**المسار:** `FLUXAI_V1/backend/app/engine/extractors/money.py`  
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

@register_extractor(name="money", version="0.3.0")
class MoneyExtractor(BaseExtractor):
    rx_eur = re.compile(r'(?P<full>(?P<num>\d{1,3}(?:\.\d{3})*(?:,\d{2})?|\d+,\d{2})\s*(?:€|EUR))', re.I)
    rx_usd = re.compile(r'(?P<full>(?:USD|\$)\s*(?P<num>\d{1,3}(?:,\d{3})*(?:\.\d{2})?|\d+(?:\.\d{2})?))', re.I)
    rx_gbp = re.compile(r'(?P<full>(?:GBP|£)\s*(?P<num>\d{1,3}(?:,\d{3})*(?:\.\d{2})?|\d+(?:\.\d{2})?))', re.I)
    rx_chf = re.compile(r'(?P<full>(?:CHF)\s*(?P<num>\d{1,3}(?:[\'\s]\d{3})*(?:\.\d{2})?|\d+(?:\.\d{2})?))', re.I)

    def _append(self, items, m, currency, doc_id, text):
        full = m.group("full")
        s, e = m.span("full")
        raw = m.group("num")
        # تطبيع الرقم
        if currency == "EUR":
            val = float(raw.replace(".", "").replace(",", "."))
        elif currency in ("USD","GBP"):
            val = float(raw.replace(",", ""))
        else: # CHF
            val = float(raw.replace("'", "").replace(" ", ""))

        items.append(ExtractItem(
            item_type="money",
            subtype=currency,
            text_raw=full,
            value_norm=f"{val:.2f}",
            start=s, end=e,
            extractor=self.__class__.__name__,
            version=self.__version__,
            meta={"currency": currency, "value": val},
        ))

    def run(self, doc_id: str, text: str) -> ExtractBatch:
        items = []
        for m in self.rx_eur.finditer(text):
            self._append(items, m, "EUR", doc_id, text)
        for m in self.rx_usd.finditer(text):
            self._append(items, m, "USD", doc_id, text)
        for m in self.rx_gbp.finditer(text):
            self._append(items, m, "GBP", doc_id, text)
        for m in self.rx_chf.finditer(text):
            self._append(items, m, "CHF", doc_id, text)
        return ExtractBatch(doc_id=doc_id, items=items)
```