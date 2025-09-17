# Backend naming & layout

backend/
  extraction/
    extraction_runner.py        # aggregate(text) -> (fields, provenance)
    extraction_readers.py       # read_docx/read_docx_bytes/_to_text + adapters
    providers/
      provider_docx_fields.py
      provider_rule_text.py
      provider_spans.py
      __init__.py               # back-compat aliases
    extractors/
      fields/
        field_*.py              # field_dates, field_money, ...
        base.py, common.py
        __init__.py             # ORDER = [...]
      spans/
        span_*.py               # span_dates, span_money, ...
        __init__.py             # PREFERRED = [...]
    pipeline/
      pipeline_*.py             # optional

  app/
    api/v1/                     # health.py, extract.py, docx.py, contracts.py
    main.py                     # mounts routers
    services/orchestrator.py    # thin orchestrator

  services/
    docx_reader.py              # low-level helpers only
    aggregator.py               # shim that forwards to extraction_runner.aggregate

Principles:
- No extractors inside app/.
- field_* and span_* names are mandatory.
- ORDER in fields/__init__.py controls execution order.
- Keep services/ very small; move core logic to extraction/.