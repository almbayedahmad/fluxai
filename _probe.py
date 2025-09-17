import json

import backend.extraction.extraction_readers as dr

text = """Service Agreement between Company X and Company Y.
Start Date: 2025-01-01
End Date: 2025-12-31
Total Amount: 12,000 USD
Payment Terms: monthly
Parties: Company X (Berlin), Company Y (Munich)
Subject: Software maintenance"""

fields, prov = dr.aggregate(text)
print(json.dumps(fields, ensure_ascii=False, indent=2))
