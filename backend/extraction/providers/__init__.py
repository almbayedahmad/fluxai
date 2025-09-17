from importlib import import_module as _imp

# Back-compat short names:
docx_fields = _imp(".provider_docx_fields", __name__)
rule_text = _imp(".provider_rule_text", __name__)
spans = _imp(".provider_spans", __name__)
__all__ = ["docx_fields", "rule_text", "spans"]
