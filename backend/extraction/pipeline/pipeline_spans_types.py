from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple


@dataclass
class ExtractItem:
    label: str  # MONEY / DATE / PARTY / SUBJECT / KUENDIGUNG / ZAHLUNG / NUMBER ...
    span_start: int
    span_end: int
    text_raw: str
    value_norm: Any = None  # float (EUR), ISO date, str ...
    extractor: str = "unknown"
    version: str = "1.0"
    confidence: float = 0.9


@dataclass
class Entity:
    label: str
    value: Any
    spans: List[Tuple[int, int]] = field(default_factory=list)
    meta: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Link:
    rel: str  # e.g. "PERIOD", "AMOUNT_FOR", "PARTY_ROLE"
    src: int  # index in entities list
    dst: int


@dataclass
class ComplianceItem:
    key: str  # e.g. "has_cancellation_notice"
    ok: bool
    details: str = ""


@dataclass
class SpanResult:
    text: str
    spans: List[ExtractItem]
    entities: List[Entity]
    links: List[Link]
    compliance: List[ComplianceItem]
