import re

from extractors.base import BaseExtractor

from core.registry import register_extractor
from core.schemas import ExtractBatch, ExtractItem


@register_extractor(name="payment", version="0.1.0")
class PaymentExtractor(BaseExtractor):
    rx_interval = re.compile(
        r'\b(j[aÃ¤]hrlich|monatlich|viertelj[aÃ¤]hrlich|quartalsweise|halbj[aÃ¤]hrlich)\b',
        re.IGNORECASE,
    )
    rx_advance = re.compile(r'\b(im\s+Voraus|vorauszahl)\w*\b', re.IGNORECASE)
    rx_method = re.compile(
        r'\b(SEPA[-\s]?Lastschrift|Lastschrift|Rechnung|[ÃœU]berweisung|Bank[ -]?[Tt]ransfer)\b',
        re.IGNORECASE,
    )

    def extract(self, doc_id, text):
        items = []

        for m in self.rx_interval.finditer(text):
            items.append(
                ExtractItem(
                    item_type="other",
                    subtype="payment_interval",
                    text_raw=m.group(0),
                    value_norm=m.group(0).lower(),
                    start=m.start(),
                    end=m.end(),
                    extractor=self.__class__.__name__,
                    version=self.__version__,
                )
            )

        for m in self.rx_advance.finditer(text):
            items.append(
                ExtractItem(
                    item_type="other",
                    subtype="payment_advance",
                    text_raw=m.group(0),
                    value_norm="im Voraus",
                    start=m.start(),
                    end=m.end(),
                    extractor=self.__class__.__name__,
                    version=self.__version__,
                )
            )

        for m in self.rx_method.finditer(text):
            val = m.group(0)
            items.append(
                ExtractItem(
                    item_type="other",
                    subtype="payment_method",
                    text_raw=val,
                    value_norm=val,
                    start=m.start(),
                    end=m.end(),
                    extractor=self.__class__.__name__,
                    version=self.__version__,
                )
            )

        return ExtractBatch(doc_id=doc_id, items=items)


# --- compat + DE patterns (fluxai v2.1) ---
try:
    PaymentExtractor  # ensure base exists
    # Alias لاسم قديم كان في zahlungsweise_regex.py
    if "ZahlungsweiseRegexExtractor" not in globals():

        class ZahlungsweiseRegexExtractor(PaymentExtractor):  # noqa: N801
            """Compatibility alias; maps to PaymentExtractor."""

            pass

    # كلمات مفتاحية ألمانية شائعة لوسائل الدفع (للاستهلاك الخارجي عند الحاجة)
    if "DE_PAYMENT_KEYWORDS" not in globals():
        DE_PAYMENT_KEYWORDS = [
            "zahlungsweise",
            "monatlich",
            "jährlich",
            "vierteljährlich",
            "lastschrift",
            "sepa",
            "überweisung",
            "rechnung",
            "paypal",
            "kartenzahlung",
        ]
except Exception:
    pass

# صدّر الأسماء لو __all__ موجود
try:
    __all__ = list(
        set(globals().get("__all__", []) + ["ZahlungsweiseRegexExtractor", "DE_PAYMENT_KEYWORDS"])
    )
except Exception:
    pass
