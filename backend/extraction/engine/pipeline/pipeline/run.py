from __future__ import annotations

from typing import Any

from ..core.registry import get_extractors
from ..core.schemas import ExtractItem


def run_pipeline(text: str, doc_id: str = "doc-1") -> dict[str, Any]:
    all_items: list[ExtractItem] = []
    # شغّل المُسْتَخْرِجات المسجّلة
    for extractor in get_extractors(order=["parties", "money", "dates"]):
        batch = extractor.run(doc_id, text)
        all_items.extend(batch.items)

    # تحويل إلى tables
    parties = []
    amounts = []
    dates = []

    for it in all_items:
        if it.item_type == "party":
            parties.append(
                {
                    "name": it.meta.get("name") or it.value_norm,
                    "role": it.meta.get("role"),
                    "text": it.text_raw,
                }
            )
        elif it.item_type == "money":
            amounts.append(
                {
                    "value": (
                        round(float(it.meta.get("value")), 2)
                        if it.meta.get("value") is not None
                        else None
                    ),
                    "currency": it.meta.get("currency"),
                    "text": it.text_raw,
                }
            )
        elif it.item_type == "date":
            dates.append({"iso": it.meta.get("iso"), "text": it.text_raw})

    return {
        "tables": {
            "Parties": parties,
            "Amounts": amounts,
            "Dates": dates,
        },
        "entities": [],
        "spans": [],
        "links": [],
        "keyfacts": {},
    }
