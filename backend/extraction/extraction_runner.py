"""Legacy shim for backend.extraction.extraction_runner.

The canonical implementation lives in backend.services.aggregator.
"""

from __future__ import annotations

from backend.services.aggregator import aggregate, run_modules, run_registered, _discover

__all__ = ["aggregate", "run_modules", "run_registered", "_discover"]
