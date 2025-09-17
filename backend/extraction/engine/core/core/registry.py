from __future__ import annotations

_REGISTRY: dict[str, type] = {}


def register_extractor(name: str, version: str):
    """
    Decorator to register an extractor class.
    """

    def _wrap(cls: type):
        cls.__extractor_name__ = name
        cls.__version__ = version
        _REGISTRY[name] = cls
        return cls

    return _wrap


def get_extractors(order: list[str] | None = None):
    """
    Return instantiated extractors in desired order (or registry order).
    """
    if order:
        return [_REGISTRY[n]() for n in order if n in _REGISTRY]
    return [c() for _, c in _REGISTRY.items()]


def list_registered() -> list[str]:
    return list(_REGISTRY.keys())
