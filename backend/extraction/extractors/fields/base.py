from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from backend.extraction.extraction_schemas import ExtractBatch, ExtractItem


class BaseExtractor(ABC):
    __extractor_name__ = "base_extractor"
    __version__ = "0.0.1"

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}

    @abstractmethod
    def extract(
        self, doc_id: str, text: str, context: Optional[Dict[str, Any]] = None
    ) -> ExtractBatch: ...

    def _create_item(
        self,
        item_type: str,
        text_raw: str,
        start: int,
        end: int,
        value_norm: Optional[Any] = None,
        subtype: Optional[str] = None,
        currency: Optional[str] = None,
        unit: Optional[str] = None,
        page: Optional[int] = None,
        para: Optional[int] = None,
        confidence: float = 1.0,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> ExtractItem:
        return ExtractItem(
            item_type=item_type,
            subtype=subtype,
            text_raw=text_raw,
            value_norm=value_norm,
            currency=currency,
            unit=unit,
            page=page,
            para=para,
            start=start,
            end=end,
            confidence=confidence,
            extractor=self.__extractor_name__,
            version=self.__version__,
            metadata=metadata,
        )
