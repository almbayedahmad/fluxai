import json
import os

_LOCALE = "de"
_DIR = os.path.dirname(__file__)
try:
    path = os.path.join(_DIR, f"{_LOCALE}.json")
    with open(path, encoding="utf-8") as fh:
        _RES = json.load(fh)
except Exception:
    _RES = {}


def t(key: str, default: str | None = None) -> str:
    if key in _RES:
        return _RES[key]
    return default or key
