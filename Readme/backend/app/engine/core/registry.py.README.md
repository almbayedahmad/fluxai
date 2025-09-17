# README — FLUXAI_V1/backend/app/engine/core/registry.py

**المسار:** `FLUXAI_V1/backend/app/engine/core/registry.py`  
**النوع:** `.py`

## الهدف العام
ملف بايثون ضمن المشروع.

## مقتطف من الكود (أول 120 سطرًا)
```python
﻿# -*- coding: utf-8 -*-
from __future__ import annotations
from typing import Dict, Callable, Type, List

_REGISTRY: Dict[str, Type] = {}

def register_extractor(name: str, version: str):
    """
    Decorator to register an extractor class.
    """
    def _wrap(cls: Type):
        cls.__extractor_name__ = name
        cls.__version__ = version
        _REGISTRY[name] = cls
        return cls
    return _wrap

def get_extractors(order: List[str] | None = None):
    """
    Return instantiated extractors in desired order (or registry order).
    """
    if order:
        return [ _REGISTRY[n]() for n in order if n in _REGISTRY ]
    return [ c() for _, c in _REGISTRY.items() ]

def list_registered() -> List[str]:
    return list(_REGISTRY.keys())
```