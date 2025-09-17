from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class ExtractItem(BaseModel):
    item_type: str
    subtype: str | None = None
    text_raw: str
    value_norm: str | None = None
    start: int
    end: int
    extractor: str
    version: str
    meta: dict[str, Any] = Field(default_factory=dict)


class ExtractBatch(BaseModel):
    doc_id: str
    items: list[ExtractItem] = Field(default_factory=list)
