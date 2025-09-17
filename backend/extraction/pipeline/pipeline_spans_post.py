from typing import Any, Dict, List

from backend.extraction.pipeline.pipeline_spans_types import (
    ComplianceItem,
    Entity,
    ExtractItem,
    Link,
)


def _ent_key(it: ExtractItem):
    # Ã˜ÂªÃ˜Â¬Ã™â€¦Ã™Å Ã˜Â¹ Ã™Æ’Ã™Å Ã˜Â§Ã™â€ Ã˜Â§Ã˜Âª Ã˜Â¨Ã˜Â§Ã™â€žÃ˜ÂªÃ˜ÂµÃ™â€ Ã™Å Ã™Â + Ã˜Â§Ã™â€žÃ™â€šÃ™Å Ã™â€¦Ã˜Â© Ã˜Â§Ã™â€žÃ˜Â·Ã˜Â¨Ã™Å Ã˜Â¹Ã™Å Ã˜Â© (Ã˜Â¥Ã™â€  Ã™Ë†Ã™ÂÃ˜Â¬Ã˜Â¯Ã˜Âª) Ã˜Â£Ã™Ë† Ã˜Â§Ã™â€žÃ™â€ Ã˜Âµ
    key = (
        it.label,
        str(it.value_norm) if it.value_norm is not None else it.text_raw.strip().lower(),
    )
    return key


def build_entities(spans: List[ExtractItem]) -> List[Entity]:
    groups: Dict[Any, Entity] = {}
    for i, it in enumerate(spans):
        k = _ent_key(it)
        if k not in groups:
            groups[k] = Entity(
                label=it.label, value=(it.value_norm if it.value_norm is not None else it.text_raw)
            )
        groups[k].spans.append((it.span_start, it.span_end))
    return list(groups.values())


def build_links(entities: List[Entity]) -> List[Link]:
    links: List[Link] = []
    # Ã™â€¦Ã˜Â«Ã˜Â§Ã™â€ž: Ã™â€žÃ™Ë† Ã˜Â¹Ã™â€ Ã˜Â¯Ã™â€ Ã˜Â§ Ã˜ÂªÃ˜Â§Ã˜Â±Ã™Å Ã˜Â®Ã™Å Ã™â€ Ã˜Å’ Ã˜Â§Ã˜Â¹Ã˜ÂªÃ˜Â¨Ã˜Â± Ã˜Â£Ã™Ë†Ã™â€ž Ã™Ë†Ã˜Â§Ã˜Â­Ã˜Â¯ start Ã™Ë†Ã˜Â§Ã™â€žÃ˜Â«Ã˜Â§Ã™â€ Ã™Å  end (Ã˜ÂªÃ˜Â¨Ã˜Â³Ã™Å Ã˜Â·)
    date_idx = [i for i, e in enumerate(entities) if e.label == "DATE"]
    if len(date_idx) >= 2:
        links.append(Link(rel="PERIOD", src=date_idx[0], dst=date_idx[1]))
    # Ã™â€¦Ã˜Â«Ã˜Â§Ã™â€ž: Ã˜Â§Ã˜Â±Ã˜Â¨Ã˜Â· Ã˜Â§Ã™â€žÃ™â€¦Ã˜Â¨Ã™â€žÃ˜Âº Ã™â€¦Ã˜Â¹ Ã˜Â·Ã˜Â±Ã™Å Ã™â€šÃ˜Â© Ã˜Â§Ã™â€žÃ˜Â¯Ã™ÂÃ˜Â¹ (AMOUNT_FOR)
    money_idx = [i for i, e in enumerate(entities) if e.label == "MONEY"]
    zahl_idx = [i for i, e in enumerate(entities) if e.label == "ZAHLUNG"]
    if money_idx and zahl_idx:
        links.append(Link(rel="AMOUNT_FOR", src=money_idx[0], dst=zahl_idx[0]))
    return links


def build_compliance(entities: List[Entity]) -> List[ComplianceItem]:
    names = [e.label for e in entities]
    checks = []
    checks.append(
        ComplianceItem(
            key="has_cancellation_notice",
            ok=("KUENDIGUNG" in names),
            details=(
                "KÃƒÂ¼ndigungsfrist vorhanden"
                if ("KUENDIGUNG" in names)
                else "KÃƒÂ¼ndigungsfrist fehlt"
            ),
        )
    )
    checks.append(
        ComplianceItem(
            key="has_subject",
            ok=("SUBJECT" in names),
            details=(
                "Ã‚Â§1 Vertragsgegenstand gefunden"
                if ("SUBJECT" in names)
                else "Vertragsgegenstand fehlt"
            ),
        )
    )
    return checks
