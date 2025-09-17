from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class Span(BaseModel):
    label: str
    start: int
    end: int
    text_raw: str
    value_norm: Optional[Dict[str, Any]] = None
    source: str


class Entity(BaseModel):
    id: str
    label: str
    value: Dict[str, Any]
    spans: List[List[int]]


class Link(BaseModel):
    rel: str
    src: str
    dst: str
    confidence: float = 0.9


class ComplianceItem(BaseModel):
    key: str
    ok: bool
    details: Optional[str] = None


class ContractExtract(BaseModel):
    ok: bool = True
    meta: Dict[str, Any] = Field(default_factory=dict)
    doc: Dict[str, Any] = Field(default_factory=dict)
    fields: Dict[str, Any] = Field(default_factory=dict)
    tables: Dict[str, Any] = Field(default_factory=dict)
    spans: List[Span] = Field(default_factory=list)
    entities: List[Entity] = Field(default_factory=list)
    links: List[Link] = Field(default_factory=list)
    compliance: List[ComplianceItem] = Field(default_factory=list)
    keyfacts: Dict[str, Any] = Field(default_factory=dict)
    provenance: Dict[str, Any] = Field(default_factory=dict)
    debug: Dict[str, Any] = Field(default_factory=dict)
