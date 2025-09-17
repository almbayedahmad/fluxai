from __future__ import annotations

import importlib
import pkgutil
from typing import Any, Dict, List, Tuple

def _merge(dst: Dict[str, Any], src: Dict[str, Any], prov: Dict[str, str], who: str) -> None:
    for key, value in (src or {}).items():
        if value is None:
            continue
        if key not in dst:
            dst[key] = value
            prov.setdefault(key, who)

def run_modules(content) -> Tuple[Dict[str, Any], Dict[str, str], List[str]]:
    data: Dict[str, Any] = {}
    provenance: Dict[str, str] = {}
    used: List[str] = []

    for name in _discover():
        try:
            module = importlib.import_module(f"backend.extraction.extractors.fields.{name}")
        except Exception:
            continue

        extract = getattr(module, "extract", None)
        if extract is None:
            continue

        try:
            result = extract(content)
        except Exception:
            continue

        if isinstance(result, tuple) and len(result) == 2:
            fields, prov = result
            _merge(data, fields, provenance, name)
            for p_key, p_value in (prov or {}).items():
                provenance.setdefault(p_key, p_value or name)
        else:
            _merge(data, result, provenance, name)

        used.append(name)

    return data, provenance, used

def run_registered(content) -> Tuple[List[dict], List[str]]:
    try:
        from core.registry import REGISTRY  # type: ignore
    except Exception:
        return [], []

    items_all: List[dict] = []
    used: List[str] = []

    for cls in REGISTRY.get("extractors", []):
        try:
            instance = cls()
        except Exception:
            continue

        extractor_name = getattr(cls, "__extractor_name__", cls.__name__)

        if hasattr(instance, "extract"):
            runner = instance.extract
        elif hasattr(instance, "run"):
            runner = instance.run
        else:
            continue

        try:
            produced = runner(content)
        except Exception:
            continue

        if isinstance(produced, dict):
            items_all.append({
                "_dict": True,
                "data": produced,
                "extractor": extractor_name,
            })
        else:
            try:
                iterable = list(produced)
            except TypeError:
                iterable = [produced]

            for item in iterable:
                if hasattr(item, "model_dump"):
                    items_all.append(item.model_dump())
                elif hasattr(item, "dict"):
                    items_all.append(item.dict())

        used.append(extractor_name)

    return items_all, used

def aggregate(content) -> Dict[str, Any]:
    fields, provenance, used_modules = run_modules(content)
    items, used_registered = run_registered(content)
    return {
        "fields": fields,
        "provenance": provenance,
        "used_modules": used_modules,
        "used_registered": used_registered,
        "items": items,
    }

def _discover() -> List[str]:
    """Discover enabled field extractor module names ordered by OPTIONAL ORDER list."""
    import backend.extraction.extractors.fields as pkg

    names = [
        m.name
        for m in pkgutil.iter_modules(pkg.__path__)
        if not m.name.startswith("_") and m.name not in {"base", "common"}
    ]

    try:
        order = getattr(importlib.import_module("backend.extraction.extractors.fields"), "ORDER", [])
    except Exception:
        order = []

    names = sorted(set(names))
    if order:
        order_index = {name: idx for idx, name in enumerate(order)}
        names.sort(key=lambda name: (0, order_index[name]) if name in order_index else (1, name))

    return names

__all__ = ["aggregate", "run_modules", "run_registered", "_discover"]


