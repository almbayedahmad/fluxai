import sys
import traceback

import backend.extraction.extraction_readers as dr

try:
    text = "عقد بين شركة X وشركة Y ..."
    fields, provenance = dr.aggregate(text)
    print("OK, sample keys:", list(fields.keys())[:8])
except Exception:
    traceback.print_exc()
    sys.exit(1)
